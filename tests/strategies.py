"""Hypothesis 用の要求グラフ生成器。

ノード型とエッジの型規則はメタモデル (``edge_specs_for``) から読み、ここでは
複製しない。生成するのは「宣言順のノード列」であり、``RequirementGraph`` への
組み立てはテスト側で行う (宣言順を並べ替えて比べるため)。

- ``well_formed=True``: 型規則に従うエッジだけを張る。参照切れ・自己参照・
  ``refines`` の閉路も作らない。
- ``well_formed=False``: 型規則違反のエッジ・参照切れ・自己参照・閉路・重複参照を
  意図的に混ぜる。
"""

from __future__ import annotations

from typing import Any

from hypothesis import strategies as st

from reqmodel.codes import SUPPRESSIBLE_CODES
from reqmodel.core.metamodel import TYPE_ORDER, edge_specs_for
from reqmodel.definition import Node, Reference

#: 生成するノード数の上限。性質の検査には小さなグラフで足り、反例も読みやすい。
MAX_NODES = 10

#: どのノードの id とも衝突しない参照先 (参照切れを作るため)。
DANGLING_IDS = ("Missing-1", "Missing-2")

#: 型ごとの本文。語尾の規約 (Need は「〜たい」、FR は「〜こと」) を満たす固定文で、
#: 曖昧語を含まない。本文は構造検査の対象ではないので変化させない。
_TEXT: dict[str, str] = {
    "Goal": "精算工数を半減する",
    "Need": "早く精算したい",
    "FunctionalRequirement": "領収書を読み取ること",
    "QualityRequirement": "応答を 5 秒以内とすること",
    "Constraint": "国内リージョンにのみ保存すること",
}

_PREFIX: dict[str, str] = {
    "Goal": "Goal",
    "Need": "Need",
    "FunctionalRequirement": "FR",
    "QualityRequirement": "QR",
    "Constraint": "Constraint",
}

_REFERENCE = Reference(title="経理部長", url="https://example.com/s/1", note="面談")


def _statuses(node_type: type[Node]) -> tuple[str, ...]:
    """型が受け付ける status の値 (Literal の引数) を注釈から読む。"""
    return node_type.model_fields["status"].annotation.__args__  # type: ignore[union-attr]


def _make(node_type: type[Node], fields: dict[str, Any]) -> Node:
    return node_type(text=_TEXT[node_type.__name__], **fields)


@st.composite
def node_lists(
    draw: st.DrawFn,
    *,
    well_formed: bool,
    namespace: str = "",
    node_types: tuple[type[Node], ...] = TYPE_ORDER,
) -> list[Node]:
    """id の重複しないノード列 (宣言順)。

    ``namespace`` は id の接頭辞で、別に生成したノード列と id を衝突させないために使う。
    ``node_types`` を絞ると、特定のエッジが密なグラフを作れる。
    """
    types = draw(st.lists(st.sampled_from(node_types), min_size=1, max_size=MAX_NODES))
    ids = [f"{namespace}{_PREFIX[t.__name__]}-{i}" for i, t in enumerate(types)]
    position = {node_id: i for i, node_id in enumerate(ids)}

    nodes: list[Node] = []
    for index, (node_type, node_id) in enumerate(zip(types, ids, strict=True)):
        fields: dict[str, Any] = {
            "id": node_id,
            "status": draw(st.sampled_from(_statuses(node_type))),
            "source": draw(st.sampled_from([[], [_REFERENCE]])),
        }
        if "evidence" in node_type.model_fields:
            fields["evidence"] = draw(st.sampled_from([[], [_REFERENCE]]))

        for spec in edge_specs_for(node_type).values():
            typed = [
                other_id
                for other_type, other_id in zip(types, ids, strict=True)
                if issubclass(other_type, spec.targets)
            ]
            if well_formed:
                candidates = [
                    other_id
                    for other_id in typed
                    if other_id != node_id
                    # refines は先に宣言したノードへだけ張り、閉路を作らない。
                    and (spec.name != "refines" or position[other_id] < index)
                ]
                if not candidates:
                    continue
                targets = st.sampled_from(candidates)
            else:
                # 型の合う参照先も半分程度混ぜる。何でも指せるだけだと型違反ばかりに
                # なり、閉路のように型の合うエッジが重なって初めて出る形が稀になる。
                anything = st.sampled_from([*ids, *DANGLING_IDS])
                targets = st.sampled_from(typed) | anything if typed else anything
            fields[spec.name] = draw(st.lists(targets, max_size=3, unique=well_formed))
        nodes.append(_make(node_type, fields))
    return nodes


@st.composite
def revisions(draw: st.DrawFn, nodes: list[Node]) -> list[Node]:
    """``nodes`` を編集した版。削除・status の変更・型の変更・追加を混ぜる。"""
    revised: list[Node] = []
    for node in nodes:
        action = draw(st.sampled_from(("keep", "drop", "status", "retype")))
        if action == "keep":
            revised.append(node)
        elif action == "status":
            data = node.model_dump()
            data["status"] = draw(st.sampled_from(_statuses(type(node))))
            revised.append(type(node).model_validate(data))
        elif action == "retype":
            node_type = draw(st.sampled_from(TYPE_ORDER))
            revised.append(_make(node_type, {"id": node.id}))
    added = draw(st.lists(node_lists(well_formed=False, namespace="New"), max_size=1))
    return [*revised, *(node for nodes in added for node in nodes)]


#: ``refines`` を持つ型。閉路の性質はこの型だけのグラフで密に検査する。
REFINING_TYPES: tuple[type[Node], ...] = tuple(
    t for t in TYPE_ORDER if "refines" in edge_specs_for(t)
)


def with_suppress(node: Node, codes: list[str]) -> Node:
    """``suppress`` だけを差し替えたノード。宣言時と同じ validator を通す。"""
    data = node.model_dump()
    data["suppress"] = [(code, f"{code} は既知") for code in codes]
    return type(node).model_validate(data)


def with_extra_targets(node: Node, field: str, targets: list[str]) -> Node:
    """エッジのフィールドへ参照先を書き足したノード。"""
    data = node.model_dump()
    data[field] = [*data[field], *targets]
    return type(node).model_validate(data)


def suppressible_codes() -> st.SearchStrategy[str]:
    return st.sampled_from(SUPPRESSIBLE_CODES)


def locations(node_ids: list[str]) -> st.SearchStrategy[dict[str, str]]:
    """一部のノードにだけ出所が分かっている状態。"""
    return st.dictionaries(
        st.sampled_from(node_ids),
        st.integers(min_value=1, max_value=999).map(lambda line: f"req.py:{line}"),
    )

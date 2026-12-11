"""構造検証・構造 diff・影響範囲・抑制が満たすべき性質 (プロパティベーステスト)。

例ベースのテストが「この入力ならこの出力」を確かめるのに対し、ここではランダムに
生成した要求グラフ (``strategies.py``) について、入力によらず成り立つべき関係を
確かめる。生成器は型規則に従うグラフと、違反を混ぜたグラフの 2 モードを持つ。

試行回数は ``conftest.py`` のプロファイルで決める。
"""

from __future__ import annotations

from collections import Counter

import pytest
from hypothesis import given
from hypothesis import strategies as st
from strategies import (
    REFINING_TYPES,
    locations,
    node_lists,
    revisions,
    suppressible_codes,
    with_extra_targets,
    with_suppress,
)

from reqmodel.application.plan import diff_graphs
from reqmodel.application.validate import validate_structure
from reqmodel.application.waivers import apply_waivers
from reqmodel.codes import SUPPRESSIBLE_CODES, WAIVER_STALE
from reqmodel.core.graph import RequirementGraph
from reqmodel.core.metamodel import EDGE_NAMES, TYPE_ORDER, edge_specs_for
from reqmodel.definition import FunctionalRequirement, Goal, Need, Node
from reqmodel.findings import Finding, FindingList

#: 両モードを同じ性質にかける。
MODES = pytest.mark.parametrize("well_formed", [True, False], ids=["valid", "messy"])

SUPPRESSIBLE = frozenset(SUPPRESSIBLE_CODES)

edge_filters = st.none() | st.sets(st.sampled_from(EDGE_NAMES), min_size=1)
depths = st.none() | st.integers(min_value=1, max_value=3)


def key(finding: Finding) -> tuple[str, str, str, str]:
    return (finding.severity, finding.code, finding.node_id or "", finding.message)


def finding_bag(findings: FindingList) -> Counter[tuple[str, str, str, str]]:
    """指摘の多重集合。報告順は性質の対象にしない。"""
    return Counter(key(f) for f in findings)


# ---------------------------------------------------------------------------
# 宣言順の非依存性・自己差分の空性
# ---------------------------------------------------------------------------


@MODES
@given(data=st.data())
def test_validation_does_not_depend_on_declaration_order(well_formed, data):
    nodes = data.draw(node_lists(well_formed=well_formed))
    shuffled = data.draw(st.permutations(nodes))
    assert finding_bag(validate_structure(RequirementGraph(nodes))) == finding_bag(
        validate_structure(RequirementGraph(shuffled))
    )


@MODES
@given(data=st.data())
def test_diff_does_not_depend_on_declaration_order(well_formed, data):
    before = data.draw(node_lists(well_formed=well_formed))
    after = data.draw(revisions(before))
    expected = diff_graphs(RequirementGraph(before), RequirementGraph(after))

    reordered = diff_graphs(
        RequirementGraph(data.draw(st.permutations(before))),
        RequirementGraph(data.draw(st.permutations(after))),
    )
    assert reordered == expected
    # 並べ替えただけの版どうしは、差分が空になる。
    assert diff_graphs(
        RequirementGraph(before), RequirementGraph(data.draw(st.permutations(before)))
    ).empty


@MODES
@given(data=st.data())
def test_diff_with_itself_is_empty(well_formed, data):
    nodes = data.draw(node_lists(well_formed=well_formed))
    graph = RequirementGraph(nodes)
    assert diff_graphs(graph, graph).empty
    # 出所は比較対象ではないので、出所だけが違う版とも差分は出ない。
    moved = RequirementGraph(nodes, data.draw(locations([n.id for n in nodes])))
    assert diff_graphs(graph, moved).empty


# ---------------------------------------------------------------------------
# 到達可能性: 影響範囲の対称性・祖先と子孫の双対性
# ---------------------------------------------------------------------------


@MODES
@given(data=st.data())
def test_impact_is_symmetric(well_formed, data):
    graph = RequirementGraph(data.draw(node_lists(well_formed=well_formed)))
    names, depth = data.draw(edge_filters), data.draw(depths)
    impact = {n: graph.impact(n, names, depth) for n in graph.nodes}
    for n in graph.nodes:
        for m in graph.nodes:
            assert (m in impact[n]) == (n in impact[m]), (n, m)


@MODES
@given(data=st.data())
def test_descendants_and_ancestors_are_dual(well_formed, data):
    graph = RequirementGraph(data.draw(node_lists(well_formed=well_formed)))
    names, depth = data.draw(edge_filters), data.draw(depths)
    ancestors = {n: graph.ancestors(n, names, depth) for n in graph.nodes}
    for n in graph.nodes:
        descendants = graph.descendants(n, names, depth)
        for m in graph.nodes:
            assert (m in descendants) == (n in ancestors[m]), (n, m)


# ---------------------------------------------------------------------------
# エラーの単調性
# ---------------------------------------------------------------------------


def _error_anchors(graph: RequirementGraph, code: str) -> set[tuple[str, str]]:
    return {
        (f.node_id or "", f.message)
        for f in validate_structure(graph)
        if f.code == code
    }


@st.composite
def edge_additions(
    draw: st.DrawFn, node_types: tuple[type[Node], ...] = TYPE_ORDER
) -> tuple[list[Node], list[Node]]:
    """違反を含むグラフと、そのどこかにエッジを書き足したグラフ。"""
    nodes = draw(node_lists(well_formed=False, node_types=node_types))
    ids = [n.id for n in nodes]
    grown: list[Node] = []
    for node in nodes:
        for field in edge_specs_for(type(node)):
            extra = draw(st.lists(st.sampled_from(ids), max_size=2))
            if extra:
                node = with_extra_targets(node, field, extra)
        grown.append(node)
    return nodes, grown


@given(pair=edge_additions())
def test_adding_edges_keeps_dangling_refs(pair):
    before, after = (RequirementGraph(nodes) for nodes in pair)
    code = "structure.dangling_ref"
    assert _error_anchors(before, code) <= _error_anchors(after, code)


def _refines_closure(nodes: list[Node]) -> dict[str, set[str]]:
    """refines で 1 歩以上進んで届くノード。素朴な不動点計算で求める。

    自己参照と参照切れは ``self_reference`` / ``dangling_ref`` として別に報告される
    ので、閉路の判定からは外す (``RequirementGraph.cycles`` と同じ前提)。
    """
    ids = {n.id for n in nodes}
    reach = {
        n.id: {t for t in getattr(n, "refines", []) if t in ids and t != n.id}
        for n in nodes
    }
    changed = True
    while changed:
        changed = False
        for node_id, targets in reach.items():
            grown = targets.union(*(reach[t] for t in targets))
            if grown != targets:
                reach[node_id] = grown
                changed = True
    return reach


def _cyclic_components(nodes: list[Node]) -> list[set[str]]:
    """閉路を含む強連結成分 (互いに refines で行き来できるノードの集まり)。"""
    reach = _refines_closure(nodes)
    components: list[set[str]] = []
    for node_id, targets in reach.items():
        if node_id not in targets:
            continue
        component = {node_id} | {t for t in targets if node_id in reach[t]}
        if component not in components:
            components.append(component)
    return components


@MODES
@given(data=st.data())
def test_refines_cycles_match_brute_force_oracle(well_formed, data):
    """報告される閉路は実在し、閉路を含む強連結成分はどれも報告される。"""
    nodes = data.draw(node_lists(well_formed=well_formed, node_types=REFINING_TYPES))
    graph = RequirementGraph(nodes)
    cycles = graph.cycles(("refines",))
    reach = _refines_closure(nodes)
    order = {n.id: i for i, n in enumerate(graph.ordered_nodes())}

    for cycle in cycles:
        path = cycle[:-1]
        assert cycle[0] == cycle[-1]
        assert len(set(path)) == len(path)
        assert all(
            b in getattr(graph.nodes[a], "refines", [])
            for a, b in zip(cycle, cycle[1:], strict=False)
        )
        # 書き出しは入口に依らず、閉路の中で順序が最も前のノードから始まる。
        assert cycle[0] == min(path, key=order.__getitem__)

    for component in _cyclic_components(nodes):
        assert any(set(c) <= component for c in cycles), component
    assert bool(cycles) == any(n in reach[n] for n in reach)

    # validate は閉路 1 つにつき 1 件、書き出しの先頭のノードに報告する。
    reported = [
        f.node_id
        for f in validate_structure(graph)
        if f.code == "structure.refines_cycle"
    ]
    assert Counter(reported) == Counter(c[0] for c in cycles)


@given(pair=edge_additions(REFINING_TYPES))
def test_adding_edges_keeps_refines_cycles_reported(pair):
    """エッジを足しても、閉路を報告されていたノードが黙ることはない。

    Issue #203 の当初の性質「既に出ている ``refines_cycle`` (指摘そのもの) は消えない」
    は成り立たない。``cycles`` はすべての閉路を列挙せず (列挙は閉路の数だけ指数的に
    増えうる)、後退辺ごとに 1 つを返すため、エッジを足すと探索の経路が変わり、同じ
    強連結成分の別の閉路が報告されることがある。そこで単調性は、閉路を報告されていた
    ノードが、エッジを足した後も「報告された閉路を含む強連結成分」に属し続けること、
    として検査する (強連結成分はエッジを足すと併合されるだけで、分かれない)。
    """
    before_nodes, after_nodes = pair
    before = RequirementGraph(before_nodes).cycles(("refines",))
    after = RequirementGraph(after_nodes).cycles(("refines",))
    covered = {
        node_id
        for component in _cyclic_components(after_nodes)
        if any(set(c) <= component for c in after)
        for node_id in component
    }
    assert {node_id for cycle in before for node_id in cycle} <= covered


# ---------------------------------------------------------------------------
# 独立オラクル: orphan_fr
# ---------------------------------------------------------------------------


def _reaches_goal_by_closure(nodes: list[Node], start: str) -> bool:
    """FR → Goal の到達を、ノードのフィールドから素朴な不動点計算で求める。

    ``RequirementGraph`` のエッジ索引も探索順も使わない。辿れる一歩は次の 2 種類:

    - ``refines`` / ``satisfies`` を向きどおりに進む
    - Need に着いたら、その Need を ``motivates`` している Goal へ戻る
    """
    by_id = {n.id: n for n in nodes}
    reached = {start}
    while True:
        step = set()
        for node in nodes:
            for target in [
                *getattr(node, "refines", []),
                *getattr(node, "satisfies", []),
            ]:
                if node.id in reached and target in by_id:
                    step.add(target)
            for target in getattr(node, "motivates", []):
                if target in reached and isinstance(by_id.get(target), Need):
                    step.add(node.id)
        if step <= reached:
            break
        reached |= step
    return any(isinstance(by_id[n], Goal) for n in reached)


@MODES
@given(data=st.data())
def test_orphan_fr_matches_brute_force_oracle(well_formed, data):
    nodes = data.draw(node_lists(well_formed=well_formed))
    reported = {
        f.node_id
        for f in validate_structure(RequirementGraph(nodes))
        if f.code == "structure.orphan_fr"
    }
    expected = {
        n.id
        for n in nodes
        if isinstance(n, FunctionalRequirement)
        and not _reaches_goal_by_closure(nodes, n.id)
    }
    assert reported == expected


# ---------------------------------------------------------------------------
# 抑制の非干渉性
# ---------------------------------------------------------------------------


@st.composite
def waiver_plans(
    draw: st.DrawFn, nodes: list[Node], findings: FindingList
) -> dict[str, list[str]]:
    """ノードごとの抑制コード。実際に出ている指摘を狙う抑制と、空振りを混ぜる。"""
    hits = sorted(
        {(f.node_id, f.code) for f in findings if f.node_id and f.code in SUPPRESSIBLE}
    )
    pairs = draw(st.lists(st.sampled_from(hits), max_size=4)) if hits else []
    pairs += draw(
        st.lists(
            st.tuples(st.sampled_from([n.id for n in nodes]), suppressible_codes()),
            max_size=3,
        )
    )
    plan: dict[str, list[str]] = {}
    for node_id, code in pairs:
        codes = plan.setdefault(node_id, [])
        if code not in codes:
            codes.append(code)
    return plan


def _apply_plan(nodes: list[Node], plan: dict[str, list[str]]) -> list[Node]:
    return [with_suppress(n, plan.get(n.id, [])) for n in nodes]


@MODES
@given(data=st.data())
def test_waivers_do_not_touch_other_findings(well_formed, data):
    nodes = data.draw(node_lists(well_formed=well_formed))
    findings = validate_structure(RequirementGraph(nodes))
    plan_a = data.draw(waiver_plans(nodes, findings))
    plan_b = data.draw(waiver_plans(nodes, findings))

    graph_a = RequirementGraph(_apply_plan(nodes, plan_a))
    graph_b = RequirementGraph(_apply_plan(nodes, plan_b))
    # 抑制の宣言は構造検査そのものには効かない。
    assert finding_bag(validate_structure(graph_a)) == finding_bag(findings)
    assert finding_bag(validate_structure(graph_b)) == finding_bag(findings)

    waived = {
        (n, c) for plan in (plan_a, plan_b) for n, codes in plan.items() for c in codes
    }

    def untouched(graph: RequirementGraph) -> Counter:
        result = apply_waivers(graph, findings)
        return Counter(
            key(f)
            for f in result.findings
            if f.code != WAIVER_STALE and (f.node_id, f.code) not in waived
        )

    assert untouched(graph_a) == untouched(graph_b)


@MODES
@given(data=st.data())
def test_waivers_conserve_findings(well_formed, data):
    """抑制しても指摘は消えない。残るか、抑制済みとして数えられるかのどちらか。"""
    nodes = data.draw(node_lists(well_formed=well_formed))
    findings = validate_structure(RequirementGraph(nodes))
    plan = data.draw(waiver_plans(nodes, findings))
    result = apply_waivers(RequirementGraph(_apply_plan(nodes, plan)), findings)

    remaining = Counter(key(f) for f in result.findings if f.code != WAIVER_STALE)
    suppressed = Counter(key(s.finding) for s in result.suppressed)
    assert remaining + suppressed == finding_bag(findings)
    assert all(s.finding.severity != "error" for s in result.suppressed)

    # 陳腐化として報告されるのは、指摘が 1 件も出ていない抑制ちょうどである。
    fired = {(f.node_id, f.code) for f in findings}
    declared = {(n, c) for n, codes in plan.items() for c in codes}
    stale = Counter(f.node_id for f in result.findings if f.code == WAIVER_STALE)
    assert stale == Counter(node_id for node_id, _ in declared - fired)


# ---------------------------------------------------------------------------
# 正規化 JSON の往復
# ---------------------------------------------------------------------------


@MODES
@given(data=st.data())
def test_normalized_json_round_trips(well_formed, data):
    nodes = data.draw(node_lists(well_formed=well_formed))
    plan = data.draw(waiver_plans(nodes, FindingList()))
    nodes = _apply_plan(nodes, plan)
    graph = RequirementGraph(nodes, data.draw(locations([n.id for n in nodes])))

    restored = RequirementGraph.from_json(graph.to_json())
    assert restored.nodes == graph.nodes
    assert restored.locations == graph.locations
    assert restored.edges == graph.edges
    assert restored.to_json() == graph.to_json()

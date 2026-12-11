"""このリポジトリ自身の要求モデル (dogfooding)。

reqmodel は要求管理ツールでありながら、自分の要求だけは要求管理されていなかった。
このファイルはその穴を埋めるもので、`req validate --strict` を自分自身に通すことで
ツールの実用性を実地で検証する役目も持つ。

`loader.DEFAULT_PATHS` がルートの `requirements.py` を見るので、リポジトリ内では
引数なしの `req validate` がそのままこのモデルを読む。

対象は「実装済みの機能」と「開いている issue」の両方である。未着手のものは
status="proposed" で置き、対応する GitHub Issue は ``Reference`` として ``source`` に
保持する。これにより課題管理への参照もモデルに入り、機械が辿れる。
"""

from reqmodel import (
    Constraint,
    FunctionalRequirement,
    Goal,
    Need,
    QualityRequirement,
    Reference,
    RequirementGroup,
)

# --- 源泉 -------------------------------------------------------------------

SRC_OWNER = Reference(
    title="このツールの作者であり、最初の利用者でもあるリポジトリオーナー",
    note="個人の利用背景であり、公開 URL はない。",
)
SRC_SPEC = Reference(
    title="GitHub Issue #1: 要求グラフツール 実装指示書",
    url="https://github.com/tosi29/requirement-model/issues/1",
)
SRC_IREB = Reference(
    title="IREB CPRE Online Glossary",
    url="https://cpre.ireb.org/en/downloads-and-resources/glossary",
)
SRC_INCOSE = Reference(
    title="INCOSE Guide to Writing Requirements",
    url=(
        "https://www.incose.org/docs/default-source/working-groups/requirements-wg/"
        "gtwr/incose_rwg_gtwr_v4_040423_final_drafts.pdf?sfvrsn=5c877fc7_2"
    ),
)
SRC_LEGACY = Reference(
    title="要求を Markdown 文書と表計算ソフトで管理する現行の運用",
    note="このリポジトリでの現行運用に関する背景情報。公開 URL はない。",
)
SRC_BENCH = Reference(
    title="300 ノードの合成モデル (examples/bench.py) による実測結果",
    url="https://github.com/tosi29/requirement-model/blob/main/examples/bench.py",
    note="このリポジトリに含まれる再現可能な合成ベンチマーク。",
)
ISSUE_SOURCE_LOCATION = Reference(
    title="GitHub Issue #3: ノード定義位置の表示",
    url="https://github.com/tosi29/requirement-model/issues/3",
)
ISSUE_NO_REDRAW = Reference(
    title="GitHub Issue #4: ノード選択時の Mermaid 再描画を抑える",
    url="https://github.com/tosi29/requirement-model/issues/4",
)
ISSUE_PERMALINK = Reference(
    title="GitHub Issue #5: 選択状態の permalink",
    url="https://github.com/tosi29/requirement-model/issues/5",
)
ISSUE_WAIVER = Reference(
    title="GitHub Issue #8: 既知の指摘を waiver する",
    url="https://github.com/tosi29/requirement-model/issues/8",
)
ISSUE_IMPACT = Reference(
    title="GitHub Issue #11: 検索・影響範囲・深さ・無向探索",
    url="https://github.com/tosi29/requirement-model/issues/11",
)
ISSUE_STATS = Reference(
    title="GitHub Issue #15: モデル統計",
    url="https://github.com/tosi29/requirement-model/issues/15",
)
ISSUE_LEXICON = Reference(
    title="GitHub Issue #48: 曖昧語辞書の誤検出",
    url="https://github.com/tosi29/requirement-model/issues/48",
)
ISSUE_DOC = Reference(
    title="GitHub Issue #9: 文書・仕様・トレーサビリティ",
    url="https://github.com/tosi29/requirement-model/issues/9",
)
ISSUE_SCALE = Reference(
    title="GitHub Issue #17: 大規模モデルのスケールとフォーカス",
    url="https://github.com/tosi29/requirement-model/issues/17",
)
ISSUE_TABLE = Reference(
    title="GitHub Issue #18: 閲覧用テーブル",
    url="https://github.com/tosi29/requirement-model/issues/18",
)
ISSUE_UI = Reference(
    title="GitHub Issue #19: 小さな UI 改善",
    url="https://github.com/tosi29/requirement-model/issues/19",
)
ISSUE_LABEL = Reference(
    title="GitHub Issue #25: ラベルの可読性",
    url="https://github.com/tosi29/requirement-model/issues/25",
)
ISSUE_PAN = Reference(
    title="GitHub Issue #26: 画面外ノードへのパン",
    url="https://github.com/tosi29/requirement-model/issues/26",
)
ISSUE_ID_COLLISION = Reference(
    title="GitHub Issue #43: ID 衝突",
    url="https://github.com/tosi29/requirement-model/issues/43",
)
ISSUE_SOURCE_ATTRIBUTE = Reference(
    title="GitHub Issue #56: Source をグラフ外の属性にする",
    url="https://github.com/tosi29/requirement-model/issues/56",
)
ISSUE_REFERENCE = Reference(
    title="GitHub Issue #123: Source 共通外部参照",
    url="https://github.com/tosi29/requirement-model/issues/123",
)
ISSUE_EVIDENCE = Reference(
    title="GitHub Issue #62: verification を evidence に移す",
    url="https://github.com/tosi29/requirement-model/issues/62",
)
ISSUE_STATUS_BY_TYPE = Reference(
    title="GitHub Issue #72: status をノード型ごとに分離する",
    url="https://github.com/tosi29/requirement-model/issues/72",
)
ISSUE_GROUP = Reference(
    title="GitHub Issue #90: 要求の表示グループ",
    url="https://github.com/tosi29/requirement-model/issues/90",
)
ISSUE_SVG_DOM = Reference(
    title="GitHub Issue #94: SVG DOM 描画",
    url="https://github.com/tosi29/requirement-model/issues/94",
)
ISSUE_SITE_LABELS = Reference(
    title="GitHub Issue #125: 日本語の詳細ラベル",
    url="https://github.com/tosi29/requirement-model/issues/125",
)
ISSUE_GROUP_ARCHITECTURE = Reference(
    title="GitHub Issue #128: RequirementGroup の責務整理",
    url="https://github.com/tosi29/requirement-model/issues/128",
)
ISSUE_JS_MODULES = Reference(
    title="GitHub Issue #130: JavaScript モジュール分割",
    url="https://github.com/tosi29/requirement-model/issues/130",
)
ISSUE_SARIF_UPLOAD = Reference(
    title="GitHub Issue #135: SARIF の Code Scanning 連携",
    url="https://github.com/tosi29/requirement-model/issues/135",
)
ISSUE_DOM_XSS = Reference(
    title="GitHub Issue #136: DOM XSS 対策",
    url="https://github.com/tosi29/requirement-model/issues/136",
)
ISSUE_TYPESCRIPT = Reference(
    title="GitHub Issue #141: TypeScript 化と app 分割",
    url="https://github.com/tosi29/requirement-model/issues/141",
)
ISSUE_PLAN_MARKDOWN = Reference(
    title="GitHub Issue #6: plan の Markdown 出力",
    url="https://github.com/tosi29/requirement-model/issues/6",
)
ISSUE_CONFIG = Reference(
    title="GitHub Issue #7: プロジェクト固有設定",
    url="https://github.com/tosi29/requirement-model/issues/7",
)
ISSUE_MCP = Reference(
    title="GitHub Issue #10: MCP サーバ",
    url="https://github.com/tosi29/requirement-model/issues/10",
)
ISSUE_MORE_CHECKS = Reference(
    title="GitHub Issue #13: 追加の検査規則",
    url="https://github.com/tosi29/requirement-model/issues/13",
)
ISSUE_SARIF = Reference(
    title="GitHub Issue #14: SARIF 出力",
    url="https://github.com/tosi29/requirement-model/issues/14",
)
ISSUE_SVG = Reference(
    title="GitHub Issue #24: SVG 出力",
    url="https://github.com/tosi29/requirement-model/issues/24",
)
ISSUE_GRAPH_CONTROLS = Reference(
    title="GitHub Issue #145: グラフ専用の操作コントロールをグラフ領域内へ移動する",
    url="https://github.com/tosi29/requirement-model/issues/145",
)
PR_INITIAL = Reference(
    title="Pull Request #2: 初回実装",
    url="https://github.com/tosi29/requirement-model/pull/2",
)
PR_SOURCE_LOCATION = Reference(
    title="Pull Request #27: 定義位置の表示",
    url="https://github.com/tosi29/requirement-model/pull/27",
)
PR_WAIVER = Reference(
    title="Pull Request #31: waiver",
    url="https://github.com/tosi29/requirement-model/pull/31",
)
PR_DOC = Reference(
    title="Pull Request #32: 仕様書とトレーサビリティ表",
    url="https://github.com/tosi29/requirement-model/pull/32",
)
PR_STATS = Reference(
    title="Pull Request #34: 統計出力",
    url="https://github.com/tosi29/requirement-model/pull/34",
)
PR_TABLE = Reference(
    title="Pull Request #35: 閲覧用テーブル",
    url="https://github.com/tosi29/requirement-model/pull/35",
)
PR_PERMALINK = Reference(
    title="Pull Request #36: permalink",
    url="https://github.com/tosi29/requirement-model/pull/36",
)
PR_SCALE = Reference(
    title="Pull Request #39: 大規模表示とフォーカス",
    url="https://github.com/tosi29/requirement-model/pull/39",
)
PR_IMPACT = Reference(
    title="Pull Request #41: 検索と影響範囲探索",
    url="https://github.com/tosi29/requirement-model/pull/41",
)
PR_UI = Reference(
    title="Pull Request #42: UI 改善",
    url="https://github.com/tosi29/requirement-model/pull/42",
)
PR_PAN = Reference(
    title="Pull Request #30: 画面外ノードへのパン",
    url="https://github.com/tosi29/requirement-model/pull/30",
)
PR_GROUP = Reference(
    title="Pull Request #97: 表示グループ",
    url="https://github.com/tosi29/requirement-model/pull/97",
)
PR_GROUP_LAYOUT = Reference(
    title="Pull Request #99: グループ配置",
    url="https://github.com/tosi29/requirement-model/pull/99",
)
PR_GROUP_BACKGROUND = Reference(
    title="Pull Request #103: グループ背景",
    url="https://github.com/tosi29/requirement-model/pull/103",
)
PR_GROUP_COLORS = Reference(
    title="Pull Request #104: グループ色",
    url="https://github.com/tosi29/requirement-model/pull/104",
)
PR_GROUP_HEIGHT = Reference(
    title="Pull Request #105: グループ高さ",
    url="https://github.com/tosi29/requirement-model/pull/105",
)
PR_ID_COLLISION = Reference(
    title="Pull Request #49: ID 衝突の解消",
    url="https://github.com/tosi29/requirement-model/pull/49",
)
PR_SOURCE_ATTRIBUTE = Reference(
    title="Pull Request #57: Source 属性化",
    url="https://github.com/tosi29/requirement-model/pull/57",
)
PR_EVIDENCE = Reference(
    title="Pull Request #63: evidence 導入",
    url="https://github.com/tosi29/requirement-model/pull/63",
)
PR_ID_PREFIX = Reference(
    title="Pull Request #91: ID 接頭辞",
    url="https://github.com/tosi29/requirement-model/pull/91",
)
PR_LABEL = Reference(
    title="Pull Request #93: ラベル改善",
    url="https://github.com/tosi29/requirement-model/pull/93",
)
PR_SVG_DOM = Reference(
    title="Pull Request #113: SVG DOM の確定実装",
    url="https://github.com/tosi29/requirement-model/pull/113",
)
PR_SVG_PATH = Reference(
    title="Pull Request #114: エッジ曲線の描画",
    url="https://github.com/tosi29/requirement-model/pull/114",
)
PR_GROUP_WRAP = Reference(
    title="Pull Request #115: Requirements 枠の折り返し",
    url="https://github.com/tosi29/requirement-model/pull/115",
)
PR_REFERENCE = Reference(
    title="Pull Request #124: Source から Reference へ移行",
    url="https://github.com/tosi29/requirement-model/pull/124",
)
PR_STATUS = Reference(
    title="Pull Request #131: ノード型ごとの status",
    url="https://github.com/tosi29/requirement-model/pull/131",
)
PR_JS_MODULES = Reference(
    title="Pull Request #132: JavaScript モジュール分割",
    url="https://github.com/tosi29/requirement-model/pull/132",
)
PR_PLAN_MARKDOWN = Reference(
    title="Pull Request #133: plan の Markdown 出力",
    url="https://github.com/tosi29/requirement-model/pull/133",
)
PR_SARIF = Reference(
    title="Pull Request #134: SARIF 出力",
    url="https://github.com/tosi29/requirement-model/pull/134",
)
PR_SARIF_UPLOAD = Reference(
    title="Pull Request #137: SARIF の Code Scanning upload",
    url="https://github.com/tosi29/requirement-model/pull/137",
)
PR_DOM_XSS = Reference(
    title="Pull Request #138: DOM XSS 対策",
    url="https://github.com/tosi29/requirement-model/pull/138",
)
PR_SARIF_SAFETY = Reference(
    title="Pull Request #140: SARIF workflow の安全化",
    url="https://github.com/tosi29/requirement-model/pull/140",
)
PR_TYPESCRIPT = Reference(
    title="Pull Request #144: TypeScript 化と app 分割の最終実装",
    url="https://github.com/tosi29/requirement-model/pull/144",
)
PR_REFERENCE_CLEANUP = Reference(
    title="Pull Request #148: Reference 互換層の削除",
    url="https://github.com/tosi29/requirement-model/pull/148",
)
PR_GRAPH_CONTROLS = Reference(
    title="Pull Request #149: グラフ操作コントロール",
    url="https://github.com/tosi29/requirement-model/pull/149",
)
PR_ARROW_COLOR = Reference(
    title="Pull Request #151: エッジ矢印色の調整",
    url="https://github.com/tosi29/requirement-model/pull/151",
)
EVIDENCE_AST = Reference(
    title="tests/test_astcheck.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_astcheck.py",
    note="AST だけで定義を復元し、実行を禁止するテスト。",
)
EVIDENCE_LOADER = Reference(
    title="tests/test_loader.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_loader.py",
    note="正規化モデルへの読み込みと層 1 検証のテスト。",
)
EVIDENCE_VALIDATE = Reference(
    title="tests/test_validate.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_validate.py",
    note="構造・語彙・status 整合性のテスト。",
)
EVIDENCE_WAIVER = Reference(
    title="tests/test_waivers.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_waivers.py",
    note="抑制と stale waiver のテスト。",
)
EVIDENCE_EXPLAIN = Reference(
    title="tests/test_plan_explain.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_plan_explain.py",
    note="影響探索・explain・plan のテスト。",
)
EVIDENCE_PROPERTIES = Reference(
    title="tests/test_properties.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_properties.py",
    note=(
        "Hypothesis でランダムに生成した要求グラフについて、宣言順の非依存性・"
        "影響範囲の対称性・閉路と孤立 FR の素朴な別実装との一致・抑制の非干渉性を"
        "検証するテスト。"
    ),
)
EVIDENCE_DOC = Reference(
    title="tests/test_doc.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_doc.py",
    note="仕様書とトレーサビリティ表のテスト。",
)
EVIDENCE_SITE = Reference(
    title="tests/test_site.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_site.py",
    note="静的サイト生成と DOM 安全性のテスト。",
)
EVIDENCE_SITE_JS = Reference(
    title="tests/test_site_js.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_site_js.py",
    note="CLI とサイトの図・explain 出力の一致を検証するテスト。",
)
EVIDENCE_STATS = Reference(
    title="tests/test_stats.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_stats.py",
    note="統計の分母・分子・空集合の扱いを検証するテスト。",
)
EVIDENCE_CLI = Reference(
    title="tests/test_cli.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_cli.py",
    note="CLI の終了コードと各出力形式を検証するテスト。",
)
EVIDENCE_GRAPH = Reference(
    title="tests/test_graph.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_graph.py",
    note="グラフ構築・ID 衝突・探索のテスト。",
)
EVIDENCE_BENCH = Reference(
    title="tests/test_bench_example.py",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_bench_example.py",
    note="examples/bench.py の生成結果と実行可能性を検証するテスト。",
)
EVIDENCE_CI = Reference(
    title=".github/workflows/ci.yml",
    url="https://github.com/tosi29/requirement-model/blob/main/.github/workflows/ci.yml",
    note="テスト・lint・型検査・SARIF upload を実行する CI。",
)
EVIDENCE_SITE_CLI_PARITY = Reference(
    title="サイトと CLI の Mermaid 一致テスト",
    url="https://github.com/tosi29/requirement-model/blob/main/tests/test_site_js.py",
    note="test_mermaid_export_matches_req_graph を CI で実行している",
)

# --- ニーズ -----------------------------------------------------------------

NEED_SELF_CHECK = Need(
    id="Need-1",
    text="要求を書く人は、書き方の誤りをレビュー会の前に自分で見つけたい",
    source=[SRC_OWNER, SRC_LEGACY],
    status="approved",
)
NEED_NO_DANGLING = Need(
    id="Need-2",
    text="要求をレビューする人は、どこにも繋がっていない要求が残っていないかを知りたい",
    source=[SRC_OWNER, SRC_IREB],
    status="approved",
)
NEED_IMPACT = Need(
    id="Need-3",
    text="要求を変更する人は、その変更がどこまで波及するのかを変更前に把握したい",
    source=[SRC_OWNER, SRC_LEGACY],
    status="approved",
)
NEED_REVIEW_DIFF = Need(
    id="Need-4",
    text="変更を審査する人は、差分から要求グラフの何が変わったのかを読み取りたい",
    source=[SRC_OWNER],
    status="approved",
)
NEED_LLM_CONTEXT = Need(
    id="Need-5",
    text="要求の判断を LLM に委ねる人は、判断に要る文脈を欠けなく渡したい",
    source=[SRC_SPEC, SRC_OWNER],
    status="approved",
)
NEED_READABLE = Need(
    id="Need-6",
    text="要求を読む関係者は、ツールを入れずに要求の全体像と個々のトレースを見たい",
    source=[SRC_LEGACY],
    status="approved",
)
NEED_METRICS = Need(
    id="Need-7",
    text="要求を管理する人は、モデル全体の充足率と成熟度の分布を数値で把握したい",
    source=[SRC_OWNER],
    status="approved",
)
NEED_CI = Need(
    id="Need-8",
    text="CI を回す人は、既知で意図的な指摘を残したまま、新しい指摘だけで失敗させたい",
    source=[SRC_OWNER],
    status="approved",
)

# --- ゴール -----------------------------------------------------------------

GOAL_LESS_REWORK = Goal(
    id="Goal-1",
    text="要求の不備が後工程で見つかることによる手戻りを減らす",
    motivates=[NEED_SELF_CHECK, NEED_NO_DANGLING, NEED_METRICS, NEED_CI],
    source=[SRC_SPEC, SRC_OWNER, SRC_LEGACY],
    status="approved",
)
GOAL_LESS_SURVEY = Goal(
    id="Goal-2",
    text="要求を変えるたびに繰り返される影響調査の負荷を減らす",
    motivates=[NEED_IMPACT, NEED_REVIEW_DIFF],
    source=[SRC_SPEC, SRC_LEGACY],
    status="approved",
)
GOAL_SHARED_UNDERSTANDING = Goal(
    id="Goal-3",
    text="要求の理解が書き手に依存する度合いを下げる",
    motivates=[NEED_LLM_CONTEXT, NEED_READABLE],
    source=[SRC_SPEC, SRC_OWNER, SRC_LEGACY],
    status="approved",
)

# --- 機能要求: 検証 (層0〜層3) -----------------------------------------------

FR_AST_ONLY = FunctionalRequirement(
    id="FR-1",
    text="定義ファイルの宣言だけからノード集合を復元し、宣言以外の構文を報告すること",
    satisfies=[NEED_SELF_CHECK],
    source=[SRC_SPEC],
    status="implemented",
    realized_by=[PR_INITIAL],
    evidence=[EVIDENCE_AST, EVIDENCE_LOADER],
    acceptance_criteria=[
        "for 文・if 文・関数定義を含む定義ファイルは declarative.forbidden として報告される",
        "宣言だけから成る定義ファイルでは、宣言したノードがすべて復元される",
    ],
)
FR_SYNTAX = FunctionalRequirement(
    id="FR-2",
    text="ノードの必須属性・id の重複・語尾規則の違反を、定義した行番号とともに報告すること",
    satisfies=[NEED_SELF_CHECK],
    source=[SRC_SPEC, SRC_IREB, ISSUE_SOURCE_LOCATION],
    status="implemented",
    realized_by=[PR_INITIAL, PR_SOURCE_LOCATION],
    evidence=[EVIDENCE_LOADER, EVIDENCE_VALIDATE],
    acceptance_criteria=[
        "「〜たい」で終わらない Need の text は syntax.invalid_field として報告される",
        "報告には定義ファイルのパスと行番号が付く",
    ],
)
FR_EDGE_RULES = FunctionalRequirement(
    id="FR-3",
    text=(
        "型規則に違反するエッジ・参照切れ・階層エッジ (refines / part_of) の閉路を"
        "error として報告すること"
    ),
    satisfies=[NEED_NO_DANGLING],
    source=[SRC_SPEC, SRC_IREB],
    status="implemented",
    realized_by=[PR_INITIAL],
    evidence=[EVIDENCE_VALIDATE, EVIDENCE_PROPERTIES],
    acceptance_criteria=[
        "Constraint から Goal へ張ったエッジは structure.edge_type として報告される",
        "存在しない id への参照は structure.dangling_ref として報告される",
        "refines と part_of の閉路は、それぞれ専用のコードで error として報告される",
    ],
)
FR_ORPHAN = FunctionalRequirement(
    id="FR-4",
    text=(
        "どの Goal にも到達できない FR・satisfies されない Need・"
        "張り先の無い QR を warning として報告すること"
    ),
    satisfies=[NEED_NO_DANGLING],
    source=[SRC_SPEC, SRC_INCOSE],
    status="implemented",
    realized_by=[PR_INITIAL],
    evidence=[EVIDENCE_VALIDATE, EVIDENCE_PROPERTIES],
    acceptance_criteria=[
        "Goal に到達できない FR は structure.orphan_fr として報告される",
        "孤立は FR と QR で別のコードとして報告される",
    ],
)
FR_LEXICON = FunctionalRequirement(
    id="FR-5",
    text="辞書に載っている曖昧語を含む本文を warning として報告すること",
    satisfies=[NEED_SELF_CHECK],
    source=[SRC_SPEC, ISSUE_LEXICON],
    status="implemented",
    realized_by=[PR_INITIAL],
    evidence=[EVIDENCE_VALIDATE],
    acceptance_criteria=[
        "「高速に」を含む text は semantics.ambiguous_term として報告される",
        "報告には、その語をどう書き換えるかの助言が付く",
    ],
    suppress=[
        (
            "semantics.ambiguous_term",
            "曖昧語検査そのものの受け入れ基準であり、検出例として辞書の語を引用している。"
            "辞書は語の使用と言及を区別しないため、この指摘は当たらない",
        ),
    ],
)
FR_WAIVER = FunctionalRequirement(
    id="FR-6",
    text=(
        "ノード属性 suppress に書いた (チェックコード, 理由) の組で、"
        "そのノードに出る当該コードの指摘だけを抑制すること"
    ),
    satisfies=[NEED_CI],
    source=[SRC_OWNER, ISSUE_WAIVER],
    status="implemented",
    realized_by=[PR_WAIVER],
    evidence=[EVIDENCE_WAIVER, EVIDENCE_PROPERTIES],
    acceptance_criteria=[
        "理由の無い抑制は層1 のエラーになる",
        "error の抑制は層1 のエラーになる",
        "対象の指摘が出ていない抑制は waiver.stale として報告される",
        "抑制した件数はサマリに残り、--show-suppressed で理由まで読める",
    ],
)
FR_EXIT_CODE = FunctionalRequirement(
    id="FR-7",
    text="指摘の重大度に応じた終了コードを返し、CI にそのまま置けるようにすること",
    satisfies=[NEED_CI],
    source=[SRC_SPEC],
    status="implemented",
    realized_by=[PR_INITIAL],
    evidence=[EVIDENCE_CLI],
    acceptance_criteria=[
        "error が 1 件でもあれば終了コードは 1 になる",
        "--strict では warning と severe でも終了コードは 1 になる",
        "定義ファイルが見つからない場合の終了コードは 2 になる",
    ],
)

# --- 機能要求: 影響分析と LLM 連携 -------------------------------------------

FR_IMPACT = FunctionalRequirement(
    id="FR-8",
    text="指定したノードの上流と下流を辿り、影響部分グラフを抽出すること",
    satisfies=[NEED_IMPACT],
    source=[SRC_SPEC, ISSUE_IMPACT],
    status="implemented",
    realized_by=[PR_INITIAL, PR_IMPACT],
    evidence=[EVIDENCE_EXPLAIN, EVIDENCE_SITE_JS, EVIDENCE_PROPERTIES],
    acceptance_criteria=[
        "辿るエッジ種別を --edges で限定できる",
        "探索の深さを --depth で打ち切れる",
        "--undirected でエッジの向きを無視して辿れる",
    ],
)
FR_EXPLAIN = FunctionalRequirement(
    id="FR-9",
    text="影響部分グラフの本文と根拠を、LLM に渡せる書式に整形して出力すること",
    refines=[FR_IMPACT],
    satisfies=[NEED_LLM_CONTEXT],
    source=[SRC_SPEC, SRC_OWNER, ISSUE_EVIDENCE],
    status="implemented",
    realized_by=[PR_INITIAL, PR_EVIDENCE],
    evidence=[EVIDENCE_EXPLAIN, EVIDENCE_SITE_JS],
    acceptance_criteria=[
        "出力には各ノードの text と evidence が含まれる",
        "--json で機械可読な形でも出せる",
    ],
)
FR_PLAN = FunctionalRequirement(
    id="FR-10",
    text=(
        "git の前版の定義ファイルを読み、ノード単位とフィールド単位の構造差分と、"
        "変更されたノードの影響範囲を出すこと"
    ),
    satisfies=[NEED_REVIEW_DIFF],
    source=[SRC_SPEC],
    status="implemented",
    realized_by=[PR_INITIAL],
    evidence=[EVIDENCE_EXPLAIN, EVIDENCE_PROPERTIES],
    acceptance_criteria=[
        "定義の並べ替えだけの変更は差分として出ない (出所は比較対象に含めない)",
        "比較先のリビジョンを --rev で指定できる",
    ],
)

# --- 機能要求: 出力と閲覧 ----------------------------------------------------

FR_DOC = FunctionalRequirement(
    id="FR-11",
    text="モデルから仕様書とトレーサビリティ表を生成すること",
    satisfies=[NEED_READABLE],
    source=[SRC_LEGACY, ISSUE_DOC],
    status="implemented",
    realized_by=[PR_INITIAL, PR_DOC],
    evidence=[EVIDENCE_DOC],
    acceptance_criteria=[
        "仕様書は 5 節構成で、どのノードも必ずいずれかの節に現れる",
        "トレーサビリティ表はエッジ型ごとに 1 枚出て、トレースの無い行と列を併記する",
        "表は Markdown と CSV の両方で出せる",
    ],
)
FR_SITE = FunctionalRequirement(
    id="FR-12",
    text="モデルから、ブラウザで閲覧できる静的サイトを生成すること",
    satisfies=[NEED_READABLE],
    source=[
        SRC_OWNER,
        SRC_LEGACY,
        ISSUE_NO_REDRAW,
        ISSUE_UI,
        ISSUE_LABEL,
        ISSUE_PAN,
        ISSUE_SVG_DOM,
        ISSUE_GROUP,
        ISSUE_GROUP_ARCHITECTURE,
        ISSUE_JS_MODULES,
        ISSUE_SITE_LABELS,
        ISSUE_GRAPH_CONTROLS,
        ISSUE_TYPESCRIPT,
    ],
    status="implemented",
    realized_by=[
        PR_INITIAL,
        PR_UI,
        PR_PAN,
        PR_LABEL,
        PR_GROUP,
        PR_GROUP_LAYOUT,
        PR_GROUP_BACKGROUND,
        PR_GROUP_COLORS,
        PR_GROUP_HEIGHT,
        PR_SVG_DOM,
        PR_SVG_PATH,
        PR_GROUP_WRAP,
        PR_JS_MODULES,
        PR_TYPESCRIPT,
        PR_GRAPH_CONTROLS,
        PR_ARROW_COLOR,
    ],
    evidence=[EVIDENCE_SITE, EVIDENCE_SITE_JS],
    acceptance_criteria=[
        "生成物を静的ファイルとして配るだけでブラウザから閲覧できる",
        "ノードを選ぶと影響範囲が色分けされ、指摘の一覧から該当ノードへ飛べる",
        "表示中の図を SVG ファイルとして保存できる",
    ],
)
FR_FIT_WHOLE = FunctionalRequirement(
    id="FR-13",
    text="図の初期表示で、グラフ全体を 1 画面に収めること",
    refines=[FR_SITE],
    satisfies=[NEED_READABLE],
    source=[SRC_OWNER, ISSUE_SCALE],
    status="implemented",
    realized_by=[PR_SCALE],
    evidence=[EVIDENCE_SITE],
    acceptance_criteria=[
        "読み込み直後の倍率は、全ノードが表示領域に入る値になる",
    ],
)
FR_TABLE = FunctionalRequirement(
    id="FR-14",
    text=(
        "閲覧用サイトに表形式の一覧を設け、列見出しで並べ替えられるようにし、"
        "同値の行の並びを安定させること"
    ),
    refines=[FR_SITE],
    satisfies=[NEED_READABLE],
    source=[SRC_LEGACY, ISSUE_TABLE],
    status="implemented",
    realized_by=[PR_TABLE],
    evidence=[EVIDENCE_SITE, EVIDENCE_SITE_JS],
    acceptance_criteria=[
        "同値の行は正規化 JSON の並び (型順 → id 順) で決まり、押すたびに入れ替わらない",
        "値の無い行は昇順でも降順でも末尾に置かれる",
    ],
    suppress=[
        (
            "semantics.ambiguous_term",
            "「安定」はソートの安定性を指す技術用語で、可用性の指標に置き換える助言は"
            "当たらない。プロジェクト固有語を辞書から外せるようになれば解消する (#7)",
        ),
    ],
)
FR_PERMALINK = FunctionalRequirement(
    id="FR-15",
    text="選択したノードと表示の絞り込みを URL に載せ、同じ画面を相手にも出せるようにすること",
    refines=[FR_SITE],
    satisfies=[NEED_READABLE],
    source=[SRC_OWNER, ISSUE_PERMALINK],
    status="implemented",
    realized_by=[PR_PERMALINK],
    evidence=[EVIDENCE_SITE_JS],
    acceptance_criteria=[
        "既定値のままの項目は URL に書かれない",
        "解釈できない値は黙って捨て、読み込み後の URL は解釈できた形に直る",
    ],
)
FR_STATS = FunctionalRequirement(
    id="FR-16",
    text="ノード数・エッジ数・充足率・曖昧語密度を数え、判定を伴わない形で出すこと",
    satisfies=[NEED_METRICS],
    source=[SRC_OWNER, ISSUE_STATS],
    status="implemented",
    realized_by=[PR_STATS],
    evidence=[EVIDENCE_STATS],
    acceptance_criteria=[
        "閾値を持たず、終了コードは常に 0 になる",
        "率が 100% に満たない行には未達のノード id が並ぶ",
        "母数が 0 のときの率は - (JSON では null) になる",
    ],
)
FR_EXPORT = FunctionalRequirement(
    id="FR-17",
    text="正規化 JSON と Mermaid / DOT の図を出力すること",
    satisfies=[NEED_READABLE],
    source=[SRC_SPEC],
    status="implemented",
    realized_by=[PR_INITIAL],
    evidence=[EVIDENCE_CLI, EVIDENCE_SITE],
    acceptance_criteria=[
        "正規化 JSON の各ノードに定義位置 (file:line) が入る",
        "Mermaid はそのまま Markdown に貼れる",
    ],
)

FR_STATUS_BY_TYPE = FunctionalRequirement(
    id="FR-27",
    text="ノード型ごとに意味のある status だけを許可し、合意状態の参照整合を検査すること",
    satisfies=[NEED_SELF_CHECK],
    source=[SRC_OWNER, ISSUE_STATUS_BY_TYPE],
    status="implemented",
    realized_by=[PR_STATUS],
    evidence=[EVIDENCE_VALIDATE, EVIDENCE_SITE],
    acceptance_criteria=[
        "Goal・Need・Constraint では proposed と approved だけを許可する",
        "FR・QR では proposed・approved・implemented・verified を許可する",
        "合意済みノードから proposed ノードへの参照を structure.status_inconsistent として報告する",
    ],
)

FR_CONSTRAINT_FORM = FunctionalRequirement(
    id="FR-32",
    text="source の無い Constraint と、能力を述べる語尾の Constraint を warning として報告すること",
    satisfies=[NEED_SELF_CHECK],
    source=[SRC_OWNER, SRC_IREB],
    status="implemented",
    evidence=[EVIDENCE_VALIDATE],
    acceptance_criteria=[
        "source が空の Constraint は structure.unsourced_constraint として報告される",
        "「〜できるようにすること」で終わる Constraint は semantics.capability_constraint として報告される",
        "「〜しないようにすること」で終わる Constraint と、FR・QR の能力の語尾は報告されない",
    ],
)

# --- 機能要求: 後から追加された機能・未着手 ---------------------------------

FR_PLAN_MARKDOWN = FunctionalRequirement(
    id="FR-18",
    text="構造差分と影響範囲を Mermaid 図付き Markdown で出力し、PR コメントに貼れる形にすること",
    refines=[FR_PLAN],
    satisfies=[NEED_REVIEW_DIFF],
    source=[SRC_OWNER, ISSUE_PLAN_MARKDOWN],
    status="implemented",
    realized_by=[PR_PLAN_MARKDOWN],
    evidence=[EVIDENCE_EXPLAIN, EVIDENCE_CI],
    acceptance_criteria=[
        "出力は GitHub の Markdown としてそのまま読める",
        "差分が無いときは、差分が無いことが 1 行で分かる",
        "追加・削除・影響ノードをそれぞれ緑・赤・黄で表示する",
        "追加エッジを緑の実線、削除エッジを赤の破線で表示し、付け替え前の参照先も図に含める",
        "--fail-on-impact で指定 status の影響ノードがあれば終了コード 1 を返す",
    ],
)
FR_CONFIG = FunctionalRequirement(
    id="FR-19",
    text="プロジェクト固有の曖昧語と、検査ごとの有効・無効を設定ファイルで宣言できるようにすること",
    satisfies=[NEED_SELF_CHECK],
    source=[SRC_OWNER, ISSUE_CONFIG],
    acceptance_criteria=[
        "設定ファイルに書いた語が曖昧語として報告される",
        "設定ファイルから外した語は報告されなくなる",
        "設定ファイルが無くても既定の辞書で動く",
    ],
)
FR_MCP = FunctionalRequirement(
    id="FR-20",
    text="MCP サーバとして validate / explain / impact を公開すること",
    satisfies=[NEED_LLM_CONTEXT],
    source=[SRC_OWNER, ISSUE_MCP],
    acceptance_criteria=[
        "MCP クライアントから 3 つの操作を呼び出せる",
        "返す内容は同名の CLI の --json 出力と一致する",
    ],
)
FR_MORE_CHECKS = FunctionalRequirement(
    id="FR-21",
    text="測定不能な QR・status の後退・id の命名規則違反を検査すること",
    satisfies=[NEED_SELF_CHECK],
    source=[SRC_OWNER, SRC_IREB, ISSUE_MORE_CHECKS],
    acceptance_criteria=[
        "数値を含まない QR の text が報告される",
        "追加する検査はいずれもチェックコードを持ち、抑制の可否が定義されている",
    ],
)
FR_SARIF = FunctionalRequirement(
    id="FR-22",
    text="指摘を SARIF 形式で出力し、GitHub Code Scanning に載せられるようにすること",
    satisfies=[NEED_CI],
    source=[SRC_OWNER, ISSUE_SARIF, ISSUE_SARIF_UPLOAD],
    status="implemented",
    realized_by=[PR_SARIF, PR_SARIF_UPLOAD, PR_SARIF_SAFETY],
    evidence=[EVIDENCE_CLI, EVIDENCE_CI],
    acceptance_criteria=[
        "出力は SARIF 2.1.0 のスキーマに適合する",
        "指摘がファイルと行に紐づき、PR の差分上に表示される",
    ],
)
FR_SVG = FunctionalRequirement(
    id="FR-23",
    text="Graphviz のレイアウトを用いて SVG の図を書き出すこと",
    satisfies=[NEED_READABLE],
    source=[SRC_OWNER, ISSUE_SVG],
    acceptance_criteria=[
        "Graphviz が入っていない環境では、その旨を伝えて終了コード 2 で終わる",
    ],
)
FR_ID_COLLISION = FunctionalRequirement(
    id="FR-24",
    text="記号だけが異なる id を持つノードを、図の上でも別のノードとして描き分けること",
    satisfies=[NEED_READABLE],
    source=[SRC_OWNER, ISSUE_ID_COLLISION],
    status="implemented",
    realized_by=[PR_ID_COLLISION, PR_ID_PREFIX],
    evidence=[EVIDENCE_GRAPH, EVIDENCE_SITE],
    acceptance_criteria=[
        "FR.1 と FR-1 を含むモデルの Mermaid 出力に、2 つのノードが別々に現れる",
    ],
)
FR_SOURCE_AS_ATTRIBUTE = FunctionalRequirement(
    id="FR-25",
    text="ノードの説明に、そのノードの外部参照 (源泉・実現箇所・根拠) の題名・補足・URL を併記すること",
    satisfies=[NEED_READABLE, NEED_LLM_CONTEXT],
    source=[SRC_OWNER, ISSUE_SOURCE_ATTRIBUTE, ISSUE_REFERENCE],
    status="implemented",
    realized_by=[PR_SOURCE_ATTRIBUTE, PR_REFERENCE, PR_REFERENCE_CLEANUP],
    evidence=[EVIDENCE_EXPLAIN, EVIDENCE_SITE],
    acceptance_criteria=[
        "req explain の各ノードに Source / Realized by / Evidence の Reference 行が出る",
        "閲覧用サイトの詳細ペインに外部参照欄が出る",
    ],
)
FR_FOCUS = FunctionalRequirement(
    id="FR-26",
    text="独立した分析タブで起点を固定し、影響するノードだけを表示して詳細と経路を確認できること",
    refines=[FR_SITE],
    satisfies=[NEED_READABLE],
    source=[SRC_OWNER, SRC_BENCH, ISSUE_SCALE, ISSUE_IMPACT],
    status="implemented",
    realized_by=[PR_SCALE, PR_IMPACT],
    evidence=[
        EVIDENCE_SITE_JS,
        EVIDENCE_BENCH,
        Reference(
            title="フォーカス分析のロジック・DOM 操作テスト",
            url="https://github.com/tosi29/requirement-model/tree/main/tests/js",
            note="focus.test.ts と focus_ui.test.ts が起点固定・影響範囲・タブ操作・経路・URL 復元を検証する。",
        ),
    ],
    acceptance_criteria=[
        "グラフでノードを選択してフォーカス分析タブに入ると、影響するノードとその間のエッジだけが表示される",
        "深さ (1〜3 ホップ) を選ぶと、図に描かれるのは起点からその深さまでのノードだけになる",
        "図内の別のノードを選んでも起点は変わらず、詳細の対象と経路の強調だけが変わる",
        "詳細の対象と起点を結ぶ経路のノードとエッジが強調される",
    ],
)

# --- 品質要求 ---------------------------------------------------------------

QR_READABLE_ZOOM = QualityRequirement(
    id="QR-1",
    text="図に描かれるノードのラベルが読める倍率 (0.5 倍以上) を保つこと",
    qualifies=[FR_FOCUS],
    source=[SRC_BENCH, SRC_OWNER, ISSUE_SCALE],
    status="approved",
    realized_by=[PR_SCALE],
    evidence=[EVIDENCE_BENCH],
    acceptance_criteria=[
        "300 ノードの合成モデルで、フォーカス 2 ホップ表示の倍率が 0.5 倍以上である",
    ],
)
QR_SITE_CLI_PARITY = QualityRequirement(
    id="QR-3",
    text="閲覧用サイトが書き出す図と CLI が出す図を、一字一句一致させること",
    qualifies=[FR_SITE],
    source=[SRC_OWNER],
    status="verified",
    realized_by=[PR_INITIAL, PR_TYPESCRIPT],
    evidence=[EVIDENCE_SITE_CLI_PARITY],
)
QR_KEYBOARD = QualityRequirement(
    id="QR-4",
    text="閲覧用サイトのすべての操作要素を、キーボードだけで辿れるようにすること",
    qualifies=[FR_SITE],
    source=[SRC_OWNER, ISSUE_UI],
    status="implemented",
    realized_by=[PR_UI, PR_TYPESCRIPT],
    evidence=[EVIDENCE_SITE, EVIDENCE_SITE_JS],
    acceptance_criteria=[
        "一覧・表・指摘の各行に tab キーだけで到達でき、Enter で開ける",
        "SVG の各ノードに tab キーで到達でき、Enter または Space で選択できる",
        "フォーカスの位置がマウス操作以外では常に見える",
    ],
)
QR_SITE_DOM_SAFETY = QualityRequirement(
    id="QR-5",
    text=(
        "閲覧用サイトで、モデル由来の値を HTML として解釈せず、"
        "https・http・about の scheme の URL だけをリンクにすること"
    ),
    qualifies=[FR_SITE],
    source=[SRC_OWNER, ISSUE_DOM_XSS],
    status="implemented",
    realized_by=[PR_DOM_XSS],
    evidence=[EVIDENCE_SITE],
    acceptance_criteria=[
        "HTML タグを含む node id・本文・外部参照・指摘は文字列として表示される",
        "javascript: scheme の URL はリンクにならない",
    ],
)
QR_OFFLINE_SITE = QualityRequirement(
    id="QR-6",
    text="描画ライブラリを同梱して生成した閲覧用サイトを、外部ホストへ 1 件も通信せずに表示できること",
    qualifies=[FR_SITE],
    source=[SRC_OWNER],
    status="implemented",
    acceptance_criteria=[
        "--assets local で生成し、出力先に描画ライブラリを置いたサイトは、"
        "ネットワークを遮断したブラウザでもグラフとテーブルを表示できる",
    ],
)

# --- 制約 -------------------------------------------------------------------
# 理由が Need から辿れず、要求モデルの外 (ここでは実装指示書 #1) から課された条件。
# 禁止形・限定形・指定形で書く。

CONSTRAINT_NO_EXEC = Constraint(
    id="Constraint-1",
    text="定義ファイルを実行しないこと",
    constrains=[FR_AST_ONLY, FR_PLAN],
    source=[SRC_SPEC],
    status="approved",
)
CONSTRAINT_PYDANTIC_ONLY = Constraint(
    id="Constraint-2",
    text="実行時の依存を pydantic だけに保つこと",
    constrains=[FR_MCP, FR_SVG],
    source=[SRC_SPEC],
    status="approved",
)
CONSTRAINT_GIT_ONLY = Constraint(
    id="Constraint-3",
    text="モデルの保存と履歴の管理に、RDB と外部ストレージを用いないこと",
    constrains=[FR_PLAN],
    source=[SRC_SPEC],
    status="approved",
)
CONSTRAINT_NO_LLM_CALL = Constraint(
    id="Constraint-5",
    text="LLM API を呼び出さないこと",
    constrains=[FR_EXPLAIN, FR_MCP],
    source=[SRC_SPEC],
    status="approved",
)


# --- 表示グループ -----------------------------------------------------------

GROUP_VALIDATION = RequirementGroup(
    id="validation",
    label="検証",
    order=10,
    members=[
        FR_AST_ONLY,
        FR_SYNTAX,
        FR_EDGE_RULES,
        FR_ORPHAN,
        FR_LEXICON,
        FR_WAIVER,
        FR_EXIT_CODE,
        FR_STATUS_BY_TYPE,
        FR_CONSTRAINT_FORM,
        CONSTRAINT_NO_EXEC,
    ],
)
GROUP_ANALYSIS = RequirementGroup(
    id="analysis",
    label="影響分析・LLM連携",
    order=20,
    members=[
        FR_IMPACT,
        FR_EXPLAIN,
        FR_PLAN,
        CONSTRAINT_GIT_ONLY,
        CONSTRAINT_NO_LLM_CALL,
    ],
)
GROUP_PRESENTATION = RequirementGroup(
    id="presentation",
    label="出力と閲覧",
    order=30,
    members=[
        FR_DOC,
        FR_SITE,
        FR_FIT_WHOLE,
        FR_TABLE,
        FR_PERMALINK,
        FR_STATS,
        FR_MCP,
        FR_SVG,
        FR_ID_COLLISION,
        FR_SOURCE_AS_ATTRIBUTE,
        FR_FOCUS,
        QR_READABLE_ZOOM,
        QR_SITE_CLI_PARITY,
        QR_KEYBOARD,
        QR_SITE_DOM_SAFETY,
        QR_OFFLINE_SITE,
        CONSTRAINT_PYDANTIC_ONLY,
    ],
)

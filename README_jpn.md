<!-- =============================================================================
HYDRA-UMC-LOCAL-TECHNICIAN - Local, policy-gated maintenance assistant
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/HYDRA_UMC_BANNER.svg" alt="HYDRA-UMC-LOCAL-TECHNICIAN banner" width="100%">
</p>

# 🤖 HYDRA-UMC-LOCAL-TECHNICIAN

<p align="center"><a href="README.md">🇺🇸 English</a> | <a href="README_spa.md">🇪🇸 Español</a> | <a href="README_fra.md">🇫🇷 Français</a> | <a href="README_ita.md">🇮🇹 Italiano</a> | <a href="README_deu.md">🇩🇪 Deutsch</a> | <a href="README_zho.md">🇨🇳 简体中文</a> | 🇯🇵 <b>日本語</b> | <a href="README_por.md">🇵🇹 Português</a></p>

### 🛡️ ポリシーで権限を制御されたローカルAI技術者

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0--or--later-blue.svg" alt="GPL 3.0 or later">
  <img src="https://img.shields.io/badge/Language-Python%203.11%2B-blue.svg" alt="Language">
  <img src="https://img.shields.io/badge/Core-stdlib%20only-brightgreen.svg" alt="Core">
  <img src="https://img.shields.io/badge/Phase-1%2C%203%20%26%204%20of%206%20complete-367BF5.svg" alt="Phase">
  <img src="https://img.shields.io/badge/Tests-546%20passing-2ea44f.svg" alt="Tests">
  <img src="https://img.shields.io/badge/Version-0.2.7-0f6cbd.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-0F6CBD.svg" alt="Maturity">
</p>

---

**正直な現状確認 - 今日実際に動くもの:** リスクレベルポリシー(`policy/risk_levels.py`)、固定のツール許可リスト(`policy/tool_matrix.py`)、5 つの契約バリデーター(`contracts.py` + `contracts/*.schema.json`)、インジェクション防御境界(`knowledge/trust.py`、`knowledge/redaction.py`)、ローカルTF-IDF知識インデックス(`knowledge/index.py`、フェーズ1)、宣言済みの10個のOBSERVEツールすべてに実際のハンドラーがある(`orchestrator/dispatch.py` + `orchestrator/allowlist.py`: `service.status`、`storage.usage`、`network.port_status`、`network.connectivity`、`system.temperature`、`manifest.read`、`logs.read`、`process.list`、`update.pending`、`knowledge.search`)、実際の `EvidenceBundle`/`MaintenanceProposal` 構築(`escalation/evidence.py`、`escalation/proposal.py`、フェーズ4)、そしてそれらすべての上に実際のCLI(`tools list`/`tools call`/`escalation evidence`/`escalation propose`、フェーズ5自身の最初のスライス)はテスト済みである(`tests/unit/` と `tests/adversarial/` 全体で 546 件のテストと 149 件のサブテストが成功) - フェーズ1・フェーズ3・フェーズ4は完了し、フェーズ5は開始した。`update.pending` は実際にGitHubを確認するためにオプションの依存関係 `hydra-umc-updater`(`update-check` extra)を必要とし、それがない場合は正直に(`available: false`)劣化する。モデルは組み込まれておらず（オプションのアシスタントは設定されたチャットエンドポイントに接続して助言を書くだけ）、このリポジトリのどこにも HYDRA-UMC-SERVER との統合はまだ存在せず、このコードのどこも `MaintenanceProposal` に対してまだ行動を起こせない——下記ロードマップのフェーズ5の残り(HYDRA-UMC-SERVERと統合されたAPI、および音声)は依然として完全に願望であり、裏付けとなるコードは一切ない。これまでに何が実際に出荷されたかは `CHANGELOG.md` を参照。

**署名付きの結果。** `ToolResult` は、それを作成した `tool` を示し、ローカルの鍵(`HYDRA_UMC_LOCAL_TECHNICIAN_RESULT_KEY`、またはリポジトリ外のファイルを指す `..._FILE`、16 文字以上)が設定されている場合は、結果全体の正規化 JSON に対する HMAC-SHA256 の `signature` を持ちます。証拠バンドルの作成では、署名のない結果、偽造された結果、別のツールのものとして提示された結果は拒否されます。鍵がなければ従来どおり何も署名せず何も拒否しません。2 つのフィールドは契約上オプションなので、以前の結果も有効です。

**任意のツール（既定では閉じています）。** `journal.read`（許可リストにあるユニットの systemd ジャーナル）と `server.metrics`（許可リストにあるメトリクスのエンドポイントの数値サンプル）は、設定ファイルが有効にする（`tools.journalRead.enabled`、`tools.serverMetrics.enabled`）まで、何かを読む前に拒否されます。上の 10 個には含まれません。

---

> **安全性とセキュリティの現状:** このエコシステムは認証された安全システムではありません。ハードウェアの E-STOP 経路、ファームウェアが強制する制限やインターロックはまだありません。動作コマンドで実機が動いたのは 3D プリンターとピックアンドプレース機だけで(CNC やレーザーは未実施)、ここでの停止はいずれも安全機能ではありません。ファームウェアイメージは CRC-32 と Ed25519 署名で検査し、リリースビルドは公開済みの開発用鍵を拒否します(リレーの先の URTC のブートローダーは共有鍵を使わなくなりました。メイン基板が公開鍵の表に対して Ed25519 のレコードを検証し、拡張ボードはメイン基板がそのイメージ自体を確認した場合にだけイメージをインストールします)。TLS と相互 TLS は任意で、既定では無効です。独自基板はまだ実装も試験もされていません。ここに書かれた内容を人の安全のために頼る前に、[セキュリティベースライン](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md)と[脅威モデル](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md)をお読みください。

---

## 📋 ひと目で

| | |
|---|---|
| バージョン | `0.2.7` |
| 成熟度 | 機能する |
| テスト | 546 (`python -m pytest -q tests`) |
| 技術 | Python 3.11+ / JSON Schema / HailoRT GenAI (optional, later phase) / systemd (cm5 role, Linux only) |
| 対象 | HYDRA-UMC セルの Raspberry Pi CM5 |
| 実機での確認 | シミュレーションのみ：エミュレーター、模擬部品、シミュレーターで試験済み。このバージョンについて実機での動作記録はありません |

**移動：** [概要](#-概要) · [アーキテクチャ](#-アーキテクチャ) · [クイックスタート](#-クイックスタート) · [テスト](#-テスト) · [リポジトリの構成](#-リポジトリの構成) · [関連プロジェクト](#-関連プロジェクト)

## 🚦 プロジェクトの状況

各行はこのリポジトリの一部分で、信号は今日どこまで進んでいるかを示します。計画ではなく、リポジトリが示せるもの（テスト、ビルド、実行）に基づいて書かれています。

🟢 完了・検証済み · 🟡 動作する（既知の制限あり） · 🟠 一部のみ、または未検証 · 🔴 未実装または動作しない

| 領域 | 状態 | ここでの意味 |
|---|---|---|
| ソフトウェア | 🟡 | 主な目的では動作します。足りない点はこの README の正直さの確認に書かれています |
| テスト | 🟢 | 自動テスト 546 件。変更のたびに実行されます |
| 実機 | 🟠 | シミュレーションのみ：エミュレーター、模擬部品、シミュレーターで試験済み。このバージョンについて実機での動作記録はありません |
| インターフェースとプロトコル | 🟡 | 提供するルートやメッセージは文書化され、クライアントで試験済みです。すべてのクライアントがまだ使ったわけではありません |
| 連携 | 🟠 | メッセージとルートは SDK の共通契約に照らして検証されていますが、実機と一緒に動かしたことはありません |
| セキュリティ | 🟡 | アクセス制御、入力の制限、署名のいずれかは実装されコンピューター上で試験済みですが、プロジェクト外の誰もレビューしていません |
| デプロイ | 🟠 | インストーラーはありますが、CM5 のテストベンチでサービスとして実行したことはまだありません |
| 運用 | 🟠 | ログは出力しますが、メトリクスや健全性のエンドポイントはまだありません |
| ドキュメント | 🟢 | 8 言語の README。変更のたびにマニフェストと照合されます |

## 🎯 概要

HYDRA-UMC-LOCAL-TECHNICIAN は HYDRA-UMC エコシステム自身のための専用ロー
カルAIです。エコシステム自身のサービスやノードを観察し、説明し、診断し、
保守を提案します - 新しい基盤モデルを訓練することは決してなく、テキストを
生成することによって行動することも決してありません。ターゲットプラット
フォームは CM5 で、インストール後は Hailo-10H アクセラレータを使用します
が、フェーズ0はそのどちらも必要としません。本リリースのすべては純粋な
データを検証する純粋な Python です。

**譲れない原則:** AI は応答を生成することによって権限を得ることは決して
ありません。ポリシー、権限、人間による確認がすべての実際の行動を決定しま
す - モデル自身の言葉では決してありません。

本リリースは、独立して有用な8つの実在する要素をもたらします:

1. **リスクレベル・ポリシー**（`policy/risk_levels.py`）- `INFORM` から
   `PHYSICAL_ACTION` までの6つの順序付けられたレベルで、それぞれに実際の
   テスト済みポリシー（ツールを読み取れるか、変更できるか、確認が必要か、
   実装されているか）があります。上位2レベルは契約の完全性のためだけに
   宣言されており、このコード内のどこにも実装されていません。
2. **ツール・マトリクス**（`policy/tool_matrix.py`）- 10個の実在する
   `OBSERVE` レベルのツール名からなる固定の許可リスト。この辞書に存在し
   ないツール名は絶対に呼び出せません、それだけです - 10個すべてが
   すでに実際のハンドラーに接続されています(下記の項目5と6を参照)。
3. **実際の契約**（`contracts/*.schema.json` + `contracts.py`）-
   `ToolRequest`、`ToolResult`、`MaintenanceProposal`、`EvidenceBundle`、
   `PatchVerificationReport` は、それぞれに規範的なJSON Schema
   ファイルと、そこからフィールド単位でそのままコピーされた、標準
   ライブラリのみの Python バリデータがあります。
4. **インジェクション防御境界**（`knowledge/trust.py` +
   `knowledge/redaction.py`）- 信頼できないコンテンツ（README、ログ行、
   コミットメッセージ）は常に `UntrustedText` としてラップされ、これは
   ツール呼び出しを生成できるメソッドを一切持たない型です。この
   コードベースで `ToolRequest` を構築する唯一の実際の方法は、すでに型付
   けされ、すでに分離されたフィールドを受け取り、オブジェクトが存在する
   前に、未登録または未実装のツール名を拒否します。
5. **ツール・オーケストレーター**（`orchestrator/dispatch.py` +
   `orchestrator/allowlist.py`、フェーズ3）- `dispatch_tool_request()`
   はすでに検証済みの `ToolRequest` を実際に実行し、実際の `ToolResult`
   を返します: `service.status`（実際の `systemctl is-active`）、
   `storage.usage`（`shutil.disk_usage`）、`network.port_status`（実際の
   ソケットプローブ）、`network.connectivity`（エンドポイント自身の実際の
   ステータスコードを報告する実際のHTTP GET - `network.port_status` とは
   本質的に異なるチェックであり、HYDRA-UMC-OPS-AGENT 自身の `inventory.py`
   が単純なTCP接続と実際のヘルスGETの間で引いているのと同じ実際の区別で
   す)、`system.temperature`（実際のLinuxサーマルゾーンsysfsパス)、
   `manifest.read`（実際の `hydra-umc.project.json` の読み取り)、
   `logs.read`（許可リストに載ったログファイルの範囲限定でマスキング
   済みの末尾)、`process.list`（`/proc/<pid>/cmdline` に対する実際の
   許可リストに載った部分文字列一致)、そして `update.pending`（
   HYDRA-UMC-UPDATER 自身の実際のGitHub検出とバージョン比較を再利用する、
   オプションの依存関係)。これらのいずれも生のパス・ホスト・ポート・
   URL・ユニット名・パターンを直接受け付けません - 固定の
   `OrchestratorConfig` を通じて解決される短いシンボル名だけであり、
   毒された文書自身のテキストが任意の実在ターゲットを名指しすること
   は決してなく、すでに許可リストに載った名前だけです。
   ハンドラが返すものは境界で上限が設けられ、秘密情報が伏せられます。プロセスのコマンドライン、知識の抜粋、証拠パッケージのログ行は `logs.read` と同じ秘密情報の伏せ字処理を通り、`manifest.read` は短い文字列を 4 つだけ返し、`network.connectivity` はリダイレクトに従わず報告します。
6. **検索可能な知識インデックス**（`knowledge/index.py`、フェーズ1）
   - 実際のローカルTF-IDF検索エンジン(tokenize/build_index/search)で、
   HYDRA-UMC-DOCS-QA 自身のすでにテスト済みの `index.py` から変更なし
   で移植されており、Markdownソース(見出しで区切られた断片)とJSON
   ソース(マニフェストや契約スキーマはオブジェクトの途中で有用に分割
   されることは決してないため、断片ごとにファイル全体)向けの新しい
   範囲限定の取り込みが加わっています。10番目のツール
   `knowledge.search` として、`orchestrator/allowlist.py` の新しい
   `resolve_knowledge_source()` を通じて接続されています: 呼び出し側は
   すでに許可リストに載ったシンボリックなソース名だけを指定でき、生の
   パスは決して指定できず、返される実際の一致はハンドラーを出る前に
   常に `UntrustedText` としてラップされたままです。走査自体も
   (ファイル数、ファイルごとのサイズで)範囲限定されており、正当に
   許可リストに載ったルートであっても - 決して盲目的にならず、決して
   ディスク全体にはなりません。
7. **エスカレーション: 証拠と提案**（`escalation/`、フェーズ4）-
   `evidence.assemble_evidence_bundle()` は、すでに実行され、すでに検証
   済みの実際の `ToolResult` のバッチを実際の `EvidenceBundle` に変換し
   ます - HYDRA-UMC-OPS-AGENT 自身の `incident.py` と同じパターンで、
   すでに観測されたデータからの純粋な導出であり、AI呼び出しでは決して
   ありません。`proposal.propose_maintenance()` は `MaintenanceProposal`
   の実際のコンストラクタ・バリデータです - 意図的に生成器ではありませ
   ん。推論エンジンがまだ存在せず、このプロジェクト自身の譲れない原則
   が診断の捏造を禁じているためです。今日は人間のオペレーターだけが
   `diagnosis`/`steps`/`rollback` を提供します。このモジュールが追加す
   る唯一の実際の防御策は、`citedEvidence` の各エントリが実際に観測さ
   れたツール結果自身の `evidence` フィールドと文字通り一致しなければ
   ならないというもので、そうでなければ提案はそのまま拒否されます。
   `confirmationRequired` は呼び出し側が設定できるものでは決してなく、
   常に `policy/risk_levels.py` 自身のポリシーが提案の宣言されたリスク
   について既に定めている通りの値になります。このコードのどこも
   `MaintenanceProposal` に対してまだ行動を起こせません。
8. **CLI表面**（`cli.py`、フェーズ5自身の最初の実際のスライス）-
   `tools list`/`tools call` と `escalation evidence`/`escalation
   propose` は、上記の各要素に初めて実際のコマンドラインを与えます
   (これまではそれぞれテストからしか到達できませんでした)。独自の権限
   は一切追加しません: `tools call` は各テストがすでに呼び出している
   のと同じ `build_tool_request_from_model_output()` で `ToolRequest`
   を構築し、同じ `dispatch_tool_request()` で実行します - OBSERVEを
   超えるものはこのコードのどこにも実装されていないため、依然として
   OBSERVEレベルのツールにしか到達できません。`--config` はJSONファイル
   から実際の `OrchestratorConfig` を読み込みます(省略時は
   `default_config()` にフォールバック); コマンドライン自体で生のパス・
   ホスト・ポートを指定する方法は依然としてありません。

```
$ hydra-umc-local-technician contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
VALID: tests/fixtures/tool_request.valid.json (ToolRequest)

$ hydra-umc-local-technician contracts validate tests/fixtures/tool_request.invalid.json --contract ToolRequest
INVALID: tests/fixtures/tool_request.invalid.json (ToolRequest): ...
```

本リリースにはデフォルト/引数なしの呼び出しも GUI もありません -
完全で実際のコマンド範囲については
[docs/CLI_REFERENCE.md](docs/CLI_REFERENCE.md) を参照してください。

## 🧩 HYDRA-UMC での役割

**HYDRA-UMC-LOCAL-TECHNICIAN** はエコシステムのローカルな保守アシスタントです。観察し、説明し、提案しますが、モデルの出力した文章が動作の権限になることはありません。ツールは許可リストにある読み取り専用のもので、見つけたことは証拠と提案として人または `HYDRA-UMC-OPS-AGENT` に渡されます。

> **プラットフォーム：** この README の「CM5」は、現在動作している試験用ベンチを指します。HYDRA-UMC の目標プラットフォームは NVIDIA Jetson Orin NX 16 GB ですが、これは製作も試験もされていない設計です。

## 🏛️ アーキテクチャ

<p align="center">
  <img src="images/architecture.svg" alt="HYDRA-UMC-LOCAL-TECHNICIAN architecture" width="100%">
</p>

### アーキテクチャと設計上の決定

- **AI は応答を生成することによって権限を得ることは決してありません。**
  本リリースのすべての設計上の決定は、この唯一の原則を守るために存在し
  ます - 完全なモデルについては
  [docs/SECURITY_MODEL.md](docs/SECURITY_MODEL.md) を参照してください。
- **ツールは呼び出される前に登録されていなければなりません。**
  `policy/tool_matrix.py` の `TOOL_MATRIX` が完全かつ固定のリストであり、
  `lookup_tool()` が `None` を返すことは無条件の拒否であって、デフォルトの
  リスクレベルを推測するケースでは決してありません。
- **信頼できないコンテンツが命令になることは決してありません。** 防御は
  「指示のような」テキストを認識しようとするフィルタ - 決意した
  プロンプトインジェクションに対して最初から負けている勝負 - ではなく、
  アーキテクチャ上のもの(ツールを生成するメソッドを一切持たない型)です。
  フェーズ0自身の文字通りの終了基準である
  `tests/adversarial/test_injection_defense.py` を参照してください。
- **契約の規範的な情報源はその JSON Schema ファイルです。**
  `contracts.py` のフィールドリストとバリデータは、HYDRA-UMC-SDK 自身の
  `validation.py` と同じ規約に従い、`contracts/*.schema.json` からフィー
  ルド単位でコピーされています - 独立した2つ目の真実の情報源ではありませ
  ん。
- **秘密情報のマスキングは共有コピーです。** `knowledge/redaction.py` は HYDRA-UMC-SDK が管理するマスキング(`tools/canonical/redaction.py`)で、運用エージェントのものと同一であり、同じ共通ケース(`tests/redaction_vectors.json`)で検証されます。
- **すべてのツール要求を監査できます。** `--audit-log パス`(または `HYDRA_UMC_LOCAL_TECHNICIAN_AUDIT_LOG`、設定ファイルの `auditLog`)を指定すると、各要求は実行前に、結果は実行後に、マスキングされた上で追記専用の JSONL ジャーナルへ書かれ、各行は前の行の SHA-256 で連鎖し、サイズでローテーションされます。記録できない要求は実行されません。`audit-verify パス` で連鎖を検査します。既定ではオフです。
- **`PRIVILEGED_CHANGE` と `PHYSICAL_ACTION` は未実装のままです。**
  専用の設計、別個の認可経路、そして物理的行動については実際のインター
  ロックが存在するまでの、意図的かつ恒久的な関門です - 後で完成させる
  見落としではありません。
- **知識の検索は範囲限定・許可リスト化されており、決して盲目的ではあり
  ません。** `knowledge.search` はすでに許可リストに載った1つのルート
  だけをインデックス化し(`orchestrator/allowlist.py` の
  `resolve_knowledge_source()`)、走査自体も実際のファイル数とファイル
  ごとのサイズの上限で範囲限定されています - 「ディスク全体を盲目的に
  学習させることは決してありません」は、運用者がすでに安全と判断した
  ルートであっても成り立ちます。
- **本リリースは宣言・検索・検証のみを行い、まだ行動はしません。** 推論
  エンジン、OBSERVEを超える実際のツール実行、HYDRA-UMC-SERVER との統合
  は、このリポジトリのどこにもまだ存在しません。

## 🖼️ スクリーンショット

テストベンチで架空のサンプルデータを使って撮影したもので、実際の設備は接続されていません。

<p align="center">
  <img src="images/screenshots/tools.png" alt="ツール" width="100%">
</p>

<p align="center"><em>登録されたツールと、それぞれのリスクレベル。</em></p>

<p align="center">
  <img src="images/screenshots/tool-results.png" alt="ツールの結果" width="100%">
</p>

<p align="center"><em>ツールが観測した内容と、各結果の根拠。</em></p>

<p align="center">
  <img src="images/screenshots/proposals.png" alt="保守の提案" width="100%">
</p>

<p align="center"><em>根拠、手順、確認事項、元に戻す方法を含む保守の提案。人が確認します。</em></p>

## 🚀 クイックスタート

Python 3.11 以上が必要です。

```bash
./build.sh  # Linux, macOS (build.bat on Windows)
./run.sh contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
./run.sh --version
```

## 🧪 テスト

`python -m pytest -q tests` で自動テスト 546 件を実行します。 ハードウェアも、このマシンの外にあるものも必要ありません。

CI は `HYDRA_UMC_CI=1 python tools/ci_validate.py` を実行し、マニフェスト、文書、8 つの README、図を検査します。

## 🏗️ ビルドとリリース

```bash
chmod +x build.sh   # 一度だけ
./build.sh          # .venv を作成、pip install -e ".[dev]"、コンパイルチェック + テスト
./run.sh contracts validate tests/fixtures/tool_request.valid.json --contract ToolRequest
./run.sh --version
```

Windows の場合: `build.bat`、続いて `run.bat contracts validate ...` /
`run.bat --version`。`build-test.sh`/`.bat` は本プロジェクト自身のCI
ワークフローが実行するのと同じ非変更の Python 構文コンパイルチェックを
行い、プロジェクトバージョンや CHANGELOG には一切触れません - これは
テストスイート自体を実行**しません**。完全なローカルテストスイートには
`./build.sh`/`build.bat`（または直接 `pytest tests/`）を実行してください。

**トラブルシューティング**

- `contracts validate` が終了コード `1` と `INVALID: ...` で終了する場合:
  メッセージを読んでください - 何かが失敗したことだけでなく、正確な
  フィールドと理由が示されます。5つの契約それぞれの実際の期待される形に
  ついては [docs/CONTRACTS.md](docs/CONTRACTS.md) を確認してください。
- `tests/adversarial/` 内のテストが失敗する場合: これはフェーズ0自身の
  文字通りの終了基準です - そこでの失敗は常にインジェクション防御境界の
  実際の後退として扱ってください。決して緩めるべきテストとして扱っては
  いけません。

## 📂 リポジトリの構成

<p align="center">
  <img src="images/repository-structure.svg" alt="Repository structure of HYDRA-UMC-LOCAL-TECHNICIAN" width="100%">
</p>

<details>
<summary>ツリーのテキスト版</summary>

```text
HYDRA-UMC-LOCAL-TECHNICIAN/
├── src/hydra_umc_local_technician/   ソースコード
│   ├── policy/                       ツールのマトリクス、リスクレベル、実行モード
│   ├── knowledge/                    インデックス、信頼レベル、秘匿
│   ├── orchestrator/                 フェーズ3 + フェーズ1 - 10個すべての実際のOBSERVEツールハンドラー、完了
│   ├── escalation/                   フェーズ4 - 実際の EvidenceBundle 組み立て + MaintenanceProposal 構築、完了
│   ├── contracts.py                  5つの最小契約のための実際の標準ライブラリのみのバリデータ
│   ├── cli.py                        フェーズ5 - contracts validate、tools list/call、escalation evidence/propose、--version, serve
│   ├── assistant.py                  任意のチャットエンドポイントを使う助言のみの任意アシスタント
│   ├── webapi.py                     読み取り専用のローカルAPI：GET のみ、既定はループバック、ループバック以外はトークン必須、マスク済みで上限付き
│   └── webui/                        オフラインで動く単一ページUI：index.html、app.js、app.css、8言語の i18n/
├── contracts/                        5つの契約のための規範的な JSON Schema ファイル（draft 2020-12）
├── tests/                            自動テスト
├── configs/                          設定例とランブック
├── docs/                             プロジェクトの文書
├── tools/                            プロジェクトのツールと CI の検査
├── images/                           README のバナーとスクリーンショット
├── .github/                          CI ワークフローと Issue テンプレート
├── build.sh / build.bat              venv + 編集可能インストール + コンパイルチェック + テスト
├── run.sh / run.bat                  実際のCLIコマンドを転送
├── bump_version.py                   エコシステム全体の「走行距離計」式バージョン増分（pyproject.toml + __init__.py）
├── bump_manifest_version.py          hydra-umc.project.json のバージョンをネイティブのものと同期（--sync）
├── CHANGELOG.md                      各バージョンの変更点
├── build-test.sh                     変更を伴わないビルド確認
├── hydra-umc.project.json            マニフェスト：バージョン、成熟度、ファミリー
├── pyproject.toml                    パッケージのメタデータ
└── test.sh                           テストを実行
```

</details>

## 🗺️ ロードマップと既知の制限

**現時点の既知の制限**

このバージョンはフェーズ0、フェーズ1、フェーズ3、フェーズ4を提供します。残りは、フェーズ順に:

- **フェーズ1 - 検索可能な知識(完了)。** 承認済みのドキュメント、
  マニフェスト、契約、runbook のローカルでバージョン管理されたインデッ
  クス - ディスク全体を盲目的に学習させることは決してありません。
  `knowledge/index.py` は HYDRA-UMC-DOCS-QA 自身のすでにテスト済みの
  TF-IDF検索を変更なしで移植し、Markdown・JSONソース向けの範囲限定・
  許可リスト化された取り込みを追加しており、10番目のOBSERVEレベルツール
  `knowledge.search` として接続されています。
- **フェーズ2 - オープンなアシスタント（開始済み: 接続であり、モデルではない）。** オプションのアシスタント（`assistant.py`、`assistant ask`）は、マスク済みで検証済みの証拠バンドルまたはテキストファイルを、OpenAI 互換の任意のチャットエンドポイントに送り、人のための助言を表示します。コードはモデルを指定も推奨もしません。アドレス、モデル名、キー、上限、システムプロンプトは設定ファイルの設定です。既定では閉じており、持ち主が開けない限りループバックアドレスにしか問い合わせず、リダイレクトには決して従わず、送るものも受け取るものもマスクし、そのテキストが提案・手順・承認になることはありません。Hailo-10H アクセラレータで小型モデルを動かすことは、ハードウェアで実際の互換性が確認されるまで未定です。
- **フェーズ3 - ツール・オーケストレータ（完了: 宣言済み9個中9個）。**
  `TOOL_MATRIX` にすべての実際の `OBSERVE` レベルのツールハンドラを接続する
  決定論的コードで、すべての呼び出しでポリシーが強制されます。
  `service.status`、`storage.usage`、`network.port_status`、
  `network.connectivity`、`system.temperature`、`manifest.read`、`logs.read`、`process.list`、`update.pending` はすでに
  実装済みです(`orchestrator/dispatch.py`)。
- **フェーズ4 - 提案と証拠(完了)。** `MaintenanceProposal` と
  `EvidenceBundle` の実際の構築(`escalation/`)で、HYDRA-UMC-DEV-SERVER
  の将来の Developer Node 役割へとエスカレーションします。
  `evidence.assemble_evidence_bundle()` はすでに観測済みの `ToolResult`
  から実際のパッケージを導出し、`proposal.propose_maintenance()` は
  人間が提供した提案を実際の証拠に基づいて検証・裏付けします - 推論エ
  ンジンがまだ存在しないため、それを生成することは決してありません。
  このコードのどこも `MaintenanceProposal` に対してまだ行動を起こせま
  せん。
- **フェーズ5 - ユーザーインターフェース(開始: CLIスライス)。**
  HYDRA-UMC-SERVER/Studio に統合されたローカルAPI、続いてCLI、その後音声
  - フェーズ0がすでに確立したポリシーと確認の境界を決して迂回しません。
  CLIスライスは今すぐ実際のものです: `tools list`/`tools call` と
  `escalation evidence`/`escalation propose`(`cli.py`)は、上記の各実際
  の要素に、すでにテスト済みでポリシー適用済みの同じコードを通じて到達
  します。意図的にこの1つのリポジトリ内にあるものだけに範囲を限定して
  います。HYDRA-UMC-SERVERと統合されたAPIおよび音声は、将来のリリース
  のための別個の、リポジトリをまたいだ作業のままです。

- **フェーズ5 - 読み取り専用のローカルAPIとWebページ（第2弾）。** `serve`（`webapi.py`、`webui/`）は、技術者がすでに生成したもの（ツール一覧、データディレクトリにある ToolResult・EvidenceBundle・MaintenanceProposal の各ファイル、プロジェクトのマニフェスト、許可された知識ソースのドキュメント索引）を表示します。応答するのは GET のみ（他のメソッドは 405）、指定がなければ `127.0.0.1` で待ち受け、それ以外では 24 文字以上の Bearer トークンを必須とし、リクエストのパスを連結せずフォルダを列挙して項目を見つけ、CLI と同じ方法ですべての応答をマスクし、すべてのサイズに上限を設けます。単一ページはインターネットからの取得を一切必要とせず、英語・スペイン語・ドイツ語・フランス語・イタリア語・日本語・中国語・ポルトガル語（ポルトガル）で利用できます。[docs/WEB_API.md](docs/WEB_API.md) を参照してください。

フェーズ5の残りはこのリポジトリにまだ存在しません - 残る各フェーズが
明示的に含むもの・除外するものについては
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) を、各フェーズが引き続き
尊重しなければならないセキュリティ不変条件については
[docs/SECURITY_MODEL.md](docs/SECURITY_MODEL.md) を参照してください。

## 🌍 言語

この README とリポジトリの文書は、英語・スペイン語・ドイツ語・フランス語・イタリア語・日本語・中国語・ポルトガル語（ポルトガル）の 8 言語で提供されています。8 つのファイルは同時に書かれ、同じ節と同じリンクを持つことを CI が確認します。 このリポジトリには独自の画面もメッセージカタログもないため、翻訳すべきインターフェース文字列はありません。

## 🔗 関連プロジェクト

このプロジェクトは同じ作者（JuanenRac / Electro Hobby 3D）による
HYDRA-UMC ロボティクス・エコシステムの一部です。リクエストが実はこの
リポジトリではなく以下のいずれかに関するものである可能性があるため、
知っておく価値があります。

**直接関連**
- **[HYDRA-UMC-COGNITIVE-NODE](https://github.com/JuanenRac/HYDRA-UMC-COGNITIVE-NODE)** — この技術者の将来の推論エンジンが動作する Hailo-10 認知パイプラインの統合ハブ。
- **[HYDRA-UMC-OPS-AGENT](https://github.com/JuanenRac/HYDRA-UMC-OPS-AGENT)** — 保守インシデントのライフサイクル(証拠、診断、人間が承認した変更、カナリアデプロイ、検証)を所有する; この技術者自身の `knowledge/redaction.py` はそのすでにテスト済みの `log_redaction.py` の直接的な移植であり、将来のフェーズは実際の証拠パッケージをそこへエスカレーションします。その独自の承認フローを迂回することは決してありません。
- **[HYDRA-UMC-DEV-SERVER](https://github.com/JuanenRac/HYDRA-UMC-DEV-SERVER)** — 後のフェーズが調査、テスト、レビュー済みパッチの準備のために実際の `EvidenceBundle` を送信する将来の Developer Node - 直接的で自動的なパッチ適用経路では決してありません。
- **[HYDRA-UMC-SDK](https://github.com/JuanenRac/HYDRA-UMC-SDK)** — 本プロジェクト自身のローカルな `contracts/*.schema.json` が、そこにも存在するようになった時点で整合を取ることを意図している、共有されバージョン管理された契約を定義します。
- **[HYDRA-UMC-SERVER](https://github.com/JuanenRac/HYDRA-UMC-SERVER)** — この技術者自身のエンドポイント、セッション、ロール、監査証跡をホストする将来の認証済みエントリポイント。

**エコシステムのその他の部分**

*コアハードウェアとプラットフォーム*
- **[HYDRA-UMC](https://github.com/JuanenRac/HYDRA-UMC)** — ロボットアームのマザーボードの設計——NVIDIA Jetson Orin NX ホスト + デュアルコア STM32H757(CM5 はパイロット試験台として残る)、CAN-OTA/SPI-OTA 経由で最大 8 本のツールアームを統括することを目指す(ファームウェアは初期段階で、実装済みの基板はまだない)。
- **[HYDRA-UMC-OS](https://github.com/JuanenRac/HYDRA-UMC-OS)** — CM5 向けの再現可能な Raspberry Pi OS プロダクト層: 読み取り専用エージェント、検証済み設定/プロファイル、WiFi ファーストコンタクト・プロビジョニング。

*コアバックエンドとクライアント*
- **[HYDRA-UMC-STUDIO](https://github.com/JuanenRac/HYDRA-UMC-STUDIO)** — リアルタイムのマルチロボット3D可視化を備えたウェブ制御ダッシュボード。
- **[HYDRA-UMC-SUITE](https://github.com/JuanenRac/HYDRA-UMC-SUITE)** — 複数サーバーを同時に扱えるデスクトップ（PySide6）群制御コマンドセンター。
- **[HYDRA-UMC-ANDROID-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-ANDROID-CONTROL)** — 生体認証ログインとペアリングされた Wear OS コンパニオンを備えたネイティブ Android 制御アプリ。
- **[HYDRA-UMC-IOS-CONTROL](https://github.com/JuanenRac/HYDRA-UMC-IOS-CONTROL)** — リアルタイム WebSocket 同期を備えた iOS/iPadOS 制御アプリ（SwiftUI）。
- **[HYDRA-UMC-DSI](https://github.com/JuanenRac/HYDRA-UMC-DSI)** — CM5 自体に組み込まれた、オンボード7インチ DSI タッチスクリーン向けのネイティブタッチUI。
- **[HYDRA-UMC-EDITOR-URDF](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-URDF)** — 完成したモデルを STUDIO 自身のカタログにプッシュするデスクトップ用グラフィカル URDF 作成/編集ツール。
- **[HYDRA-UMC-EDITOR-STL](https://github.com/JuanenRac/HYDRA-UMC-EDITOR-STL)** — HYDRA-UMC-EDITOR-URDF も編集する同じモデルカタログ内で、実在するパーツを変換/置換/削除/追加するデスクトップ STL モデルエディタ。
- **[HYDRA-UMC-BRIDGE-AMR](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-AMR)** — VDA 5050 MQTT パブリッシャーによる AGV/AMR フリートの調整境界(エミュレートしたフリートに対してのみテスト済み)。
- **[HYDRA-UMC-BRIDGE-CNC](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-CNC)** — GRBL ステータス/制御バイトへのアクセスを持つ、CNC セルの高レベルコーディネーター(エミュレーターに対してのみテスト済み)。
- **[HYDRA-UMC-BRIDGE-DROIDS](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-DROIDS)** — Boston Dynamics Spot コマンド送信機能を持つ、脚型/ヒューマノイドドロイドの調整境界(エミュレーターに対してのみテスト済み)。
- **[HYDRA-UMC-BRIDGE-LASER](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-LASER)** — キー/筐体/インターロックの GPIO 信号 3 系統を読み取るレーザーセルのコーディネーター(模擬チップに対してのみテスト済み。レーザーの武装や発射はできない)。
- **[HYDRA-UMC-BRIDGE-OPENPNP](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-OPENPNP)** — OpenPnP ピック&プレース向けの安全な高レベル基板フロー・コーディネータ。
- **[HYDRA-UMC-BRIDGE-PRINTER3D](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-PRINTER3D)** — 実際に制御されたジョブコマンドを備えた、Moonraker/Klipper 3Dプリンタ向けの安全な協調境界。
- **[HYDRA-UMC-BRIDGE-ROS2](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-ROS2)** — 遅延インポートの rclpy ROS 2 トランスポートを持つコーディネーター(ROS 2 環境ではまだ実行していない)。
- **[HYDRA-UMC-BRIDGE-UAV](https://github.com/JuanenRac/HYDRA-UMC-BRIDGE-UAV)** — MAVLink コマンド送信機能を持つ、カメラ搭載 UAV の調整境界(エミュレーターに対してのみテスト済み)。

*URTC ツールプラットフォーム*
- **[URTC](https://github.com/JuanenRac/URTC)** — 物理的な Universal Robot Tool Controller 基板向けファームウェア、CAN バス経由で25種類以上のツールプロファイル。
- **[URTC-FLASHER](https://github.com/JuanenRac/URTC-FLASHER)** — URTC 基板をフラッシュするデスクトップ GUI ツール、CAN-OTA に加えてフルチップ SWD/JTAG。
- **[URTC-TESTER](https://github.com/JuanenRac/URTC-TESTER)** — URTC 基板向けデスクトップ・ライブ CAN バス診断ツール、ツールプロファイルごとに1パネル。
- **[URTC-WEB-STUDIO](https://github.com/JuanenRac/URTC-WEB-STUDIO)** — Web Serial API 経由の、ローカルインストール不要な URTC-TESTER のブラウザ版代替。
- **[URTC-GATEWAY](https://github.com/JuanenRac/URTC-GATEWAY)** — URTC の CAN バスの前に置くゲートウェイ：許可する識別子のリスト、レート制限、セッション鍵。コンピューター上でテスト済みで、実際のバスではまだ試していません。

*視覚AIノード（Hailo-8）*
- **[HYDRA-UMC-VISION-NODE](https://github.com/JuanenRac/HYDRA-UMC-VISION-NODE)** — 実際の段階別ハードウェア準備状況チェックを備えた Hailo-8 視覚パイプラインの統合ハブ。
- **[HYDRA-UMC-DETECTION-HEF](https://github.com/JuanenRac/HYDRA-UMC-DETECTION-HEF)** — Hailo アーキテクチャ/チェックサムによる安全な読み込み検証を備えた、実際のコンパイル済みモデルレジストリ。
- **[HYDRA-UMC-VISION-STREAMER](https://github.com/JuanenRac/HYDRA-UMC-VISION-STREAMER)** — 実際の HailoRT 統合境界を備えた、実際の GStreamer パイプライン + MediaMTX 設定ジェネレータ。
- **[HYDRA-UMC-VISUAL-SERVOING-API](https://github.com/JuanenRac/HYDRA-UMC-VISUAL-SERVOING-API)** — ゾーン状態を条件に承認する Position-Based Visual Servoing 補正則。カメラによる姿勢推定はまだない。
- **[HYDRA-UMC-SAFETY-ZONES](https://github.com/JuanenRac/HYDRA-UMC-SAFETY-ZONES)** — ファイルから物体位置を受け取る、ゾーン侵入・キャリブレーション鮮度・E-STOP 要求の v0 ロジック。検出器は接続されておらず、物理 E-STOP もまだ配線されていない。

*認知AIノード（Hailo-10）*
- **[HYDRA-UMC-VLA-ENGINE](https://github.com/JuanenRac/HYDRA-UMC-VLA-ENGINE)** — Vision-Language-Action モデル向けの、実際のアクショントークンのエンコード/デコードと軌道生成。
- **[HYDRA-UMC-VOICE-UI](https://github.com/JuanenRac/HYDRA-UMC-VOICE-UI)** — 制限され確認を要する Watch リレーを備えた、実際の音声フロントエンド（VAD + 意図パーサー）。
- **[HYDRA-UMC-SEMANTIC-PLANNER](https://github.com/JuanenRac/HYDRA-UMC-SEMANTIC-PLANNER)** — MCU エラーコードに対する、実際のルールベースのタスク分解と意味論的エラー復旧。
- **[HYDRA-UMC-DOCS-QA](https://github.com/JuanenRac/HYDRA-UMC-DOCS-QA)** — このエコシステム自身の Markdown ドキュメントに対する、標準ライブラリのみの実際の TF-IDF 文書検索。

*オーケストレーションとスワーム*
- **[HYDRA-UMC-ORCHESTRATOR](https://github.com/JuanenRac/HYDRA-UMC-ORCHESTRATOR)** — 実際の gRPC/Protobuf ヘルスレポート契約とミッション状態マシンを備えた統合ハブ。
- **[HYDRA-UMC-JOB-DISPATCHER](https://github.com/JuanenRac/HYDRA-UMC-JOB-DISPATCHER)** — 実際の HTTP API 上での、重複排除機能を備えた実際の優先度ベースのジョブキュー。
- **[HYDRA-UMC-NODE-HEALING](https://github.com/JuanenRac/HYDRA-UMC-NODE-HEALING)** — 独自のリトライ/バックオフとアイデンティティ不一致検出を備えた、実際の gRPC ベースのフリート・ヘルス・ウォッチドッグ。
- **[HYDRA-UMC-PATH-PLANNER-3D](https://github.com/JuanenRac/HYDRA-UMC-PATH-PLANNER-3D)** — 実際の障害物/作業空間の衝突検証を備えた、実際の RRT ベースの3D経路プランナー。
- **[HYDRA-UMC-SWARM-SYNC](https://github.com/JuanenRac/HYDRA-UMC-SWARM-SYNC)** — マルチセル収束のためにプロパティテストされた、実際の CRDT LWW-Element-Map 状態同期。

*デジタルツインとシミュレーション*
- **[HYDRA-UMC-TWIN](https://github.com/JuanenRac/HYDRA-UMC-TWIN)** — 実際のバージョン互換性同期契約を備えた、デジタルツインエンジンの統合ハブ。
- **[HYDRA-UMC-HIL-BRIDGE](https://github.com/JuanenRac/HYDRA-UMC-HIL-BRIDGE)** — シミュレーションと実機の間にソフトウェアの衝突インターロックを備えたハードウェア・イン・ザ・ループのルーター(実機なしでテスト済み)。
- **[HYDRA-UMC-PHYSICS-REPLICA](https://github.com/JuanenRac/HYDRA-UMC-PHYSICS-REPLICA)** — 実際の URDF サブセットに対する、実際の順運動学と関節限界検証。
- **[HYDRA-UMC-SYNTHETIC-DATA-GEN](https://github.com/JuanenRac/HYDRA-UMC-SYNTHETIC-DATA-GEN)** — YOLO/COCO アノテーションエクスポートを備えた、実際の手続き型2Dシーンジェネレータ。

*データと分析*
- **[HYDRA-UMC-DATALAKE](https://github.com/JuanenRac/HYDRA-UMC-DATALAKE)** — 実際の取り込み/クエリ HTTP API を備えた、実際の sqlite3 バックの時系列ストア。
- **[HYDRA-UMC-ANOMALY-DETECTOR](https://github.com/JuanenRac/HYDRA-UMC-ANOMALY-DETECTOR)** — ドリフト監視を備えた、実際の FFT + 統計的ベースライン異常検出器。
- **[HYDRA-UMC-PRODUCTION-REPORTS](https://github.com/JuanenRac/HYDRA-UMC-PRODUCTION-REPORTS)** — 再現可能な CSV エクスポートを備えた、DATALAKE の履歴に対する実際の OEE/可用性計算。
- **[HYDRA-UMC-TELEMETRY-COLLECTOR](https://github.com/JuanenRac/HYDRA-UMC-TELEMETRY-COLLECTOR)** — シーケンス重複排除を備えた、DATALAKE への実際の CAN/WebSocket 取り込みパイプライン。

*産業用ゲートウェイ*
- **[HYDRA-UMC-GATEWAY-INDUSTRIAL](https://github.com/JuanenRac/HYDRA-UMC-GATEWAY-INDUSTRIAL)** — 実際のコマンド許可リスト/バックプレッシャー層を備えた、産業プロトコルへ中継する統合ハブ。
- **[HYDRA-UMC-OPCUA-SERVER](https://github.com/JuanenRac/HYDRA-UMC-OPCUA-SERVER)** — 実際のバイナリプロトコル・クライアントセッションで検証された、実際の OPC-UA アドレス空間。
- **[HYDRA-UMC-MQTT-BROKER](https://github.com/JuanenRac/HYDRA-UMC-MQTT-BROKER)** — オプションのクライアント別認証とトピック ACL を備えた、実際の MQTT ブローカー。
- **[HYDRA-UMC-MTCONNECT-ADAPTER](https://github.com/JuanenRac/HYDRA-UMC-MTCONNECT-ADAPTER)** — 劣化モード出力を備えた、実際の MTConnect `/probe` および `/current` XML エンドポイント。

*補完ツール*
- **[HYDRA-UMC-DASHBOARD-AI](https://github.com/JuanenRac/HYDRA-UMC-DASHBOARD-AI)** — 誠実な統計的フォールバックを備えた、DATALAKE/ANOMALY-DETECTOR 上のスマートサマリーと異常ハイライトのパネル。
- **[HYDRA-UMC-TOOL-CLI](https://github.com/JuanenRac/HYDRA-UMC-TOOL-CLI)** — 実際で安定した終了コード契約を備えた、HYDRA-UMC-SERVER 自身の API の実際のライブクライアントであるフリート CLI。
- **[HYDRA-UMC-WATCH](https://github.com/JuanenRac/HYDRA-UMC-WATCH)** — 触覚アラートのパターンとペアリング済みスマートフォンへの音声リレーを備えた WearOS コンパニオンアプリ(物理的なウォッチではまだ実行していない)。
- **[HYDRA-UMC-CONNECTOR-HUB](https://github.com/JuanenRac/HYDRA-UMC-CONNECTOR-HUB)** — 設計上 GET のみの外部アダプタ機能カタログ。
- **[HYDRA-UMC-OS-REBUILDER](https://github.com/JuanenRac/HYDRA-UMC-OS-REBUILDER)** — ソースから新しい CM5 イメージを構築する、"Ecosystem Operations" のもう一つの兄弟プロジェクト。
- **[HYDRA-UMC-UPDATER](https://github.com/JuanenRac/HYDRA-UMC-UPDATER)** — このエコシステム内のすべてのリポジトリを検出・クローン・更新する、管理用デスクトップツール。
- **[URTC-SMART-RACK](https://github.com/JuanenRac/URTC-SMART-RACK)** — 実際のツールID復号と Smart Idle 予熱ロジックを備えた、基板取り付けラック向けファームウェア。
- **[URTC-VISION-TOOL](https://github.com/JuanenRac/URTC-VISION-TOOL)** — サーマル/RGB 検査ツールヘッド向けの実際の Python ビジョンコンパニオンを加えたファームウェア。

## 📚 ドキュメント

さらに読むには：

* **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)** — 目的、5つの目標要素、目標アーキテクチャ、エコシステムとの関係。
* **[docs/CLI_REFERENCE.md](docs/CLI_REFERENCE.md)** — 各サブコマンド、そのフラグ、終了コード契約。
* **[docs/CONTRACTS.md](docs/CONTRACTS.md)** — 5つの契約すべての実際のフィールド単位の形。
* [エコシステムのセキュリティ基準](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/SECURITY_BASELINE.md)
* [エコシステムの脅威モデル](https://github.com/JuanenRac/HYDRA-UMC-DOCS/blob/main/docs/THREAT_MODEL.md)
* [このリポジトリの変更履歴](CHANGELOG.md)
* [このリポジトリのライセンス](LICENSE.md)

## 🤝 コントリビュートとコミュニティ

* プルリクエストの前に `HYDRA_UMC_CI=1 py -3 tools/ci_validate.py`（または `HYDRA_UMC_CI=1 python3 tools/ci_validate.py`）を実行してください。`CI_VALIDATION=PASS` と表示される必要があります。この確認に `build.sh` や `build.bat` は使わないでください。ビルドは検査ではありません。
* 8 つの README は HYDRA-UMC-DOCS の 1 つのソースから書かれます。手で編集しないでください。ソースを変更し、`tools/make_readmes.py` で書き直します。
* 実行していないことを README に書かないでください。事実であれば「シミュレーションのみ」「実機では未確認」と書きます。
* [CONTRIBUTING.md](CONTRIBUTING.md)、[行動規範](CODE_OF_CONDUCT.md)、[SECURITY.md](SECURITY.md)、[SUPPORT.md](SUPPORT.md) を参照してください。

## 👤 作者

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📜 ライセンス

GPL-3.0-or-later - [LICENSE](LICENSE).

# CLAUDE.md（AI_WORKSPACE）

親方針：`/Users/kaminumayuuki/CLAUDE.md` を継承。

## 構成
- `projects/` 案件ごと（KUJIRA / SEKAIHOTEL / NOZAWA / ABCMART / OsakaGAS）
- `templates/` 雛形（`template_index.md` から参照）

## 依頼の出し方
- 対象ファイル or 案件名を明示
- ゴール（誰に・何のため）を1行
- 制約と出力形式を指定

## ルール
- 案件固有の情報はテンプレに混ぜない
- 無難な一般論・テンプレ回答は返さない

## Chatwork 連携
- スクリプト：`scripts/chatwork/`（`rooms.py` / `fetch.py` / `send.py`）
- 案件ごとのルーム対応表：`projects/{案件名}/rooms.md`
- 「クジラのルームの未読を読んで」等の依頼は rooms.md を参照して実行

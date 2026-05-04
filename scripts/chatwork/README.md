# Chatwork 連携スクリプト

Claude Code から Chatwork API を叩くための最小ツール群。依存：Python 3.10+（標準ライブラリのみ）。

## セットアップ
```bash
cd scripts/chatwork
cp .env.example .env
# .env を開き CHATWORK_API_TOKEN= の右辺にトークンを貼る
chmod 600 .env
```

## 使い方

### ルーム一覧
```bash
python rooms.py
python rooms.py --search KUJIRA
```

### メッセージ取得
```bash
python fetch.py --room 123456789          # 未読・新着のみ
python fetch.py --room 123456789 --all    # 最新100件
```

### メッセージ送信
```bash
python send.py --room 123456789 --message "テスト送信"
python send.py --room 123456789 --message "要確認です" --self-unread
```

## Claude への依頼例
- 「KUJIRA のルームの未読を取得して要約して」
  → Claude が `rooms.py --search KUJIRA` → `fetch.py --room N` を順に叩く
- 「このドラフトを ABCMART のルームに送って」
  → Claude が `send.py --room N --message "..."` を実行

## 注意
- `.env` は **絶対にコミット・共有しない**
- トークン漏洩時は Chatwork 管理画面で再発行
- API レート制限：5分あたり100リクエスト

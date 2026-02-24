# rss-podcast-title-list

Podcast の RSS フィード URL を渡すと、エピソードのタイトルと URL の一覧を表示するスクリプトです。

## 使い方

```bash
python3 rss_list.py <RSS_URL>
```

### オプション

| オプション | 説明 | デフォルト |
|---|---|---|
| `url` | Podcast の RSS フィード URL（必須） | - |
| `--user-agent` | リクエスト時の User-Agent 文字列 | `Mozilla/5.0 (compatible; podcast-rss-list/1.0)` |

### 例

```bash
# デフォルトの User-Agent でアクセス
python3 rss_list.py https://example.com/feed.rss

# User-Agent を指定してアクセス
python3 rss_list.py https://example.com/feed.rss --user-agent "my-bot/1.0"
```

### 出力例

```
エピソードタイトル1
https://example.com/episode1.mp3

エピソードタイトル2
https://example.com/episode2.mp3
```

## 要件

- Python 3.9 以上
- 外部ライブラリ不要（標準ライブラリのみ）

## ライセンス

MIT

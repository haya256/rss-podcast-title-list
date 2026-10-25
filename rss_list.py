#!/usr/bin/env python3
import argparse
import urllib.request
import xml.etree.ElementTree as ET


DEFAULT_UA = "Mozilla/5.0 (compatible; podcast-rss-list/1.0)"


def fetch_episodes(url: str, user_agent: str = DEFAULT_UA) -> list[dict]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": user_agent},
    )
    with urllib.request.urlopen(req) as res:
        tree = ET.parse(res)

    root = tree.getroot()
    channel = root.find("channel")

    episodes = []
    for item in channel.findall("item"):
        title_el = item.find("title")
        title = (title_el.text or "").strip() if title_el is not None else ""
        if not title:
            title = "(no title)"

        # エピソードの URL は <enclosure url="..."> または <link> から取得
        enclosure = item.find("enclosure")
        if enclosure is not None:
            ep_url = enclosure.get("url", "")
        else:
            link_el = item.find("link")
            ep_url = (link_el.text or "").strip() if link_el is not None else ""

        episodes.append({"title": title, "url": ep_url})

    return episodes


def main():
    parser = argparse.ArgumentParser(description="Podcast RSS からエピソード一覧を表示する")
    parser.add_argument("url", help="Podcast の RSS フィード URL")
    parser.add_argument("--user-agent", default=DEFAULT_UA, help="User-Agent 文字列（デフォルト: Mozilla互換）")
    args = parser.parse_args()

    episodes = fetch_episodes(args.url, args.user_agent)

    for ep in episodes:
        print(ep["title"])
        print(ep["url"])
        print()


if __name__ == "__main__":
    main()

"""微信视频号 API 示例（WeChat Channels API in Python）。

  python main.py search 咖啡 --out search.csv                                                                                 # 按关键词搜视频 / search videos
  python main.py account v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder               # 账号资料 / account profile
  python main.py posts v2_060000231003b20faec8c7ea8d11c3d4c907e83db0775f87c9449acd6a89298e462485cc23a8@finder --out posts.csv # 账号的视频 / account videos
  python main.py video <视频 ID> --out video.json                                                                             # 视频详情 / video detail
  python main.py comments <视频 ID> --out comments.csv                                                                        # 视频评论 / comments
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜视频 / search videos by keyword")
    s.add_argument("keyword")
    ac = sub.add_parser("account", help="账号资料 / account profile")
    ac.add_argument("username")
    po = sub.add_parser("posts", help="账号的视频列表 / an account's videos")
    po.add_argument("username")
    v = sub.add_parser("video", help="视频详情 / one video")
    v.add_argument("object_id")
    c = sub.add_parser("comments", help="视频评论 / comments on a video")
    c.add_argument("object_id")
    c.add_argument("--pages", type=int, default=1, help="最多翻几页，每页算一次调用 / max pages, one call each")
    for x in (s, ac, po, v, c):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "account":
        rows, charged = fetch("profile", {"username": a.username})
    elif a.cmd == "posts":
        rows, charged = fetch("user_posts", {"username": a.username})
    elif a.cmd == "video":
        rows, charged = fetch("video", {"object_id": a.object_id})
    else:
        rows, charged = fetch("comments", {"object_id": a.object_id}, a.pages)
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()

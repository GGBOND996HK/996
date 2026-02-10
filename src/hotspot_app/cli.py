from __future__ import annotations

import argparse
import json
import os

from .analyzer import build_report
from .xhs_collector import collect_from_local_html, collect_from_urls, load_posts_from_json


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="小红书热点归类工具（MVP）")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", help="输入帖子 JSON 文件")
    source.add_argument("--html", help="本地 HTML 文件或目录")
    source.add_argument("--urls", nargs="+", help="公开 URL 列表")
    parser.add_argument("--output", required=True, help="输出报告 JSON 文件")
    parser.add_argument("--top-n", type=int, default=20, help="输出前 N 条热点")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.input:
        posts = load_posts_from_json(args.input)
    elif args.html:
        posts = collect_from_local_html(args.html)
    else:
        posts = collect_from_urls(args.urls)

    report = build_report(posts, top_n=args.top_n)

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(report.to_dict(), f, ensure_ascii=False, indent=2)

    print(f"分析完成：共 {len(posts)} 条，报告输出到 {args.output}")


if __name__ == "__main__":
    main()

from __future__ import annotations

import json
import pathlib
import re
import uuid
from html import unescape
from typing import Any
from urllib.request import Request, urlopen

from .models import Post


class CollectError(RuntimeError):
    pass


def _strip_html(html: str) -> str:
    text = re.sub(r"<script[\s\S]*?</script>", " ", html, flags=re.IGNORECASE)
    text = re.sub(r"<style[\s\S]*?</style>", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"<[^>]+>", " ", text)
    text = unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def _extract_title(html: str, fallback: str = "") -> str:
    match = re.search(r"<title>(.*?)</title>", html, flags=re.IGNORECASE | re.DOTALL)
    if not match:
        return fallback
    return re.sub(r"\s+", " ", unescape(match.group(1))).strip()


def load_posts_from_json(path: str) -> list[Post]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise CollectError("输入 JSON 必须是数组")

    posts: list[Post] = []
    for item in data:
        posts.append(
            Post(
                id=str(item.get("id") or uuid.uuid4()),
                title=str(item.get("title", "")),
                content=str(item.get("content", "")),
                tags=list(item.get("tags", [])),
                likes=int(item.get("likes", 0)),
                comments=int(item.get("comments", 0)),
                favorites=int(item.get("favorites", 0)),
                shares=int(item.get("shares", 0)),
                publish_time=item.get("publish_time"),
                url=item.get("url"),
            )
        )
    return posts


def collect_from_urls(urls: list[str], timeout: int = 8) -> list[Post]:
    posts: list[Post] = []
    for url in urls:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(req, timeout=timeout) as resp:
            html = resp.read().decode("utf-8", errors="ignore")
        title = _extract_title(html)
        text = _strip_html(html)
        tags = [m[1:] for m in title.split() if m.startswith("#")]
        posts.append(
            Post(
                id=str(uuid.uuid4()),
                title=title[:100],
                content=text[:1500],
                tags=tags,
                url=url,
            )
        )
    return posts


def collect_from_local_html(path: str) -> list[Post]:
    p = pathlib.Path(path)
    html_files = [p] if p.is_file() else list(p.glob("*.html"))
    posts: list[Post] = []
    for file in html_files:
        html = file.read_text(encoding="utf-8")
        title = _extract_title(html, fallback=file.stem)
        content = _strip_html(html)
        posts.append(
            Post(
                id=file.stem,
                title=title,
                content=content[:1500],
                tags=[],
                url=str(file),
            )
        )
    return posts

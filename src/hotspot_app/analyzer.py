from __future__ import annotations

import re
from collections import Counter, defaultdict

from .models import Post, Report

CATEGORY_RULES: dict[str, set[str]] = {
    "美妆护肤": {"护肤", "化妆", "面霜", "防晒", "抗老", "精华"},
    "穿搭时尚": {"穿搭", "时尚", "裙子", "外套", "通勤", "显瘦"},
    "数码科技": {"数码", "手机", "电脑", "耳机", "相机", "平板"},
    "旅游出行": {"旅游", "机票", "酒店", "攻略", "打卡", "徒步"},
    "美食探店": {"美食", "探店", "火锅", "咖啡", "烘焙", "减脂餐"},
    "家居生活": {"家居", "收纳", "装修", "租房", "软装", "清洁"},
    "职场成长": {"职场", "面试", "简历", "晋升", "管理", "汇报"},
    "学习教育": {"学习", "考研", "英语", "自律", "笔记", "课程"},
}

STOPWORDS = {
    "我们", "你们", "这个", "那个", "真的", "就是", "可以", "一下", "今天", "一个",
    "已经", "因为", "然后", "怎么", "自己", "大家", "感觉", "分享", "推荐", "记录",
}


def tokenize(text: str) -> list[str]:
    words = re.findall(r"[\u4e00-\u9fffA-Za-z0-9]{2,}", text)
    return [w for w in words if w not in STOPWORDS]


def detect_category(post: Post) -> str:
    haystack = " ".join([post.title, post.content, *post.tags])
    scores = {cat: 0 for cat in CATEGORY_RULES}
    for cat, keywords in CATEGORY_RULES.items():
        for kw in keywords:
            if kw in haystack:
                scores[cat] += 1
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "其他"


def build_report(posts: list[Post], top_n: int = 20) -> Report:
    sorted_posts = sorted(posts, key=lambda p: p.hotspot_score(), reverse=True)
    top_posts = [p.to_dict() for p in sorted_posts[:top_n]]

    topic_counter: Counter[str] = Counter()
    cat_counter: Counter[str] = Counter()
    topic_to_keywords: defaultdict[str, Counter[str]] = defaultdict(Counter)

    for post in posts:
        category = detect_category(post)
        cat_counter[category] += 1

        words = tokenize(" ".join([post.title, post.content, *post.tags]))
        for w in words:
            topic_counter[w] += 1
            topic_to_keywords[category][w] += 1

    topic_summary = []
    for category, count in cat_counter.most_common():
        kws = [w for w, _ in topic_to_keywords[category].most_common(5)]
        topic_summary.append(
            {
                "topic": category,
                "count": count,
                "keywords": kws,
            }
        )

    return Report.new(
        top_posts=top_posts,
        topic_summary=topic_summary,
        category_distribution=dict(cat_counter),
    )

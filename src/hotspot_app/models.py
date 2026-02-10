from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any


@dataclass
class Post:
    id: str
    title: str
    content: str
    tags: list[str]
    likes: int = 0
    comments: int = 0
    favorites: int = 0
    shares: int = 0
    publish_time: str | None = None
    url: str | None = None

    def hotspot_score(self) -> float:
        return (
            self.likes * 1.0
            + self.comments * 1.8
            + self.favorites * 1.4
            + self.shares * 1.6
        )

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["hotspot_score"] = round(self.hotspot_score(), 2)
        return payload


@dataclass
class Report:
    generated_at: str
    top_posts: list[dict[str, Any]]
    topic_summary: list[dict[str, Any]]
    category_distribution: dict[str, int]

    @classmethod
    def new(
        cls,
        top_posts: list[dict[str, Any]],
        topic_summary: list[dict[str, Any]],
        category_distribution: dict[str, int],
    ) -> "Report":
        return cls(
            generated_at=datetime.utcnow().isoformat(timespec="seconds"),
            top_posts=top_posts,
            topic_summary=topic_summary,
            category_distribution=category_distribution,
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

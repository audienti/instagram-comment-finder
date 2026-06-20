#!/usr/bin/env python3
from __future__ import annotations

from normalize_apify_search_results import normalize


def main() -> None:
    good = {
        "id": "1",
        "url": "https://www.instagram.com/p/good/",
        "inputUrl": "https://www.instagram.com/explore/tags/startupideas",
        "caption": (
            "Three startup ideas founders can validate this month without "
            "building the full product first."
        ),
        "hashtags": ["startupideas", "ai", "business", "a16z"],
        "commentsCount": 4,
        "likesCount": 40,
        "timestamp": "2026-06-20T12:54:01.000Z",
        "ownerUsername": "builder",
        "ownerFullName": "Founder Builder",
    }
    bad = {
        "id": "2",
        "url": "https://www.instagram.com/p/bad/",
        "inputUrl": "https://www.instagram.com/explore/tags/startup",
        "caption": "helicopter engine startup test in the rain",
        "hashtags": ["startup", "aviation"],
        "commentsCount": 50,
        "likesCount": 500,
        "timestamp": "2026-06-20T12:54:01.000Z",
        "ownerUsername": "planes",
        "ownerFullName": "Plane Clips",
    }
    bait = {
        "id": "3",
        "url": "https://www.instagram.com/p/bait/",
        "inputUrl": "https://www.instagram.com/explore/tags/startupideas",
        "caption": "Comment BUILD and I'll send the breakdown. Follow me for more startup ideas.",
        "hashtags": ["startupideas", "ai", "business"],
        "commentsCount": 14,
        "likesCount": 110,
        "timestamp": "2026-06-20T12:54:01.000Z",
        "ownerUsername": "baitbuilder",
        "ownerFullName": "Bait Builder",
    }
    result = normalize([good, bad, bait], sidecar_queries=[])
    posts = {post["id"]: post for post in result["posts"]}
    assert posts["1"]["analysis"]["actionType"] == "engage_now"
    assert posts["2"]["analysis"]["actionType"] == "discard"
    assert posts["3"]["analysis"]["actionType"] == "discard"


if __name__ == "__main__":
    main()

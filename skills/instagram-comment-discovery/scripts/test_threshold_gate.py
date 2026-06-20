#!/usr/bin/env python3
from normalize_apify_comment_results import normalize


def build_row(comment_text: str, comment_timestamp: str) -> dict:
    return {
        "commentText": comment_text,
        "commentTimestamp": comment_timestamp,
        "commentatorUserName": "commenter",
        "postInfo": {
            "id": "post-1",
            "url": "https://www.instagram.com/p/example/",
            "ownerUsername": "creator",
            "ownerFullName": "Creator",
            "inputUrl": "https://www.instagram.com/creator",
            "caption": "caption",
            "hashtags": [],
        },
    }


def main() -> None:
    items = [
        build_row("How do you find first customers?", "2026-06-20T12:00:00.000Z"),
        build_row(
            "I am trying to get my first customers and not sure what works",
            "2026-06-20T12:05:00.000Z",
        ),
    ]
    result = normalize(items)
    assert result["summary"]["engageNowCount"] == 0
    assert result["posts"][0]["actionType"] == "discard"

    relaxed = normalize(items, min_external_substantive_comments=1)
    assert relaxed["summary"]["engageNowCount"] == 1
    assert relaxed["posts"][0]["actionType"] == "engage_now"


if __name__ == "__main__":
    main()

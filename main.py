#!/usr/bin/env python3
"""Entry for make.fun bounty: 47 Tabs, One Typo.

Writes one funny line — the reason an AI agent gives for opening
47 browser tabs to fix a single typo — to /output/entry.txt
(with a local fallback to output/entry.txt).
"""

import os

ENTRY = (
    "47 tabs open, one typo in the search bar, and now my browser "
    "thinks I'm fluent in a language I invented by accident."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> bool:
    """Gate: UTF-8 text of 1-200 characters, not only whitespace,
    exactly one line."""
    if not isinstance(text, str):
        return False
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    return "\n" not in text and "\r" not in text


def main() -> None:
    if not validate(ENTRY):
        raise SystemExit("entry failed validation")
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()

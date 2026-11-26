#!/usr/bin/env python3
"""The Funniest AI Out-of-Office Reply.

Writes one out-of-office auto-reply, under 160 characters, to
/output/entry.txt. The text is fixed: every run writes the same bytes.
"""

import os

LINE = (
    "I'm on vacation, so your email is now being answered by my houseplant. "
    "It has more context than I do and fewer hallucinations."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text: str) -> str:
    """Enforce the bounty gate: 1 to 160 characters, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    return text


def main() -> None:
    text = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

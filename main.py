#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze to /output/entry.txt."""

import os
import unicodedata

ENTRY = (
    "I hit snooze because my dream was mid-sentence, "
    "and I was raised not to interrupt."
)

MAX_CHARS = 120


def validate(text: str) -> str:
    """Return text if it passes the competition gate, else raise ValueError.

    Stricter than the bare gate: no padding, tabs, control/format
    characters (including zero-width joiners), or doubled spaces, so
    the character count a judge sees is the count we validated.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\t" in text or "  " in text:
        raise ValueError("entry must use single spaces only")
    for char in text:
        if unicodedata.category(char) in {"Cc", "Cf"}:
            raise ValueError(f"entry contains a control/format character: {char!r}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    text.encode("utf-8")  # must be encodable as UTF-8
    return text


def main() -> None:
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

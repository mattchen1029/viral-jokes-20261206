#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry.

Writes one original one-line joke to /output/entry.txt.
Gate: UTF-8 text of 1 to 280 characters, a single line, not only whitespace.
"""

import os
import sys

JOKE = "I asked an AI for a one-line joke, and it gave me a 400-word apology for not being able to tell one."


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 280:
        raise ValueError("entry is %d characters, over the 280 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Control characters other than plain spaces have no place in a one-line joke.
    for ch in text:
        if ord(ch) < 0x20 and ch not in (" ",):
            raise ValueError("entry contains a control character U+%04X" % ord(ch))
    return True


def verify_written(path, expected):
    """Read the file back and prove it is byte-for-byte the validated joke."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError("written file differs from the validated joke")
    validate(actual)
    return True


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    validate(JOKE)
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    verify_written(out_path, JOKE)
    print("wrote %d characters to %s" % (len(JOKE), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

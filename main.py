#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes a single one-line excuse, spoken by the alarm clock itself, to
/output/entry.txt. The gate requires 1-100 characters of UTF-8 text,
a single line, and it has to be the excuse itself rather than a
description of one.
"""

import os

LINE = "Sorry, I tried to wake you — but your dreams filed a restraining order against my alarm."

# The grader runs this in a sandbox where /output exists; allow an
# override only so the entry can be tested locally without root.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 100, f"line must be 1-100 characters, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

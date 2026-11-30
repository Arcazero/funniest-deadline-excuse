#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one original line (<=120 chars) to /output/entry.txt.
The line is an original excuse, written for this entry: a parent's
file renamed by a toddler — concrete, human, and spoken aloud.
"""

import os

ENTRY = "I had it finished, but my toddler renamed the file 'poop' and now I can't find it."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one original line (<=120 chars) to /output/entry.txt.
The line is an original excuse, written for this entry: a parent's
file renamed by a toddler — concrete, human, and spoken aloud.

The write is verified at runtime: the file is read back and checked
byte-for-byte against the intended line (plus one trailing newline),
so a drift in content or length fails loudly instead of silently
submitting a wrong or over-long entry.
"""

import os
import sys

ENTRY = "I had it finished, but my toddler renamed the file 'poop' and now I can't find it."

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 120


def fail(message: str) -> "SystemExit":
    return SystemExit(f"entry verification failed: {message}")


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_LENGTH:
        raise fail(f"entry must be 1-{MAX_LENGTH} chars, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise fail("entry must not be only whitespace")
    if "\n" in ENTRY:
        raise fail("entry must be a single line")

    expected = ENTRY + "\n"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(expected)

    # Read back and verify: exact content, exact length, one line only.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != expected:
        raise fail(
            f"written content drifted: expected {expected!r}, got {written!r}"
        )
    line = written.rstrip("\n")
    if len(line) > MAX_LENGTH:
        raise fail(f"written line is {len(line)} chars, over {MAX_LENGTH}")
    if written.count("\n") != 1:
        raise fail(f"expected exactly one trailing newline, got {written.count(chr(10))}")

    print(f"wrote {OUTPUT_PATH} ({len(line)} chars): {line}")


if __name__ == "__main__":
    main()

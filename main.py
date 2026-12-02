#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single one-line excuse for being late to work to
<output dir>/entry.txt. Stdlib only. No network, no randomness,
no external dependencies.

Output directory honours the MAKEFUN_OUTPUT_DIR environment variable
and defaults to /output.
"""

import os
import sys

# The one and only entry line. Hard-coded, single sentence, plain text.
EXCUSE = "Sorry I'm late \u2014 my smart fridge wouldn't unlock the front door until I agreed to buy milk."

MAX_CHARS = 159
MIN_CHARS = 1


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    line = EXCUSE

    if not line or not line.strip():
        fail("excuse is empty")
    if line != line.strip():
        fail("excuse has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        fail("excuse must be a single line")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        fail(f"excuse is {len(line)} characters, outside the {MIN_CHARS}-{MAX_CHARS} range")
    if not line.split():
        fail("excuse contains no words")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"wrote {out_path} ({len(line.split())} words, {len(line)} characters)")


if __name__ == "__main__":
    main()

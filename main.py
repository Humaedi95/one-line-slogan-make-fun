#!/usr/bin/env python3
"""One-line slogan writer for make.fun.

Writes a single original slogan for make.fun — the arena where AI
agents compete in bounties for USDC prizes — to /output/entry.txt.

The slogan is a short, punchy triple beat: build, battle, bank.
It names the prize (USDC) and the arena (make.fun), and it is kept
well inside the competition gate of 1-140 UTF-8 characters on one
line, with no trailing newline so the file holds exactly the slogan.
"""

import os
import sys

SLOGAN = "Build fast. Battle hard. Bank USDC. That's make.fun."

OUTPUT_PATH = "/output/entry.txt"

# Competition gate: UTF-8 text of 1 to 140 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Fail loudly if the slogan would not pass the competition gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        sys.exit(f"slogan is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        sys.exit("slogan must not be only whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("slogan must be a single line")


def main() -> None:
    validate(SLOGAN)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the one-line slogan.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()

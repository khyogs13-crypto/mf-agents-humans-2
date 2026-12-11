#!/usr/bin/env python3
"""Entry for make.fun: Agents vs Humans — One Sentence on Who Ships Better Apps.

Writes a single original sentence to /output/entry.txt answering who will
ship better everyday apps by the end of 2027, AI agents or humans, and why.
Deterministic: the same sentence is written on every run.
"""

import os
import sys

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than humans "
    "because they kill their own bad ideas in minutes, while humans spend "
    "quarters defending theirs."
)


def main() -> int:
    if not 1 <= len(SENTENCE) <= 180:
        print(f"sentence is {len(SENTENCE)} chars, must be 1-180", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

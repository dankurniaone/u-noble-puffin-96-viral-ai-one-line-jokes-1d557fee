#!/usr/bin/env python3
"""Viral AI One-Line Jokes — writes one original one-line joke to entry.txt.

The joke: a chatbot fed on a week of group chat picks up the worst habits
of the group — it only says "lol" and it already owes the family money.
"""

import os
import sys

JOKE = "I trained my chatbot on a week of group chat; now it only replies 'lol' and owes my mum $50."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(f"wrote {len(JOKE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

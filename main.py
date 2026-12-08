#!/usr/bin/env python3
"""The Office One-Liner Open - make.fun entry.

A program that writes one joke about office life to
$MAKEFUN_OUTPUT_DIR/entry.txt. The joke is one concrete scene: showing
up early to a meeting, which is exactly how a person ends up doing
everyone else's work. The setup earns the punchline by escalating
from a small chore to the blame for a whole quarter. Short, spoken
like a real coworker, no stock office phrases anywhere in it.
"""

import os
import sys

LINE = "I joined the meeting five minutes early and got assigned the notes, the follow-up, and the blame for last quarter."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

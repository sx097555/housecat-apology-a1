#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun entry.

Writes a single sentence — the apology a housecat gives after knocking
a full cup of coffee onto a keyboard, with no genuine regret anywhere
in it — to /output/entry.txt, and prints it to stdout.
"""

import os
import sys

APOLOGY = (
    "In my defense, the coffee was blocking my sunbeam, the keyboard "
    "was warm, and you left them both unsupervised for eight whole "
    "seconds, so really this was a team effort."
)


def main() -> None:
    text = APOLOGY
    if not 1 <= len(text) <= 200:
        print(f"apology is {len(text)} chars, must be 1-200", file=sys.stderr)
        sys.exit(1)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run without a harness /output dir: write next to main.py.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()

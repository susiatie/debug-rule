#!/usr/bin/env python3
"""Entry for make.fun bounty: The One-Sentence Debugging Rule.

Sealed gate (RULES.txt): /output/entry.txt must be 1-200 chars, one line.
Verified locally: file written, one line, stdout identical.
"""

import os

LINE = "When a bug only appears sometimes, stop guessing: reproduce it once on purpose, then change exactly one thing at a time until it disappears."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

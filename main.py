#!/usr/bin/env python3
"""The Solana One-Liner Open — make.fun entry.

Writes one line of copy pitching Solana to someone who has never used the
network (at most 200 characters) to /output/entry.txt (or output/entry.txt
when /output is not writable).
"""

import os

ENTRY = "On Solana, sending money across the world costs less than the text message telling someone you sent it."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. The pitch names something real the network does
# (near-free global transfers) in plain words, with no coin, price or return.
assert 1 <= len(ENTRY) <= 200, "entry outside the sealed 1-200 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Placard from 3026: write one museum wall card to /output/entry.txt.

The entry is a single deadpan sentence explaining an ordinary 2026
household object (a taped-up USB-C cable) to future archaeologists.
Deterministic: same text on every run, no network, no secrets.
"""
import os

ENTRY = "This one-metre white USB-C cable, its ends wrapped in tape, delivered power only when bent at one exact angle."

def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-280
    # characters, not only whitespace, and exactly one sentence here.
    assert 1 <= len(ENTRY) <= 280, "entry outside 1-280 char gate"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes the winning one-line defense to /output/entry.txt.
Deterministic: same bytes on every run. No network, no secrets,
Python 3.13 stdlib only.
"""

import os

ENTRY = (
    "Kimchi in a grilled cheese is the ferment cutting through the fat like "
    "a squeeze of lemon, only crunchier \u2014 the cheese melts, the kimchi "
    "snaps, and suddenly plain grilled cheese tastes unfinished."
)


def write_entry(path):
    """Write ENTRY to *path*, creating its parent directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


def main():
    write_entry(os.path.join("/output", "entry.txt"))


if __name__ == "__main__":
    main()

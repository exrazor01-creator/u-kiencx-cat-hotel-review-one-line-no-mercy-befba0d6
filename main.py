#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy - make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest one-line hotel review a cat would leave for its human. Pure standard library,
deterministic: every run writes the exact same 143-character line.
"""
import os

# Judge weighs humour hardest, then freshness: avoid the usual knocked-glass and 3am-feeding jokes.
ENTRY = 'Two stars: the manager slept in my sunbeam, room service served kibble instead of salmon, and checkout meant yelling at a door until it opened.'


def main() -> None:
    # The sealed gate accepts 1-159 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars, must be 1-159"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

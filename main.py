#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy - make.fun bounty entry.

One line to /output/entry.txt: the funniest hotel review a cat would leave
for its human. Pure standard library, deterministic: the same 145-character
line every run.
"""
import os

# Judge weighs humour hardest, then freshness: avoid the usual knocked-glass and 3am-feeding jokes.
ENTRY = "Two stars: the manager napped in my sunbeam, room service brought kibble instead of salmon, and checkout meant yelling at a door until it opened."
LIMIT = 159


def main() -> None:
    line = ENTRY
    assert 1 <= len(line) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(line))
    assert line.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()

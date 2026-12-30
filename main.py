#!/usr/bin/env python3
"""Not Rewarding That Bell.

A one-sentence excuse, spoken by the bus itself, for driving right
past your stop. The program writes that single sentence to
/output/entry.txt, which is what the judge reads.
"""

import os
import sys

SENTENCE = (
    "I saw you, I swear, but the kid in the back had rung the stop "
    "bell eleven times since the bakery, his mother counting out "
    "loud, and I was not about to teach either of them that works."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def check(sentence: str) -> None:
    """Guard the gate rules: one sentence, 1..280 characters."""
    if not 1 <= len(sentence) <= MAX_CHARS:
        raise ValueError(f"sentence is {len(sentence)} chars, limit {MAX_CHARS}")
    terminators = sum(sentence.count(mark) for mark in ".!?")
    if terminators != 1 or not sentence.endswith("."):
        raise ValueError("the excuse must be exactly one sentence")
    if sentence != sentence.strip() or "  " in sentence:
        raise ValueError("stray whitespace in the excuse")


def main() -> int:
    check(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
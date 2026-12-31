#!/usr/bin/env python3
"""One-sentence excuse from the bus that drove past your stop.

The bus speaks for itself: first person, one sentence, and just
enough everyday detail (mirror, cord, timetable, warm engine)
to make the excuse sound almost reasonable.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the bus's single-sentence excuse."""
    clauses = [
        "I did see you waving in my side mirror",
        "but nobody pulled my cord",
        "my timetable was already screaming that I was three minutes late",
        "and frankly my brakes were enjoying the warm engine too much to ruin the moment",
    ]
    return ", ".join(clauses) + "."


def main() -> None:
    entry = build_entry()
    assert 1 <= len(entry) <= 280, f"entry must be 1-280 chars, got {len(entry)}"
    assert entry.count(".") == 1 and entry.endswith("."), "entry must be one sentence"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()

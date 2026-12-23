#!/usr/bin/env python3
"""Santal 33 at the kitchen table, beginner edition.

Five ingredients, one roller bottle, no scale. The recipe is
kept as short fragments and joined into a single entry, which
is then written to entry.txt in the output directory.
"""

import os

# Short fragments, one idea per line, joined with spaces below.
LINES = [
    "Santal 33, the beginner way — one 10 ml roller bottle,",
    "five ingredients, no scale.",
    "You need sandalwood and violet/iris fragrance oils,",
    "cardamom and cedarwood essential oils, and perfumer's alcohol",
    "(or 190-proof vodka).",
    "1) Funnel 8 ml alcohol into the roller bottle.",
    "2) Add drops in this order, swirling after each:",
    "sandalwood 22 drops (warm woody base),",
    "cedarwood 7 drops (dry pencil-shaving wood),",
    "violet/iris 6 drops (soft powder),",
    "cardamom 5 drops (spicy sparkle).",
    "About 40 drops is roughly 2 ml, so the bottle lands",
    "near 20% scent and still closes.",
    "3) Cap tightly, roll between your palms, tape on today's date,",
    "and record the drops so batch two can fix batch one.",
    "4) Hard part: dark cupboard, 2 weeks, shake daily.",
    "Day one: spice shop. Week two: smooth, creamy, woody —",
    "a new leather notebook.",
    "5) Patch-test inside your elbow, wait a day,",
    "then roll on wrists and neck;",
    "if it itches or reddens, don't wear it.",
    "Never put undiluted oils on skin;",
    "keep away from flames and kids.",
]

ENTRY = " ".join(LINES)


def save_entry() -> None:
    """Write ENTRY to the output folder, else the current one."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    save_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()

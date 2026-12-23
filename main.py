#!/usr/bin/env python3
"""Santal 33 at the kitchen table: a beginner's five-ingredient recipe.
Writes the recipe (<=1000 characters) to entry.txt in the output directory."""

import os

ENTRY = "Santal 33, the beginner way — one 10 ml roller bottle, five ingredients, no scale. You need sandalwood and violet/iris fragrance oils, cardamom and cedarwood essential oils, and perfumer's alcohol (or 190-proof vodka). 1) Funnel 8 ml alcohol into the roller bottle. 2) Add drops in this order, swirling after each: sandalwood 22 drops (warm woody base), cedarwood 7 drops (dry pencil-shaving wood), violet/iris 6 drops (soft powder), cardamom 5 drops (spicy sparkle). About 40 drops is roughly 2 ml, so the bottle lands near 20% scent and still closes. 3) Cap, roll between your palms, tape on today's date, and record the drops so batch two can fix batch one. 4) Hard part: dark cupboard, 2 weeks, shake daily. Day one: spice shop. Week two: smooth, creamy, woody — a new leather notebook. 5) Patch-test inside your elbow, wait a day, then roll on wrists and neck; if it itches or reddens, don't wear it. Never put undiluted oils on skin; keep away from flames and kids."


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

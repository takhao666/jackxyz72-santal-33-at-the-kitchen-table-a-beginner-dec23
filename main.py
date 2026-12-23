#!/usr/bin/env python3
"""Santal 33 at the kitchen table: a beginner's five-ingredient recipe.
Writes the recipe (<=1000 characters) to entry.txt in the output directory."""

import os

ENTRY = "Santal 33, the beginner way — one 10 ml roller bottle, five ingredients, no scale. You need sandalwood fragrance oil, cardamom and cedarwood essential oils, a violet/iris fragrance oil, and perfumer's alcohol (or 190-proof vodka). 1) Funnel 8 ml alcohol into the roller bottle. 2) Add drops in this order, swirling after each: sandalwood 40 drops (the warm woody base), cedarwood 12 drops (dry pencil-shaving wood), violet/iris 10 drops (soft powder), cardamom 8 drops (the spicy sparkle on top). About 20% scent: strong but wearable. 3) Cap it, roll it between your palms, and tape today's date on the bottle. 4) The hard part: leave it in a dark cupboard for 2 weeks, shaking it once a day. Day one smells like a spice shop; by week two it is smooth, creamy and woody, like a new leather notebook. 5) Patch-test inside your elbow, wait a day, then roll it on wrists and neck; if it itches or reddens, don't wear it. Never put undiluted oils on skin; keep away from flames and kids."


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

#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes (make.fun program/v1).

Writes the single recipe line to /output/entry.txt. The line is 199
characters, one sentence, and carries the full recipe: flour-to-buttermilk
ratio (2c : 1.5c), leavening (baking powder plus soda against buttermilk
acid), sugar, salt, yolks and brown butter, a lumpy mix, a 10-minute rest,
stiff-whipped whites folded in last (the trick: rest first, fold after, so
the foam survives), a quarter-cup portion, medium heat, the bubble-pop flip
cue, a one-minute second side, and maple to finish. Shorthand t/T/c is
teaspoon/tablespoon/cup, the standard recipe abbreviation that lets every
amount fit the 200-character gate.
"""

import os

LINE = (
    "Whisk 2c flour,2t baking powder,½t soda,2T sugar,½t salt; "
    "add 1½c buttermilk,2 yolks,3T brown butter, stir lumpy, "
    "rest 10 min, fold stiff whites, fry ¼c on medium till bubbles pop, "
    "flip 1 min, maple."
)


def main() -> None:
    # Gate self-check: one line, one sentence, 1-200 characters, no padding.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".") and LINE.count(".") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

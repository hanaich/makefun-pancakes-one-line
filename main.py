#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes (make.fun program/v1).

v2 push, new angle vs the brown-butter incumbent: lemon-ricotta pancakes
cooked low and covered, so trapped steam soufflés them cloud-soft while
the lemon zest keeps them bright. The line is 199 characters, one
sentence, and carries the full recipe: 1.5c flour to 1c buttermilk plus
0.5c ricotta, baking powder, sugar, salt, lemon zest, yolks and melted
butter, a lumpy mix, a 10-minute rest, stiff-whipped whites folded in
last (rest first, fold after, so the foam survives), a quarter-cup
portion, low covered heat for 2 minutes, a one-minute second side, and
maple to finish. Shorthand t/T/c is teaspoon/tablespoon/cup, the
standard recipe abbreviation that lets every amount fit the
200-character gate.
"""

import os

LINE = (
    "Whisk 1½c flour,2t baking powder,2T sugar,½t salt,lemon zest, "
    "add 1c buttermilk,½c ricotta,2 yolks,2T melted butter lumpy, "
    "rest 10 min, fold stiff whites, fry ¼c low covered 2 min, "
    "flip 1 min, maple."
)


def main() -> None:
    # Gate self-check: one line, one sentence, 1-200 characters, no padding.
    # The v2 line is locked at 199 characters, with no semicolon, so it
    # reads as exactly one sentence and cannot drift past the gate.
    assert len(LINE) == 199, len(LINE)
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert not any(mark in LINE for mark in "!?;")
    assert "ricotta" in LINE and "lemon zest" in LINE and "covered" in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(path, "rb") as fh:
        assert fh.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()

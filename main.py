#!/usr/bin/env python3
"""Write the housecat's one-line apology to the output directory."""

import os
import sys

PART_A = (
    "Sorry about the spill \u2014 the mug sat on the warmest corner of "
    "your keyboard for three whole hours, "
)
PART_B = "which in cat law makes it mine to tip."

LINE = PART_A + PART_B

# Gate guard: the sealed scorer only judges UTF-8 text of 1-200 chars
# that is exactly one sentence.
assert 1 <= len(LINE) <= 200
assert LINE.count(".") == 1 and LINE.endswith(".")
assert LINE.strip() == LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

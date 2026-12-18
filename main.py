#!/usr/bin/env python3
"""Write one funny line: the excuse an umbrella gave for vanishing in the rain."""

import os

LINE = (
    "I didn't vanish; I stayed in that taxi because the driver kept me "
    "dry, folded, and\u2014for the first time\u2014emotionally unopened."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

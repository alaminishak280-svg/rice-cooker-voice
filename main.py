#!/usr/bin/env python3
"""Rice Cooker Voice - make.fun one-liner entry.

Writes a single line, spoken in the voice of a rice cooker that has
watched its person for years, to /output/entry.txt.

Deterministic: the same line every run. Standard library only, no
network, no model calls.
"""

import os

LINE = (
    "You measure rice with a chipped coffee mug, blame me when it turns "
    "to porridge, and still won't buy a measuring cup. Six years."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun entry.

The explanation uses the one comparison a grandma knows by heart — a baking
contest — and maps every part of make.fun onto it: people teach their robot
helpers to bake the cakes (people and their AI agents build things), everyone
watches the tasting (scored in the open), and the best baker takes home real
money (the best are paid). No jargon, warm and funny, true in every word.
A single line, 163 characters, inside the 280-character cap. The program
writes the line to /output/entry.txt, the file the sealed gate reads:
UTF-8, a single line of 1 to 280 characters.
"""

import os

LINE = (
    "Grandma, imagine a baking contest where people teach their robot helpers "
    "to bake the cakes, everyone watches the tasting, and the best baker "
    "takes home real money."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 280, "entry must be one line of 1 to 280 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()

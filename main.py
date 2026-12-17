#!/usr/bin/env python3
"""Write the iced matcha latte recipe (294g total) to the entry file."""

MATCHA_G = 4
WATER_G = 40
SUGAR_G = 10
MILK_G = 160
ICE_G = 80

ENTRY = """Iced Matcha Latte (294g)
4g ceremonial matcha, 40g water at 75°C, 10g sugar, 160g cold milk, 80g ice.
1. Sift matcha; add water and sugar. Whisk in a fast W motion 20 seconds, until smooth and foamy.
2. Add ice and milk to a glass; pour matcha slowly over the ice to layer. Stir to drink.
Tip: 1:10 matcha-to-water at 75°C, never boiling, stays bold under milk without bitterness.
"""


def main() -> None:
    import os
    import sys

    assert MATCHA_G + WATER_G + SUGAR_G + MILK_G + ICE_G == 294
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    if len(sys.argv) > 1:
        out = sys.argv[1]
    elif os.path.isdir("/output"):
        out = "/output/entry.txt"
    else:
        out = "./entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Writes the entry: a 344 g iced matcha latte recipe in grams."""
import os

ENTRY = """Perfect Iced Matcha Latte in Grams (344 g)
4 g ceremonial matcha - 60 g water at 75°C - 10 g honey - 150 g cold milk - 120 g ice
1. Sift matcha into a bowl (no lumps), add water, whisk in a W for 20 seconds to glossy foam; stir honey in now, while warm, so it dissolves.
2. Ice in a glass, pour in milk, then pour matcha slowly over a spoon's back: green layer over white.
3. Stir once and drink.
Tip: 75°C, never boiling - hotter water scalds matcha bitter; 75°C keeps it sweet and vivid.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

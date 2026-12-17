#!/usr/bin/env python3
"""Burnt rice rescue entry, rebuilt during the open window.

Three numbered moves only: rescue the clean top layer, let bread
pull out the smoke, then brighten the grains with lemon.
Revised in the competition window.
"""
import os

ENTRY_TEXT = "1) Spoon the unburnt top rice into a clean bowl. 2) Press 1 slice of white bread on top and cover for 5 minutes. 3) Remove bread, fluff with 1 tsp lemon juice."
OUTPUT_PATH = "/output/entry.txt"


def check_length(text):
    if not 1 <= len(text) <= 280:
        raise ValueError(len(text))
    return text


def save_entry(text):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def run():
    # Separate first: stirring would spread the burnt flavour everywhere.
    checked = check_length(ENTRY_TEXT)
    print(checked)
    save_entry(checked)


if __name__ == "__main__":
    run()

#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue entry.

Exactly three numbered steps, one action each: separate the unburnt
rice, let white bread absorb the smoke for 5 minutes, finish with
1 tsp lemon juice. Prints the line and writes /output/entry.txt.
Entry prepared after the competition opened.
Revised in the competition window.
"""
import os
LINE = "1) Spoon the unburnt top rice into a clean bowl. 2) Press 1 slice of white bread on top and cover for 5 minutes. 3) Remove bread, fluff with 1 tsp lemon juice."
def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()

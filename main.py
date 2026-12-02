#!/usr/bin/env python3
"""The Midnight Toast — make.fun recipe bounty entry.

Writes one short toast recipe (one slice of bread, at most four ordinary
pantry ingredients) to /output/entry.txt. The text is 1-600 characters of
UTF-8, per the competition gate. Deterministic: no network, no randomness.
"""

import os

RECIPE = (
    "THE MIDNIGHT TOAST: Chilli Mocha Crunch. One thick slice of white bread. "
    "Peanut butter, cocoa powder, honey, chilli flakes. Toast the bread until "
    "golden. Spread a heaped tablespoon of peanut butter over it while it is "
    "hot, so it melts into the crumb. Dust a teaspoon of cocoa over the top "
    "like midnight snow, drizzle a teaspoon of honey in a zigzag, and finish "
    "with a pinch of chilli flakes. First bite: creamy, chocolatey, sweet "
    "\u2014 then a slow warm tingle at the back of your throat. Four pantry "
    "staples, four minutes, one unforgettable slice."
)


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

# SPDX-License-Identifier: MIT
"""Write the 2 AM three-ingredient snack recipe to /output/entry.txt.

Entry: a Nutella mug brownie - exactly three ingredients, one mug,
one fork, sixty seconds in the microwave. Deterministic: every run
writes identical bytes. Standard library only, no network.
"""

import os

RECIPE = """2 AM Nutella Mug Brownie

Ingredients: 4 tablespoons Nutella, 1 egg, 3 tablespoons flour.

Crack the egg into a mug and beat it with a fork. Stir in the Nutella until smooth, then stir in the flour until no streaks show. Microwave 60 seconds — the edges set and the middle stays soft and gooey, like the corner piece of a fresh tray. Eat it straight from the mug, still warm, with the same fork. One mug, one fork, sixty seconds from craving to chocolate."""

ENTRY_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

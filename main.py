"""Iced matcha latte recipe entry: writes the recipe to /output/entry.txt."""

import os

RECIPE = (
    "Iced Matcha Latte (1 glass)\n"
    "4 g ceremonial matcha, 50 g water at 75°C, 150 g cold milk, "
    "12 g honey, 100 g ice.\n"
    "1. Sift matcha into a bowl. Add 15 g of the water and whisk to a "
    "lump-free paste, then add the rest.\n"
    "2. Whisk in an M motion for 20-30 seconds until foamy.\n"
    "3. Stir honey into milk in a glass, add ice, then pour matcha "
    "slowly over the ice so it layers on top. Stir before drinking.\n"
    "Tip: keep water at 75°C, never boiling — hotter water scorches "
    "matcha and turns it bitter."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()

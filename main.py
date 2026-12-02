#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - make.fun entry.

Writes the recipe to /output/entry.txt.
"""

from pathlib import Path

RECIPE = """One Pound, One Perfect Banana Cake

Sunday, 7:40 a.m. Butter browning; caramel in the air.

Take: 1 lb (454 g) flour; 1 lb (454 g) butter; 1 lb (454 g) sugar; 1 lb (454 g) eggs; 1 lb (454 g) very ripe bananas, skins nearly black.

Brown the butter 4 minutes till it smells of toasted hazelnuts; mash in the bananas till almost smooth. Whisk in the sugar, the eggs one at a time, the flour, 1 tsp baking soda and salt. Butter a 9-inch (23 cm) tin, add the batter, flake salt on top. Bake 55 minutes at 180°C (350°F), till a skewer shows moist crumbs, never wet batter. Cool 10 minutes, slice warm: soft golden crumb, a kitchen smelling of caramel and Sunday.

Variations:
1. Fold in 100 g dark-chocolate chunks and cinnamon.
2. Bake as muffins, 22 minutes, for lunchboxes.

Tips:
1. Black skins only - that is where the flavour lives.
2. Fold the flour gently; stop the moment it vanishes, or the crumb turns tough.
3. Top browning early? Tent with foil - the centre needs its full 55 minutes.
"""

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RECIPE, encoding="utf-8")
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

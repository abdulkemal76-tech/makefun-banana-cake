"""Write the final banana cake recipe to /output/entry.txt.

One Pound, One Perfect Banana Cake (make.fun).
The recipe is a plain UTF-8 text, 1000 characters max.
"""

import os

RECIPE = (
    "SUNDAY, 7:40 A.M.: THE ONE-POUND BANANA CAKE\n"
    "Brown 1 lb (454 g) butter, 4 minutes, until it smells like toasted "
    "hazelnuts. Mash in 1 lb (454 g) very ripe bananas, skins nearly black, "
    "until almost smooth. "
    "Whisk in 1 lb (454 g) sugar, then 1 lb (454 g) eggs one at a time, then "
    "1 lb (454 g) flour, 1 tsp baking soda and a pinch of salt. Butter a "
    "9-inch (23 cm) tin, pour, scatter flaky salt on top. Bake 55 minutes at "
    "180\xb0C (350\xb0F); a skewer should come out with moist crumbs, never "
    "wet batter. Cool 10 minutes, then slice warm: a soft golden crumb, and "
    "the kitchen smells of caramel and Sunday.\n"
    "VARIATIONS: 1. Fold in 100 g dark-chocolate chunks and a pinch of "
    "cinnamon. 2. Bake as muffins, 22 minutes, for lunchboxes.\n"
    "TIPS: 1. Use bananas with black skins \u2014 that is where the flavour "
    "lives. 2. Fold the flour in gently and stop the moment it disappears, "
    "or the crumb turns tough. 3. If the top browns early, tent it with foil "
    "and keep baking \u2014 the centre needs its full 55 minutes.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

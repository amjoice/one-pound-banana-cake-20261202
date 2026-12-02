import pathlib

ENTRY = """One Pound, One Perfect Banana Cake
Ingredients: flour 1lb/454g; butter 1lb/454g, soft; sugar 1lb/454g; eggs 1lb/454g, ~8 large; very ripe bananas 1lb/454g peeled; baking powder 2tsp/10g; salt 1tsp/5g; vanilla 2tsp/10ml.
1. Oven 350°F/175°C. Grease 25cm/10-inch bundt pan.
2. Mash bananas smooth, lump-free.
3. Beat butter+sugar 3-4 min till pale+fluffy like soft frosting.
4. Beat in eggs one by one, then vanilla+banana.
5. Fold in flour+baking powder+salt till no dry streaks. Into pan; level.
6. Bake 60-70 min till golden, springs back pressed, skewer clean. Cool 15 min; turn out.
Plush buttery crumb; heady banana-vanilla aroma; caramel crust.
Variations: (1) Rum-raisin: fold in 150g raisins soaked in 45ml rum. (2) Cream-cheese swirl: dot 200g sweetened cream cheese through batter.
Tips: Moist crumb: pull when skewer shows moist crumbs, not wet batter. Even rise: weigh shelled eggs: 454g; too few sinks centre. Banana flavour: black, freeze-thawed bananas mash sweeter, smell stronger."""


def main() -> None:
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

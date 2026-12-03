"""One Pound, One Perfect Banana Cake — make.fun entry.

The whole work is one complete classic banana cake recipe built on one
pound each of flour, butter, sugar, eggs and very ripe bananas, with every
amount repeated in grams, mixing and baking steps with times and
temperatures, two variation ideas and three fail-proof tips. The program
writes that recipe, and nothing else, to /output/entry.txt so the house
judge can read it. The text is deterministic: every run writes the exact
same bytes, so the two grading runs agree. It must fit the gate: 1 to
1000 UTF-8 characters, not only white space.
"""

import os

# A complete five-pound banana cake: one pound (454 g) of each of the five
# ingredients, a 23 cm tin, 180 C, 55-60 minutes, doneness you can test
# with a skewer. The variations stay on the same cake but go genuinely
# different directions (chocolate chips vs. muffins with crumble), and the
# three tips each guard one thing a beginner gets wrong: underripe fruit,
# overmixing, and a browned top over a raw middle.
RECIPE = (
    "ONE-POUND BANANA CAKE - moist crumb, caramelised banana aroma.\n"
    "1 lb (454 g) plain flour - 1 lb (454 g) butter, softened - "
    "1 lb (454 g) caster sugar - 1 lb (454 g) eggs, about 8, beaten - "
    "1 lb (454 g) very ripe bananas, about 4, black-spotted, mashed.\n"
    "Heat oven to 180 C (350 F). Grease and line a 23 cm round tin.\n"
    "1. Beat butter and sugar 4-5 min until pale and fluffy.\n"
    "2. Add eggs a little at a time, then stir in the banana.\n"
    "3. Sift in flour in two batches; fold gently until just combined.\n"
    "4. Bake 55-60 min, until golden and springy, and a skewer "
    "comes out clean.\n"
    "5. Cool 10 min in the tin, then turn out onto a rack.\n"
    "VARIATIONS: Fold in 100 g dark chocolate chips for a fudge-streaked "
    "slice; or bake as muffins, 20-22 min, with a brown-sugar oat "
    "crumble on top.\n"
    "TIPS: Only black-spotted bananas - pale ones give a bland cake. "
    "Stop folding once the flour disappears, or the crumb turns "
    "tough. If the top browns early, tent it with foil and keep baking; "
    "a pale, wobbly middle is underbaked."
)


def main() -> None:
    """Write the banana cake recipe to /output/entry.txt (no trailing newline)."""
    # The gate only accepts 1 to 1000 characters: fail loudly here rather
    # than shipping an entry the judge never sees.
    assert 1 <= len(RECIPE) <= 1000, (
        f"recipe is {len(RECIPE)} chars, gate needs 1-1000"
    )
    assert RECIPE.strip(), "recipe must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod("/output/entry.txt", 0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()

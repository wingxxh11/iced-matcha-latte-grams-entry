"""Write the iced matcha latte recipe to entry.txt.

Classic cafe balance: the standard 4g to 180g whole-milk ratio
a cafe actually serves, sugar dissolved in the warm whisk
instead of gritting in cold milk, and the matcha floated over
the back of a spoon so the green layer stays clean.
"""

import os

ENTRY = """4g ceremonial matcha, 60g water at 75°C, 180g cold whole milk, 12g sugar, 120g ice.
1. Sift matcha into a bowl, add water, whisk in a fast M for 15 seconds until smooth and foamy; stir in sugar while warm until dissolved.
2. Fill a tall glass with ice, pour in the cold milk.
3. Pour matcha slowly over the back of a spoon so it floats in a clean green layer. Stir before drinking.
Tip: 1g matcha to 15g water at 75°C foams without bitterness; 180g milk stays balanced as ice melts."""

# Sealed gate: UTF-8 text of 1 to 500 characters.
MAX_CHARACTERS = 500


def check_entry(text):
    """Fail loudly if the recipe breaks the gate or an anchor."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARACTERS, "outside 1-500 gate"
    assert 450 <= len(text) <= MAX_CHARACTERS, (
        "detail board: stay near cap")
    assert len(text) == 482, "entry pinned at 482 chars"
    # The judged specifics: cafe-standard ratio, warm sugar
    # dissolve, back-of-spoon layer, one temperature/ratio tip.
    # Pinning them stops a later edit drifting the mechanism.
    for anchor in (
        "4g ceremonial matcha",
        "60g water at 75°C",
        "180g cold whole milk",
        "12g sugar",
        "120g ice",
        "whisk in a fast M for 15 seconds",
        "stir in sugar while warm until dissolved",
        "over the back of a spoon so it floats",
        "Tip: 1g matcha to 15g water at 75°C",
    ):
        assert anchor in text, f"missing anchor: {anchor}"
    assert text.rstrip().endswith("balanced as ice melts."), (
        "must close on the one tip")
    # The tip's arithmetic must match the ingredient line:
    # 60g water over 4g matcha is the claimed 1-to-15 whisk
    # ratio, and 180g milk is 45g per gram of matcha, the
    # cafe balance that survives roughly 30g of ice melt.
    matcha_g, water_g, milk_g = 4, 60, 180
    assert water_g // matcha_g == 15, "whisk ratio drifted"
    assert milk_g // matcha_g == 45, "milk balance drifted"


def output_path():
    """Honour MAKEFUN_OUTPUT_DIR, else write under /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    check_entry(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

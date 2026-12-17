"""Write the iced matcha latte recipe to entry.txt.

The recipe is paste-first and melt-compensated: the matcha is
sifted and pasted with a little of the water before the rest
goes in, so no dry clumps survive the whisk, and the honey
dissolves in the warm whisk instead of gritting in cold milk.
"""

import os

ENTRY = """4.5g ceremonial matcha, 60g water at 75°C, 170g cold milk, 10g honey, 130g ice.
1. Sift matcha into a bowl. Whisk with 20g of the water to a smooth paste, add the rest, then whisk in a fast W for 20 seconds until lightly foamy; stir in honey while warm so it dissolves, not grits.
2. Put ice in a tall glass, pour in the milk.
3. Pour matcha slowly over the top ice cube so it layers green over white. Stir once before drinking.
Tip: 75°C, about 1g matcha to 13g water, foams without turning bitter."""

# Sealed gate: UTF-8 text of 1 to 500 characters.
MAX_CHARACTERS = 500


def check_entry(text):
    """Fail loudly if the recipe breaks the gate or an anchor."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARACTERS, "outside 1-500 gate"
    assert 450 <= len(text) <= MAX_CHARACTERS, (
        "detail board: stay near cap")
    assert len(text) == 499, "entry pinned at 499 chars"
    # The judged specifics: paste-first whisk, warm-honey
    # dissolve, top-cube layer, one temperature/ratio tip.
    # Pinning them stops a later edit drifting the mechanism.
    for anchor in (
        "4.5g ceremonial matcha",
        "60g water at 75°C",
        "170g cold milk",
        "10g honey",
        "130g ice",
        "Whisk with 20g of the water to a smooth paste",
        "fast W for 20 seconds",
        "honey while warm so it dissolves, not grits",
        "over the top ice cube so it layers green over white",
        "Tip: 75°C, about 1g matcha to 13g water",
    ):
        assert anchor in text, f"missing anchor: {anchor}"
    assert text.rstrip().endswith("without turning bitter."), (
        "must close on the one tip")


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

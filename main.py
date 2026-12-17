"""Cold brew concentrate formula.

Writes one short cold brew concentrate recipe (175 characters) to
/output/entry.txt: exact grams of coffee and water, a grind cue, a steep
time, a dilution ratio, and one pro secret against bitterness.
"""

import os

RECIPE = (
    "Grind 100g coffee coarse, like raw sugar. "
    "Stir into 500g cold water. "
    "Steep 14 hours at room temp. "
    "Strain twice, never squeezing - it frees bitter fines. "
    "Dilute 1:1 with water."
)

# The gate the bounty enforces: 1-180 characters, not whitespace-only.
assert 1 <= len(RECIPE) <= 180 and RECIPE.strip(), "recipe outside the 1-180 char gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

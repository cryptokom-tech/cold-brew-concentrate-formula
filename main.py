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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()

"""Print a one-line recipe for the perfect pancakes."""

import os

ENTRY = "Whisk 2c flour, 1Tbsp baking powder, 1tsp salt, 2Tbsp sugar into 1.5c buttermilk, 2 eggs, 3Tbsp butter, just lumpy; rest 10min, fry buttered, medium-low, till bubbles pop, flip once, never press."


def main() -> None:
    # Entry is 195 characters, within the 200-character limit.
    assert 1 <= len(ENTRY) <= 200
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()

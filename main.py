"""Pancake batter notes, ready to fry."""

import os

LINE = "Whisk 1 cup flour, 1 tbsp sugar, 2 tsp baking powder and salt with 3/4 cup milk, 1 egg and melted butter; rest 5 minutes, fry until bubbles pop, flip once, serve immediately."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

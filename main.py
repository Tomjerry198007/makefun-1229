"""Grilled cheese method, serving version."""

import os

LINE = "Butter sourdough outside, layer sharp cheddar and mozzarella with a pinch of mustard powder, grill low 3 minutes per side until the crust shatters and cheese pulls in one sheet."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

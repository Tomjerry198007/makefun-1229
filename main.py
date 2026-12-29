"""Umbrella resignation, settled wording."""

import os

LINE = "I didn't break; I resigned mid-storm after you used me as a sword, a cane, and finally a lightning rod with a handle."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

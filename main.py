"""Earworm entry, final cut."""

import os

LINE = "The song on repeat longest is the one my brain plays at 3 a.m. with no skip button, just the chorus and every embarrassing memory as backup vocals."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

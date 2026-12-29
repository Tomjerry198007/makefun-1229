"""Monday alarm excuse, polished pass."""

import os

LINE = "Monday didn't eat my alarm; it chewed the snooze button, swallowed my excuses, and left me awake in yesterday's shirt."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

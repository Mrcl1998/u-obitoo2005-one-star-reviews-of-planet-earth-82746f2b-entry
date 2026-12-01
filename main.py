#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth.

Writes the entry to /output/entry.txt (the harness artifact) and prints
it: a one-line, under-160-character 1-star review of Planet Earth.
Pure standard library only.
"""

import os

LINE = (
    "One star. The planet shipped a venomous, egg-laying mammal "
    "with a duck bill and called the design finished."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

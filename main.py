"""Describe Your Cat in One Line — entry program.

Writes a single line (max 200 characters) describing the cat to
/output/entry.txt. Stdlib only, no network, no randomness.
"""

import os

LINE = (
    "You kept your fern alive for six months and your cat ate it in an "
    "afternoon, then slept in the empty pot like it was a trophy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

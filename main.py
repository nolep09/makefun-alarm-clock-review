"""One-line alarm clock review entry.

Writes a single specific, funny review line to /output/entry.txt.
The joke is built from concrete details: the 6:30 shriek, the
snooze button, and the clock's pitiless red glow.
"""

import os

LINE = (
    "Five stars: its 6:30 shriek assassinates every dream I own, and "
    "the snooze button is a tiny glowing lie I press twice, daily."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

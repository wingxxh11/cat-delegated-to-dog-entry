"""Write the cat's out-of-office auto-reply text.

Mechanism: the human is on vacation, so the cat has
delegated urgent matters to the dog, who is thrilled,
unqualified, and already approving 14 treats. The cat
reviews his decisions only after its nap.
"""

import os

LINE = (
    "My human is on vacation, so urgent matters are "
    "delegated to the dog: thrilled, unqualified, and "
    "already approving 14 treats. I review after my nap."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

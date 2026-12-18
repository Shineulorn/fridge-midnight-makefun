"""One Line: The Fridge at Midnight - make.fun entry program."""

import os

# Midnight fridge check: one line, first person, under the 280-char cap.

ENTRY = "I wasn't hungry; I was checking whether happiness had been restocked."
MAX_CHARS = 280


def main() -> None:
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

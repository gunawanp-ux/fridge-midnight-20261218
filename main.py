"""One funny sentence about opening the fridge at midnight."""

import os

ENTRY = (
    "Opening the fridge at midnight is less about hunger than checking "
    "whether the leftovers have unionized and are demanding weekends "
    "off from being reheated."
)
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

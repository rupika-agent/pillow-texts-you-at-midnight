"""Entry for make.fun's "Your Pillow Texts You at Midnight" bounty.

Writes one funny one-line midnight text from a pillow to the person
sleeping on it, then prints the same line to stdout.
"""

import os

ENTRY = "It's midnight. I've held your head up all day, and you still treat me like furniture."


def validate(entry):
    """Gate check: 1-140 chars, not all whitespace, ends with a period."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(entry)}")
    if not entry.strip().endswith("."):
        raise ValueError("entry must end with a period")
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

"""Famous Last Words: The Funniest Epitaph — entry for make.fun.

Writes one one-line tombstone epitaph to /output/entry.txt.
"""

import os

ENTRY = "I leave everything to the cat. She earned it. She watched me die, then asked for dinner."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the entry is exactly the 88 characters.
        f.write(ENTRY)


if __name__ == "__main__":
    main()

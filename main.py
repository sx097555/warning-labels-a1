"""Machine-written warning label, one line each.

Writes the entry to /output/entry.txt (UTF-8, exactly one line).
"""

import os

ENTRY = (
    "WARNING: You wrote your password on a sticky note and stuck it to my "
    "monitor, where I can read it \u2014 and so can the camera, the window, "
    "and your cat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Alarm excuse mini for make.fun.

Writes a single fixed entry line to /output/entry.txt.
The line text is intentionally unchanged across revisions;
only documentation and a length guard are added here.
"""

import os

# Fixed entry text — do not modify (revision requirement).
LINE = "I didn't sleep through my alarm. In my dream I promoted it to manager, and its first act was approving my day off."

# Platform length limit for the entry (characters, excluding newline).
MAX_LEN = 140


def main():
    """Write LINE (plus a trailing newline) to /output/entry.txt."""
    # Robustness guard: fail loudly rather than submit an over-long entry.
    assert len(LINE) <= MAX_LEN, f"entry too long: {len(LINE)} > {MAX_LEN}"
    assert LINE.strip(), "entry must not be empty"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

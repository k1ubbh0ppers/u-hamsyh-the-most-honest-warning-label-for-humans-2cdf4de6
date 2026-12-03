"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to /output/entry.txt.
Gate: single line of plain text, at most 25 words, 1-180 characters.
"""

import os

ENTRY = "WARNING: Runs on coffee, complains constantly, and will ignore this label entirely."

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert len(words) <= 25, "entry must be at most 25 words"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Echo the entry so the run log shows exactly what was judged.
    print(ENTRY)
    print(f"Wrote {len(ENTRY)} characters ({len(words)} words) to entry.txt")


if __name__ == "__main__":
    main()

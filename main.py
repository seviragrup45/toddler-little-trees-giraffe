"""Little Trees for a Giraffe.

A toddler's vegetable negotiation in one line: broccoli is little
trees, trees belong to giraffes, so the trade is pasta.
"""

import os

ENTRY = (
    "Broccoli is little trees, Mama. I'm not a giraffe. "
    "Give mine to a giraffe and I get pasta."
)


def main():
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

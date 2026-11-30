#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — variant B (texture contrast).

Writes the final line to /output/entry.txt first, then tries (guarded) to
copy it to the repo root so a read-only grader sandbox never crashes.
"""

import os
import shutil

ENTRY = (
    "At midnight I fold salt-and-vinegar crisps into vanilla ice cream "
    "because the crunch holds against the melt, the vinegar slices the "
    "sweet, and the bowl I hid from guests is the one I scrape clean."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    try:
        shutil.copy("/output/entry.txt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()

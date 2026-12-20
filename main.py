"""Write "Also, Soup", a one-line text from a mom who just learned to text.

Standard library only, no network. The entry is a single line of at most
120 characters, as the competition gate requires, and is written to
/output/entry.txt.
"""

import os

TITLE = "Also, Soup"

ENTRY = (
    "Hi honey it's Mom, I learned texting!! The letters are tiny, "
    "this took 20 minutes, call me to confirm. Also, soup. -Mom"
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

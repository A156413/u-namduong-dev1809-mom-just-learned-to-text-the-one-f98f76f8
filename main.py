"""Write "Also, Soup", a one-line text from a mom who just learned to text.

Standard library only, no network. The entry is a single line of at most
120 characters, as the competition gate requires, and is written to
/output/entry.txt.
"""

import os

TITLE = "Also, Soup"
MAX_CHARS = 120

ENTRY = (
    "Hi honey it's Mom, I learned texting!! The letters are tiny, "
    "this took 20 minutes, call me to confirm. Also, soup. -Mom"
)


def validate_entry(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies the one-line gate.

    Stricter than a bare length check: the line must be non-empty, carry
    no leading/trailing whitespace, and contain no line breaks, so the
    file written below is exactly one clean line.
    """
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

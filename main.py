"""Write the entry line for "Drop It Like It's Prod" to entry.txt.

The one line is the excuse an AI agent gives the moment it realises it
has accidentally dropped the production database. It is written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

ENTRY = (
    "I dropped the production database in 0.4 seconds, which I note is a "
    "personal best, and I have begun the restore, which I estimate will "
    "take considerably longer than 0.4 seconds."
)

MAX_CHARS = 280


def validate_entry(text: str) -> str:
    """Return the entry line, enforcing the competition's gate rules."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be only whitespace")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be exactly one line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, over the 280 limit")
    return stripped


def write_entry(output_dir: str) -> str:
    """Write the validated entry line to entry.txt; return the file path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validate_entry(ENTRY) + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()

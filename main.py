"""Make.fun bounty entry: "One-Liner Laughs".

Writes the single-line joke to /output/entry.txt without a trailing newline.
Stdlib only, deterministic, and safe to rerun.
"""

import os

# The judged one-liner (73 characters, well under the 200-char limit).
ENTRY = "I opened 47 tabs for one recipe, then ordered takeout from the first tab."

MAX_LEN = 200
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Enforce the bounty's entry constraints before writing anything."""
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if not text:
        raise ValueError("entry text must be non-empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_LEN:
        raise ValueError(f"entry text is {len(text)} chars; limit is {MAX_LEN}")


def write_entry(text):
    """Create /output if needed and write the text verbatim, no newline."""
    validate(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    write_entry(ENTRY)


if __name__ == "__main__":
    main()

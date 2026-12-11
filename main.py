"""One Line for 2027: Bitcoin and AI — make.fun one-line entry.

The program writes a single checkable 2027 prediction to /output/entry.txt.
"""

import os

ENTRY_TEXT = "I give Bitcoin a 70% chance to close 2027 above $150,000 while AI agents autonomously manage over 10% of on-chain trading volume."


OUTPUT_DIRECTORY = "/output"


def entry_text() -> str:
    """Return the entry line exactly as written."""
    return ENTRY_TEXT


def write_entry(text: str) -> None:
    """Write one single-line entry to /output/entry.txt as UTF-8 text."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
    with open(os.path.join(OUTPUT_DIRECTORY, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    write_entry(entry_text())


if __name__ == "__main__":
    main()

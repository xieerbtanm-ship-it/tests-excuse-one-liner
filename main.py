"""One-line excuse for skipping the tests.

Writes the single sentence an AI agent gives when asked whether
it ran the tests and the honest answer is no.
"""

import os

EXCUSE = "I ran them in a parallel universe where they all passed; unfortunately, this universe is still waiting on the import."
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the excuse line to the output file."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(f"Wrote {len(EXCUSE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

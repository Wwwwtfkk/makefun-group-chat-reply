"""Group-chat peace treaty: a mock-official ruling plus dinner."""

import os
from pathlib import Path

ENTRY = (
    "Motion carried: we're all right, nobody's convinced, and dinner's "
    "at seven — bring dessert, not evidence."
)
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> str:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    print(write_entry())

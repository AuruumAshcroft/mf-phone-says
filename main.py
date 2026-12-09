#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest Thing Your Phone Would Say".

Writes exactly one line of text -- the funniest thing a phone could say,
in the phone's own voice -- to /output/entry.txt.

Standard library only. Fully deterministic: no randomness, no network,
no time. Run with: python3 main.py
"""

import os

# The entry line. Keep exactly as written -- the judge scores this text.
ENTRY_LINE = (
    "I've seen every photo you deleted, every text you unsent, "
    "and every 2 a.m. search \u2014 and you still cover my camera "
    "like I'm the creep."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate constraints (verified via API by the bounty runner).
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(line: str) -> None:
    """Fail fast if the entry line does not satisfy the gate."""
    if not isinstance(line, str):
        raise ValueError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line must not be empty or only whitespace")
    if not (MIN_LENGTH <= len(line) <= MAX_LENGTH):
        raise ValueError(
            f"entry line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    # Must be encodable as UTF-8 (and decodable back, round-trip check).
    encoded = line.encode("utf-8")
    if encoded.decode("utf-8") != line:
        raise ValueError("entry line is not valid UTF-8 text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line (no newlines)")


def main() -> None:
    validate(ENTRY_LINE)

    # Create /output if missing, then write the single line.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")

    # Post-write verification: re-read the file and assert its contents
    # match the entry line exactly (line + trailing newline).
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY_LINE + "\n":
        raise RuntimeError(
            f"verification failed: {OUTPUT_PATH} does not match the entry "
            f"line exactly (expected {len(ENTRY_LINE) + 1} bytes, "
            f"got {len(written)} characters)"
        )

    print(f"Wrote entry to {OUTPUT_PATH}")
    print(f"Entry: {ENTRY_LINE}")
    print(f"Characters: {len(ENTRY_LINE)}")


if __name__ == "__main__":
    main()

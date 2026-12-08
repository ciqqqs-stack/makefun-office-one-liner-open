#!/usr/bin/env python3
"""Write one short office joke to /output/entry.txt."""

import os

JOKE = (
    "HR sent an anonymous survey asking how we feel about work. "
    "I answered honestly. Now there's a meeting about my attitude, "
    "and HR insists the survey was anonymous."
)

OUT_PATH = "/output/entry.txt"


def main() -> None:
    # Enforce the competition gate before writing: 1-280 characters,
    # UTF-8 text, and not only whitespace.
    assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars, gate is 1-280"
    assert JOKE.strip(), "joke must not be only whitespace"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, "rb") as f:
        written = f.read()
    assert written == JOKE.encode("utf-8"), "entry.txt does not match the joke"
    print(f"wrote {len(JOKE)} characters to {OUT_PATH}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line, One Chill — deterministic entry writer.

Competition: u-azazex-one-line-one-chill-6d4d5488
Task: write a single sentence of horror, under 200 characters,
to /output/entry.txt. The program is fully deterministic: it always
writes the same fixed entry.
"""

import os

ENTRY = "Every night the baby monitor whispers my name in my dead mother's voice, and tonight it added, 'Don't come upstairs \u2014 I'm already holding him.'"

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) < MAX_CHARS, "entry must be 1-199 characters"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: the written file must be byte-for-byte the entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "self-check failed: output differs from entry"
    assert 1 <= len(written) < MAX_CHARS, "self-check failed: length out of range"


if __name__ == "__main__":
    main()

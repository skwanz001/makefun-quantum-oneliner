"""Quantum One-Liner Sprint — entrypoint.

Writes exactly one line (<= 280 chars) to /output/entry.txt:
something a quantum computer would say.

The joke: a quantum computer that can factor an RSA key in seconds
still cannot decide what to have for lunch. Godlike power, mundane
indecision — the turn of wit is the contrast, not a pun bolted onto
jargon, and the voice is the machine itself, curious about its own
strangeness rather than lecturing about physics.

Stdlib only: the grading sandbox installs nothing. The output is a
fixed constant, so both grading runs produce byte-identical text.
"""

import os

LINE = (
    "I can factor your RSA key before your coffee cools, "
    "but ask me what I want for lunch and I'll be in "
    "superposition until dinner."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

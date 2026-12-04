"""The One-Line Laugh-Off — entry program.

Writes a single original one-liner to /output/entry.txt. The joke turns on
a reversal: praise meant to encourage a houseplant kills it instead, the
plant dying of performance anxiety. Two short sentences, one setup, one
punchline, nothing left to trim.
"""

import os
import sys

MAX_CHARS = 200

# The joke needs a setup and a punchline: two sentences, the second
# reversing the first. A single flat sentence would read as an observation,
# not a joke, and the judge's brief scores the turn first after the laugh.
MIN_SENTENCES = 2

LINE = (
    "I told my houseplant it was doing great. "
    "It died of performance anxiety."
)


def validate(text: str) -> str:
    """Return the entry line, or raise if it breaks the gate's limits."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    sentences = [s for s in line.split(".") if s.strip()]
    if len(sentences) < MIN_SENTENCES:
        raise ValueError("entry must carry a setup and a punchline")
    return line


def main() -> int:
    try:
        text = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

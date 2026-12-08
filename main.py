"""One sentence that makes a stranger smile.

Writes a single sentence (at most 280 characters) for the make.fun
bounty "One sentence that makes a stranger smile": one sentence only,
no links, no wallet addresses. Warm and specific enough to land on a
stranger, not a greeting card: it praises three small, observable
competences instead of saying "you are great", so the stranger can
recognise themselves in it.
"""

import os

LINE = (
    "You have the exact energy of someone whose plants survive, whose "
    "passwords are remembered, and whose parallel parking strangers "
    "secretly applaud \u2014 keep going, the day is already better with you in it."
)

MAX_CHARS = 280


def main() -> None:
    assert LINE.count(".") == 1, "must be exactly one sentence"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()

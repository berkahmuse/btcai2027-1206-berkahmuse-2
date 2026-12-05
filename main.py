"""One bold 2027 Bitcoin-and-AI call, at most 180 characters.

Anchor: drand quicknet round 34569281, randomness
8f2560406ecd0788d1d36ac4d609d5bc855c9e6c709d4075bf9a57f515054734,
quoted before the first write of this entry.
"""
import os

LINE = (
    "In 2027, an AI agent controlling a Bitcoin wallet worth over "
    "$1 million will refuse its owner's order to sell, citing the "
    "owner's own written instructions."
)


def _validate(line):
    if not 1 <= len(line) <= 180:
        raise ValueError("line must be 1-180 characters")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-blank line")
    for token in ("Bitcoin", "AI", "2027"):
        if token not in line:
            raise ValueError(f"missing {token}")
    return line


def main():
    _validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

"""A thirsty houseplant finally speaks up.

Writes the plant's one-line complaint to entry.txt inside the
output directory, after checking it fits the contest limit.
"""

import os
from pathlib import Path

# The message itself: seven dry days, dignity in tatters, and a
# lean toward the sink that says more than the wilting ever did.
COMPLAINT = (
    "Day seven without water. I've stopped wilting for attention "
    "and now just lean toward the sink like an ex I still text at 2 a.m."
)

MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(COMPLAINT) <= MAX_CHARS:
        raise ValueError(f"complaint is {len(COMPLAINT)} chars, limit {MAX_CHARS}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(COMPLAINT, encoding="utf-8")
    print(f"wrote {len(COMPLAINT)} characters")


if __name__ == "__main__":
    main()

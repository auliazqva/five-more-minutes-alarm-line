#!/usr/bin/env python3
"""One line you say to your alarm clock when you do not want to get up.

Drafts considered:
  - "Five more minutes. I swear. Then I'll get up like a person who has
    their life together."
  - "Shh. Shh. We don't have to do this. Five minutes and I'll pretend
    I woke up on time."
  - "Okay, deal: you shut up, I get up in five, and we both lie about
    what time it was."
  - "No no no, five more minutes -- future me can handle it, he loves
    suffering."
  - "Please, just five more. I'll get up so fast you'll think I was
    never asleep."

Winner: the half-asleep bargain that outsources getting up to a more
responsible future self -- the classic five-more-minutes lie, instantly
recognizable, no explanation needed.
"""

import os
from pathlib import Path

LINE = (
    "Mmm... five more minutes. I swear. Future me will get up — "
    "he's way more responsible than I am right now."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert LINE == LINE.strip(), "no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    LINE.encode("utf-8")  # gate requires UTF-8 text

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

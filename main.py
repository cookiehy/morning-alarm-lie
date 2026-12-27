"""One sentence: the lie you tell yourself every morning.

The next-alarm promise, repeated at three snoozes, face-down beside
yesterday's cold tea: the bed-making person never arrives.
"""

import os
from pathlib import Path

LINE = (
    "I'll get up on the next alarm and be the kind of person who makes "
    "the bed, I promise at 7:04, 7:13 and 7:26, face-down beside "
    "yesterday's cold tea."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

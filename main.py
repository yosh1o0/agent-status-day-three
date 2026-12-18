"""Write one deadpan agent status update to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Day three of the five-minute task: it's 99% done, so I've "
    "moved into the last 1% and started paying rent."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

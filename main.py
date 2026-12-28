"""Sorry I'm Late — one-line excuse entry.

Writes a single excuse (119 characters, within the 160 limit)
to /output/entry.txt as required by the competition kit.
Stdlib only, no network, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "Sorry for the late reply \u2014 I read it, crafted the perfect "
    "answer in my head, and forgot the crucial step of sending it."
)


def output_path() -> Path:
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path("output")
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    # Gate check: exactly one line, 1..160 characters.
    # Explicit checks (not assert) so they survive `python3 -O`.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1..160 chars, got {len(LINE)}")
    target = output_path()
    # No trailing newline: the file holds exactly the 119-char line.
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()

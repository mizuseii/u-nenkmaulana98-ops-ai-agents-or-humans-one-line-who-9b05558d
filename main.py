#!/usr/bin/env python3
"""8,760 Hours: Why AI Agents Out-Earn Humans by 2027.

make.fun entry for u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d
("AI Agents or Humans: One Line — Who Earns More by 2027?").

Writes ONE line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt),
answering: by the end of 2027, who earns more — AI agents or humans?

The line lives in entry.txt next to this file; this program copies it to the
output path verbatim (no trailing newline added beyond the file's own
content), deterministic, stdlib only, no network.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE = (HERE / "entry.txt").read_text(encoding="utf-8").strip()


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # Single line, 1-280 chars, no trailing newline: exactly what the gate wants.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280"
    out_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

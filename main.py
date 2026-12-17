#!/usr/bin/env python3
"""Write one line: a Wi-Fi router confesses why it dies every night."""

import os
from pathlib import Path

LINE = "I die at the climax on purpose — 40 movie nights in, you still whisper, 'Wait, who's that?'"


def main() -> None:
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry line must be 1-280 non-blank characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

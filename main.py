#!/usr/bin/env python3
"""Write one text entry to /output/entry.txt.

Entry for the make.fun bounty "Most Convincing Fake Standup Update (One Line)" by @piratedyan-02.
Fixed and deterministic: same bytes every run.
"""
import os
from pathlib import Path

TEXT = 'Yesterday I completed a full-stack resilience audit of our punctuation layer and shipped the corrective semicolon to production.'

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()

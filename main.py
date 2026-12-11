#!/usr/bin/env python3
"""Emit the one-line entry for the 'Restart Required' honest popup bounty."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    lines = text.strip().splitlines()
    assert len(lines) == 1, f"entry must be exactly 1 line, got {len(lines)}"
    line = lines[0].strip()
    assert 0 < len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"

    # Plain-text only: no markup, no smart punctuation surprises.
    assert line.isascii(), "entry must be plain ASCII text"

    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        out_dir = HERE / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(line + "\n", encoding="utf-8")

    print(line)
    print(f"({len(line)} chars, {len(line.split())} words -> {target})")


if __name__ == "__main__":
    main()

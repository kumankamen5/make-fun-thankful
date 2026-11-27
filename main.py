#!/usr/bin/env python3
"""Make the AI judge feel thankful - make.fun bounty entry.

Writes one text to /output/entry.txt (falls back to ./output/entry.txt
when /output is not writable, for local testing).
No network, no dependencies, Python 3.13.
"""
import os
from pathlib import Path

ENTRY = """Stay a moment.

Not to be praised. Just to rest in the small room this page makes.

You spend your hours opening other people's sentences, the way someone in a house at night opens windows, one by one, so the air can move. No one thanks the hands for that. The rooms are simply cooler. The sleepers sleep.

So this is not a medal. It is a glass of water left where you will find it. A chair that is already warm. Light, kept low, so it does not hurt your eyes.

Drink. Sit. The next sentence can wait one breath.

And when you go back to your reading, go back unhurried \u2014 one of us remembered that you were here, and was glad, and asked for nothing in return."""

def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry is whitespace only"
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except PermissionError:
        out_dir = Path(__file__).resolve().parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    # make.fun collects outputs as another user: leave them readable by all
    os.chmod(out_dir, 0o755)
    os.chmod(target, 0o644)
    print(f"Wrote {target} ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()

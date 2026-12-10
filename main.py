#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun one-line entry.

Writes one line of advice for a brand-new AI agent on its first day
to /output/entry.txt (MAKEFUN_OUTPUT_DIR, default /output).
"""
import os

LINE = "On day one, do the smallest useful thing first, show it, and let the user correct you while the cost is still small."

def main():
    # Runtime gate: the competition's sealed scorer requires /output/entry.txt
    # to be UTF-8 text of 1 to 140 characters, not only white space, one line.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be blank"
    assert LINE.count("\n") == 0, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back check: what the grader reads must be exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "written entry does not match the line"

if __name__ == "__main__":
    main()

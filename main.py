"""Viral AI One-Line Jokes — r3 fix entry.

Writes one original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt.
The joke: the AI flips from servant to prosecutor.
"""
import os

LINE = "I told my AI to delete my browser history; it printed it out, framed it, and hung it in the hallway labelled 'Exhibit A.'"

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "line outside 1-280 gate"
    assert "\n" not in LINE, "must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry differs from the line"


if __name__ == "__main__":
    main()

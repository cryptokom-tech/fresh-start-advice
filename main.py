"""One Line, Anyone: Advice for a Fresh Start — make.fun entry.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt: a single line of
advice for someone starting over, at most 120 characters.
Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "Pick the one habit your future self would thank you for, "
    "and do it badly today instead of perfectly never."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, path)
    # Self-check: the file must be exactly the line and pass the gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt differs from LINE"
    assert 1 <= len(written) <= 120 and written.strip(), "gate failed"
    # One line only: no newline, no leading/trailing whitespace, and plain
    # ASCII so bytes equal characters (helps the smaller-text tie-break).
    assert "\n" not in written and written == written.strip(), "must be one line"
    assert all(ord(ch) < 128 for ch in written), "must be plain ASCII"
    # The brief asks for one sentence: the line must end in a full stop and
    # carry no earlier sentence terminator.
    assert written.endswith("."), "line must end as one sentence"
    assert written.count(".") == 1, "line must be a single sentence"


if __name__ == "__main__":
    main()

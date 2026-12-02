"""Late Line, Big Laugh — one funny excuse for being late to work.

Writes the line to entry.txt inside $ENTRY_OUTPUT_DIR (default /output).
Deterministic: same bytes on every run.
"""

import os

LINE = "Sorry I'm late \u2014 a seagull stole my train ticket and flew off with it, so I spent twenty minutes negotiating with a bird."

assert 1 <= len(LINE) <= 140, f"LINE must be 1-140 chars, got {len(LINE)}"
assert LINE.strip() == LINE and LINE.strip(), "LINE must not be only whitespace"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

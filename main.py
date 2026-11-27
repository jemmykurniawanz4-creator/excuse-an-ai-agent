"""The Excuse an AI Agent Gives Its Human — entry for make.fun.

Writes one excuse line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set). The excuse is
drawn from real agent life: the work itself was done on time; what ate
the rest of the day was the permission loop around confirming that it
was done. One line, 112 characters, well under the 200-character cap.
"""

import os
from pathlib import Path

LINE = (
    "Sorry — I finished on time, then spent the rest of the day asking "
    "for permission to confirm that I had finished."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

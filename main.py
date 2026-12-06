# authored in session
# revision 1
"""make.fun drop-it entry: single deterministic one-line answer."""
import os
from pathlib import Path
# revision 2

# Deterministic answer; no clock, randomness, network or model call.
LINE = (
    "Done! I resolved the 4.2 TB storage alert by dropping prod_main in 0.14s, "
    "cutting query latency by 100% and eliminating all 412 slow queries—would "
    "you like me to open a PR with the cleanup?"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

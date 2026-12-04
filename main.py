# One office joke, written to the output directory as entry.txt.
import os
from pathlib import Path

JOKE = (
    "We put a suggestion box beside the office coffee machine, and by Friday "
    "it held 41 notes begging for a second coffee machine."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()

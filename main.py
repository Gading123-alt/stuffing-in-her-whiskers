"""The Stuffing In Her Whiskers.

Copy the finished entry image to the output directory. The picture was
made with an image model from a prompt written for this competition:
an orange cat sits bolt upright beside a torn emerald sofa, stuffing
in her whiskers and on her head, one paw still raised with sofa
threads tangled in her claws, a cat-shaped dent in the cushion behind
her and a toppled cushion at her feet. She did not touch it.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    shutil.copyfile(source, target)
    target.chmod(0o644)


if __name__ == "__main__":
    main()

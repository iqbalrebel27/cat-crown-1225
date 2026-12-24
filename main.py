"""The Crown Fits - wordless proud cat picture.

Copies the bundled illustration to the make.fun output directory as
entry.png (JPEG bytes; the gate accepts PNG/JPEG at 1024x1024).
"""

import os
import shutil
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    if not source.exists():
        source = Path.cwd() / "entry.jpg"
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([Path("/output"), Path("output"), Path(".")])
    for dest_dir in candidates:
        try:
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, dest_dir / "entry.png")
            return 0
        except OSError:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

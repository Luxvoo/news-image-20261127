import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE_IMAGE = ROOT / "asset.png"


def output_path() -> Path:
    folder = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def main() -> None:
    if not SOURCE_IMAGE.is_file():
        raise FileNotFoundError(f"missing bundled image: {SOURCE_IMAGE.name}")
    target = output_path()
    shutil.copyfile(SOURCE_IMAGE, target)
    if target.stat().st_size != SOURCE_IMAGE.stat().st_size:
        raise OSError("output image size does not match the bundled image")


if __name__ == "__main__":
    main()

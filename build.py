"""Build script for packaging Hide Hard Button into an .ankiaddon archive."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC_DIR = ROOT / "src" / "hide_hard_button"
DIST_DIR = ROOT / "dist"
PACKAGE_NAME = "hide_hard_button"
ADDON_FILES = ("__init__.py", "config.json", "config.md", "manifest.json")


def build_ankiaddon() -> Path:
    """Create dist/hide_hard_button.ankiaddon with files at the zip root."""
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_path = DIST_DIR / f"{PACKAGE_NAME}.ankiaddon"

    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for filename in ADDON_FILES:
            src_file = SRC_DIR / filename
            if not src_file.is_file():
                raise FileNotFoundError(f"Missing required add-on file: {src_file}")
            zf.write(src_file, arcname=filename)

    return out_path


def install_local() -> Path:
    """Copy add-on files into the local Anki addons21 directory."""
    appdata = os.environ.get("APPDATA")
    if not appdata:
        raise RuntimeError("APPDATA environment variable is not set.")
    target_dir = Path(appdata) / "Anki2" / "addons21" / PACKAGE_NAME
    target_dir.mkdir(parents=True, exist_ok=True)

    for filename in ADDON_FILES:
        shutil.copy2(SRC_DIR / filename, target_dir / filename)

    manifest = json.loads((SRC_DIR / "manifest.json").read_text(encoding="utf-8"))
    meta_path = target_dir / "meta.json"
    meta = (
        json.loads(meta_path.read_text(encoding="utf-8"))
        if meta_path.is_file()
        else {}
    )
    meta["name"] = manifest["name"]
    meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    return target_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Hide Hard Button .ankiaddon")
    parser.add_argument(
        "--install-local",
        action="store_true",
        help="Also copy add-on files to %%APPDATA%%\\Anki2\\addons21\\hide_hard_button",
    )
    args = parser.parse_args()

    out_path = build_ankiaddon()
    print(f"Built {out_path}")

    if args.install_local:
        target = install_local()
        print(f"Installed locally to {target}")


if __name__ == "__main__":
    main()

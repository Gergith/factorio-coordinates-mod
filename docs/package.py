"""Makes the zip that Factorio installs: python docs/package.py"""
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["info.json", "settings.lua", "control.lua", "locale/en/coordinates.cfg", "changelog.txt", "LICENSE"]

version = json.loads((ROOT / "info.json").read_text())["version"]
name = f"coordinates_{version}"
with zipfile.ZipFile(ROOT / "downloads" / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for file in FILES:
        z.write(ROOT / file, f"{name}/{file}")
print("made", f"downloads/{name}.zip")

"""Makes changelog.txt and the zip that Factorio installs: python docs/package.py"""
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["info.json", "settings.lua", "control.lua", "locale/en/coordinates.cfg", "changelog.txt", "LICENSE"]


def factorio_changelog(markdown):
    """Turns CHANGELOG.md into the exact format Factorio reads."""
    lines = []
    for line in markdown.splitlines():
        if line.startswith("## "):
            lines += ["-" * 99, "Version: " + line[3:]]
        elif line.startswith("### "):
            lines.append("  " + line[4:] + ":")
        elif line.startswith("- "):
            lines.append("    " + line)
        elif line.startswith("Date: "):
            lines.append(line)
    return "\n".join(lines) + "\n"


def main():
    version = json.loads((ROOT / "info.json").read_text())["version"]
    (ROOT / "changelog.txt").write_text(factorio_changelog((ROOT / "CHANGELOG.md").read_text()))
    name = f"coordinates_{version}"
    with zipfile.ZipFile(ROOT / "downloads" / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for file in FILES:
            z.write(ROOT / file, f"{name}/{file}")
    print("made", f"downloads/{name}.zip")


if __name__ == "__main__":
    main()

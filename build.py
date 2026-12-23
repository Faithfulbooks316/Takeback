#!/usr/bin/env python3
"""Check the app and build the zip buyers download.

Usage:  python3 build.py [https://your-live-link]
"""
import json
import sys
import zipfile
from pathlib import Path

VERSION = "3.0.0"
ROOT = Path(__file__).resolve().parent
APP = ROOT / "app"
APP_FILES = ["index.html", "sw.js", "manifest.webmanifest", "_headers",
             "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png"]


def main():
    link = sys.argv[1].strip() if len(sys.argv) > 1 else ""
    if link and not link.startswith("https://"):
        sys.exit("The live link must start with https:// or the camera won't work.")
    missing = [f for f in APP_FILES if not (APP / f).is_file()]
    if missing:
        sys.exit("Missing from app/: " + ", ".join(missing))
    json.loads((APP / "manifest.webmanifest").read_text(encoding="utf-8"))

    live = f"YOUR LINK\n  {link}\n\n" if link else "Host your own copy first (see the last section), then use that link below.\n\n"
    start = (ROOT / "buyer" / "START-HERE.txt").read_text(encoding="utf-8").replace("{{LIVE}}", live)

    out = ROOT / "dist" / f"teleprompter-v{VERSION}.zip"
    out.parent.mkdir(exist_ok=True)
    # Only the files named here go to buyers.
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("START-HERE.txt", start.replace("\n", "\r\n"))
        z.write(ROOT / "LICENSE", "LICENSE.txt")
        for f in APP_FILES:
            z.write(APP / f, f"app/{f}")
    print(f"Built {out.relative_to(ROOT)} ({out.stat().st_size:,} bytes)")
    if not link:
        print("No live link given, so START-HERE tells buyers to host their own copy.")


if __name__ == "__main__":
    main()

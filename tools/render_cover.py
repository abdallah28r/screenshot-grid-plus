"""Render the icon PNGs and the cover image with headless Chrome.

Usage:  python tools/render_cover.py
Writes: extension/icons/icon{16,32,48,128}.png  (from assets/icon.svg)
        assets/cover.png                          (from assets/cover.html, 1280x640)
Needs Google Chrome and Pillow (pip install pillow).
"""
import subprocess, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def shot(url, out, w, h):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--allow-file-access-from-files", "--default-background-color=00000000",
                    f"--window-size={w},{h}", "--virtual-time-budget=4000",
                    f"--screenshot={out}", url], check=True, capture_output=True)


def main():
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        svg = (ROOT / "assets" / "icon.svg").as_uri()
        (t / "i.html").write_text(f'<body style="margin:0"><img src="{svg}" style="display:block;width:512px;height:512px">', encoding="utf-8")
        shot((t / "i.html").as_uri(), t / "big.png", 512, 512)
        big = Image.open(t / "big.png").convert("RGBA")
        for s in (16, 32, 48, 128):
            big.resize((s, s), Image.LANCZOS).save(ROOT / "extension" / "icons" / f"icon{s}.png")
    cover = ROOT / "assets" / "cover.png"
    shot((ROOT / "assets" / "cover.html").as_uri(), cover, 1280, 640)
    Image.open(cover).convert("RGB").save(cover, optimize=True)
    print("icons and cover rendered")


if __name__ == "__main__":
    main()

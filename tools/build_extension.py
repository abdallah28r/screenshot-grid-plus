"""Build the Chrome extension from the website.

Usage:  python tools/build_extension.py
Output: dist/extension/            (load it in chrome://extensions with "Load unpacked")
        dist/screenshot-grid-plus-extension-v<version>.zip   (attach to a GitHub release)

The site keeps its single index.html. Chrome extensions (Manifest V3) don't allow inline
scripts, so the build moves the page's <script> into app.js and links it from index.html.
"""
import json, re, shutil, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "extension"
OUT = ROOT / "dist" / "extension"


def main():
    manifest = json.loads((SRC / "manifest.json").read_text(encoding="utf-8"))
    version = manifest["version"]

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    html = (ROOT / "index.html").read_text(encoding="utf-8")
    scripts = re.findall(r"<script>(.*?)</script>", html, flags=re.S)
    if len(scripts) != 1:
        raise SystemExit(f"expected one inline <script> in index.html, found {len(scripts)}")
    html = html.replace(f"<script>{scripts[0]}</script>", '<script src="app.js"></script>')
    if re.search(r"\son[a-z]+=\"", html):
        raise SystemExit("index.html has inline event handlers (onclick=...), which extensions block")
    (OUT / "index.html").write_text(html, encoding="utf-8")
    (OUT / "app.js").write_text(scripts[0], encoding="utf-8")

    for name in ("manifest.json", "background.js"):
        shutil.copy2(SRC / name, OUT / name)
    shutil.copytree(SRC / "icons", OUT / "icons")
    (OUT / "assets").mkdir()
    shutil.copy2(ROOT / "assets" / "icon.svg", OUT / "assets" / "icon.svg")  # favicon used by index.html

    zpath = ROOT / "dist" / f"screenshot-grid-plus-extension-v{version}.zip"
    zpath.unlink(missing_ok=True)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(OUT).as_posix())
    print(f"built {OUT}\nzip   {zpath}")


if __name__ == "__main__":
    main()

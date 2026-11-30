![Screenshot Grid Plus](assets/cover.png)

# Screenshot Grid Plus

A free, in-browser tool for putting episode screenshots into a clean grid: every frame whole and sharp, sorted by time in the episode, ready to post on X.

**Use it here:** https://abdallah28r.github.io/screenshot-grid-plus/
**Or as a Chrome extension:** [download from Releases](https://github.com/abdallah28r/screenshot-grid-plus/releases/latest)

- Suggests every layout for your number of screenshots (2 × 4, 4 × 2, 3 × 3…), tall or wide.
- **New:** pick any number of columns yourself (More options → *Choose the number of columns*).
- Sorts frames by the time in their file names (e.g. `…mkv_snapshot_19.33.762`), and you can still drag them anywhere.
- Removes black bars, zoom into any frame, swap or replace frames.
- Subtitle stack: one full frame with thin subtitle strips under it. Drag any row's bottom edge to resize it freely.
- Exports at the largest size X keeps (4096 px), or copy it straight to the clipboard.
- Everything runs in your browser. Your screenshots are never uploaded.

## Install the Chrome extension

1. Download `screenshot-grid-plus-extension-v….zip` from the [latest release](https://github.com/abdallah28r/screenshot-grid-plus/releases/latest) and unzip it.
2. Open `chrome://extensions` and turn on **Developer mode** (top right).
3. Click **Load unpacked** and pick the unzipped folder.
4. Click the extension's icon in the toolbar to open the tool in a new tab.

The extension needs no permissions and works without the internet.

## Build

```
python tools/build_extension.py   # dist/extension/ and the release zip
python tools/render_cover.py      # icon PNGs and assets/cover.png (needs Chrome and Pillow)
```

## Credits

Based on [Screenshot Grid](https://github.com/7mt0/screenshot-grid) by 7mto ([@aka7mto](https://x.com/aka7mto) on X).

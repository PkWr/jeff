<!-- Generated from the vault (40 Projects/Jeff/Usage.md). Do not edit here. -->

# Using Jeff

- **Build:** `python3 build.py` writes `index.html` (the built tool, committed so GitHub Pages can serve it), and copies Changelog and Usage from the vault. Edit `tpl.html`, never `index.html`.
- **Your own images:** Source tab. Drop a folder (or images) anywhere on the page, or use Choose folder, to replace the pages; nothing is uploaded. "Original pages" (local build only) restores the embedded set. Chrome and Edge remember the folder (only where it is, no copies): "Use it again" brings it back in one tap, and it reloads by itself if the browser kept permission; "Forget" clears it. iPhone HEIC photos only open in Safari. Frames (same tab) is for skipping and reordering.
- **Show tab:** Themes, Theme sequence, Timing and Format. Files load in name order (up to 64; jpg, png, webp, gif).
- **Images are never committed.** `index.html` is built with no images; add them on the Source tab (images stay on your computer). For a local copy with your pages embedded, keep `imgs.local.json` next to `build.py` (gitignored); `python3 build.py` then also writes `Jeff.local.html`. Never commit either.
- **Themes and sequences:** saved in browser localStorage. Use "Export all" to back them up.
- **Export:** video is real time; GIF with info sheets or a clip length is built frame by frame (larger). Sequence export is video only.
- **Defaults:** Strip layer is Off until switched on.

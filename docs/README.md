# AIOSut User Guide — Editing & Rebuild Instructions

This folder contains the editable source, screenshots, build script, and generated outputs for the **AIOSut Urban Planner User Guide**.

## Files in This Folder

| File / Folder | Purpose |
| --- | --- |
| `user_guide.md` | **Editable source** in Markdown. Make all text changes here. |
| `images/` | Screenshots referenced by `user_guide.md` (`01_...png` – `10_...png`). |
| `build_docs.py` | Compiles `user_guide.md` into styled HTML and print-ready A4 PDF. |
| `user_guide.html` | Styled web guide (links to `images/`). |
| `user_guide_standalone.html` | Single-file HTML with embedded images for easy sharing. |
| `user_guide.pdf` | Formatted A4 PDF with cover, TOC, headers/footers, and page numbers. |

---

## Local Setup

> Requires **Python 3.9+**.

### Option A: Full Rebuild (HTML + Automatic PDF)

Install Markdown and Playwright (used for headless Chromium PDF rendering):

```bash
pip install markdown playwright
playwright install chromium
```

### Option B: Lightweight Setup (HTML Only + Browser Print to PDF)

If you prefer not to install Playwright/Chromium:

```bash
pip install markdown
```

---

## How to Edit & Rebuild

1. Open `docs/user_guide.md` in any text or Markdown editor and edit the content.
2. To replace a screenshot, overwrite the corresponding PNG in `docs/images/` (or add a new PNG and reference it with `![Caption text](images/your_image.png)`).
   - Every standalone image paragraph is automatically wrapped in a bordered figure card with its alt text displayed as the caption.
   - Blockquotes starting with `**Note:**`, `**Tip:**`, `**Important:**`, or `**Prototype Note:**` are automatically styled as coloured callout boxes.
3. Run the build script from the repository root (or from inside `docs/`):

```bash
# Rebuild both docs/user_guide.html and docs/user_guide.pdf
python docs/build_docs.py

# Rebuild a single-file shareable HTML with embedded images
python docs/build_docs.py --html-only --standalone --html docs/user_guide_standalone.html

# Rebuild HTML only (Option B — no Playwright required)
python docs/build_docs.py --html-only
```

If using **Option B**, open `docs/user_guide.html` in Chrome or Edge, click the **Print / Save as PDF** button in the sidebar, and make sure **Background graphics** is enabled in the print dialog.

---

## Customising Styling

All HTML and `@media print` CSS (colours, fonts, cover banner, margins, image heights, and PDF header/footer templates) live in `docs/build_docs.py`.

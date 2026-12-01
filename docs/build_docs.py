#!/usr/bin/env python3
"""
Build the AIOSut User Guide HTML and PDF from docs/user_guide.md.

Usage:
    python3 docs/build_docs.py                # Build docs/user_guide.html and docs/user_guide.pdf
    python3 docs/build_docs.py --html-only    # Build HTML only
    python3 docs/build_docs.py --standalone   # Embed images as base64 in HTML (single-file sharing)

Dependencies:
    pip install markdown playwright
    (Requires Chromium via Playwright or system Google Chrome for PDF generation.)
"""

import argparse
import base64
import mimetypes
import re
from pathlib import Path

import markdown

DOCS_DIR = Path(__file__).resolve().parent
DEFAULT_MD = DOCS_DIR / "user_guide.md"
DEFAULT_HTML = DOCS_DIR / "user_guide.html"
DEFAULT_PDF = DOCS_DIR / "user_guide.pdf"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <style>
    :root {{
      --primary: #163a5f;
      --primary-light: #24578a;
      --accent: #0f766e;
      --accent-soft: #eef7f6;
      --warn-bg: #fff8eb;
      --warn-border: #d97706;
      --note-bg: #f0f6fc;
      --note-border: #2563eb;
      --text: #1e293b;
      --muted: #526071;
      --border: #d9e2ec;
      --surface: #f8fafc;
      --bg: #ffffff;
    }}

    * {{
      box-sizing: border-box;
    }}

    html {{
      scroll-behavior: smooth;
    }}

    body {{
      margin: 0;
      padding: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      font-size: 15.5px;
      line-height: 1.65;
      color: var(--text);
      background: #f1f5f9;
    }}

    .page-shell {{
      display: flex;
      max-width: 1240px;
      margin: 0 auto;
      min-height: 100vh;
    }}

    /* Sidebar TOC (Screen only) */
    .sidebar {{
      width: 270px;
      flex: 0 0 270px;
      position: sticky;
      top: 0;
      height: 100vh;
      overflow-y: auto;
      padding: 28px 20px;
      background: var(--bg);
      border-right: 1px solid var(--border);
    }}

    .sidebar-brand {{
      font-weight: 700;
      font-size: 14px;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--accent);
      margin-bottom: 4px;
    }}

    .sidebar-title {{
      font-weight: 700;
      font-size: 17px;
      color: var(--primary);
      margin: 0 0 18px 0;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border);
    }}

    .sidebar .toc ul {{
      list-style: none;
      margin: 0;
      padding-left: 0;
    }}

    .sidebar .toc ul ul {{
      padding-left: 14px;
      margin-top: 4px;
      border-left: 2px solid var(--border);
    }}

    .sidebar .toc li {{
      margin: 6px 0;
      line-height: 1.35;
    }}

    .sidebar .toc a {{
      color: var(--muted);
      text-decoration: none;
      font-size: 13.5px;
      display: block;
      padding: 2px 4px;
      border-radius: 4px;
      transition: color 0.15s, background 0.15s;
    }}

    .sidebar .toc a:hover {{
      color: var(--primary);
      background: var(--surface);
    }}

    .sidebar-actions {{
      margin-top: 24px;
      padding-top: 16px;
      border-top: 1px solid var(--border);
    }}

    .print-btn {{
      width: 100%;
      padding: 9px 14px;
      background: var(--primary);
      color: #fff;
      border: none;
      border-radius: 6px;
      font-size: 13.5px;
      font-weight: 600;
      cursor: pointer;
    }}

    .print-btn:hover {{
      background: var(--primary-light);
    }}

    /* Main Content */
    .content {{
      flex: 1;
      min-width: 0;
      background: var(--bg);
      padding: 44px 56px 64px 56px;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.06);
    }}

    /* Cover Banner */
    .doc-cover {{
      background: linear-gradient(135deg, #163a5f 0%, #0f5c6e 100%);
      color: #ffffff;
      padding: 34px 38px;
      border-radius: 12px;
      margin-bottom: 32px;
    }}

    .doc-cover .eyebrow {{
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: #a7f3d0;
      margin-bottom: 8px;
    }}

    .doc-cover h1 {{
      color: #ffffff;
      font-size: 30px;
      line-height: 1.2;
      margin: 0 0 10px 0;
      border: none;
      padding: 0;
    }}

    .doc-cover .subtitle {{
      font-size: 15.5px;
      color: #e2e8f0;
      margin: 0 0 18px 0;
      max-width: 680px;
    }}

    .doc-meta {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
    }}

    .doc-meta span {{
      background: rgba(255, 255, 255, 0.14);
      border: 1px solid rgba(255, 255, 255, 0.22);
      padding: 4px 11px;
      border-radius: 999px;
      font-size: 12.5px;
      color: #f8fafc;
    }}

    /* Print TOC (hidden on screen, shown in PDF) */
    .print-toc {{
      display: none;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 18px 24px;
      margin-bottom: 24px;
    }}

    .print-toc h2 {{
      margin-top: 0;
      font-size: 16px;
      border-bottom: none;
      padding-bottom: 4px;
    }}

    .print-toc .toc ul {{
      list-style: none;
      padding-left: 0;
      margin: 0;
      columns: 2;
      column-gap: 28px;
    }}

    .print-toc .toc ul ul {{
      columns: 1;
      padding-left: 16px;
    }}

    .print-toc .toc li {{
      margin: 3px 0;
      font-size: 13px;
      break-inside: avoid;
    }}

    .print-toc .toc a {{
      color: var(--text);
      text-decoration: none;
    }}

    /* Typography */
    h1, h2, h3, h4 {{
      color: var(--primary);
      font-weight: 700;
      line-height: 1.3;
      scroll-margin-top: 20px;
    }}

    h2 {{
      font-size: 22px;
      margin-top: 38px;
      margin-bottom: 14px;
      padding-bottom: 8px;
      border-bottom: 2px solid var(--border);
    }}

    h3 {{
      font-size: 17.5px;
      margin-top: 26px;
      margin-bottom: 10px;
      color: #1e4b75;
    }}

    h4 {{
      font-size: 15.5px;
      margin-top: 18px;
      margin-bottom: 6px;
      color: var(--accent);
    }}

    p {{
      margin: 0 0 13px 0;
    }}

    ul, ol {{
      margin: 0 0 14px 0;
      padding-left: 24px;
    }}

    li {{
      margin-bottom: 5px;
    }}

    a {{
      color: var(--primary-light);
    }}

    code {{
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      font-size: 0.88em;
      background: #eef2f6;
      color: #0f2942;
      padding: 2px 6px;
      border-radius: 4px;
    }}

    pre {{
      background: #0f172a;
      color: #e2e8f0;
      padding: 14px 18px;
      border-radius: 8px;
      overflow-x: auto;
      font-size: 13.5px;
      line-height: 1.5;
      margin: 14px 0 18px 0;
    }}

    pre code {{
      background: transparent;
      color: inherit;
      padding: 0;
    }}

    hr {{
      border: none;
      border-top: 1px solid var(--border);
      margin: 30px 0;
    }}

    /* Tables */
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 16px 0 22px 0;
      font-size: 14px;
    }}

    th {{
      background: var(--primary);
      color: #ffffff;
      text-align: left;
      padding: 9px 12px;
      font-weight: 600;
    }}

    td {{
      padding: 8px 12px;
      border-bottom: 1px solid var(--border);
      vertical-align: top;
    }}

    tbody tr:nth-child(even) {{
      background: var(--surface);
    }}

    /* Callouts (from blockquotes) */
    blockquote {{
      margin: 16px 0 20px 0;
      padding: 13px 18px;
      background: var(--note-bg);
      border-left: 4px solid var(--note-border);
      border-radius: 0 8px 8px 0;
      color: #1e3a5f;
    }}

    blockquote p:last-child {{
      margin-bottom: 0;
    }}

    blockquote.callout-tip {{
      background: var(--accent-soft);
      border-left-color: var(--accent);
      color: #134e4a;
    }}

    blockquote.callout-note {{
      background: var(--note-bg);
      border-left-color: var(--note-border);
      color: #1e3a5f;
    }}

    blockquote.callout-important,
    blockquote.callout-warning {{
      background: var(--warn-bg);
      border-left-color: var(--warn-border);
      color: #78350f;
    }}

    /* Figures / Screenshots */
    figure.screenshot {{
      margin: 20px 0 26px 0;
      padding: 12px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      text-align: center;
    }}

    figure.screenshot img {{
      display: block;
      max-width: 100%;
      height: auto;
      margin: 0 auto;
      border-radius: 6px;
      border: 1px solid #e2e8f0;
      background: #ffffff;
    }}

    figure.screenshot figcaption {{
      margin-top: 10px;
      font-size: 13px;
      color: var(--muted);
      font-style: italic;
    }}

    /* Responsive */
    @media (max-width: 960px) {{
      .page-shell {{
        display: block;
      }}
      .sidebar {{
        position: static;
        width: 100%;
        height: auto;
        border-right: none;
        border-bottom: 1px solid var(--border);
      }}
      .content {{
        padding: 28px 22px 48px 22px;
      }}
    }}

    /* Print / PDF Styles */
    @page {{
      size: A4;
      margin: 18mm 15mm 20mm 15mm;
    }}

    @media print {{
      body {{
        background: #ffffff;
        font-size: 10pt;
        line-height: 1.46;
      }}

      .page-shell {{
        display: block;
        max-width: none;
      }}

      .sidebar {{
        display: none !important;
      }}

      .print-toc {{
        display: block;
        padding: 14px 20px;
        margin-bottom: 18px;
      }}

      .content {{
        padding: 0;
        box-shadow: none;
      }}

      .doc-cover {{
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
        padding: 20px 24px;
        margin-bottom: 14px;
      }}

      .doc-cover h1 {{
        font-size: 20pt;
      }}

      .doc-cover .subtitle {{
        font-size: 10pt;
        margin-bottom: 12px;
      }}

      h2 {{
        font-size: 14pt;
        margin-top: 18px;
        margin-bottom: 10px;
        padding-bottom: 5px;
        page-break-after: avoid;
        break-after: avoid;
      }}

      h3 {{
        font-size: 11.5pt;
        margin-top: 14px;
        margin-bottom: 7px;
        page-break-after: avoid;
        break-after: avoid;
      }}

      h4 {{
        font-size: 10.2pt;
        margin-top: 12px;
        margin-bottom: 5px;
        page-break-after: avoid;
        break-after: avoid;
      }}

      p {{
        margin-bottom: 9px;
      }}

      ul, ol {{
        margin-bottom: 10px;
      }}

      hr {{
        margin: 16px 0;
      }}

      table, blockquote, pre, figure.screenshot {{
        page-break-inside: avoid;
        break-inside: avoid;
      }}

      th, blockquote, tbody tr:nth-child(even) {{
        -webkit-print-color-adjust: exact;
        print-color-adjust: exact;
      }}

      figure.screenshot {{
        margin: 10px 0 13px 0;
        padding: 7px;
      }}

      figure.screenshot img {{
        max-height: 118mm;
        width: auto;
        max-width: 100%;
        object-fit: contain;
      }}

      figure.screenshot figcaption {{
        margin-top: 6px;
        font-size: 8.8pt;
      }}

      table {{
        font-size: 8.8pt;
        margin: 10px 0 14px 0;
      }}

      th {{
        padding: 6px 9px;
      }}

      td {{
        padding: 5px 9px;
      }}

      blockquote {{
        margin: 10px 0 13px 0;
        padding: 9px 13px;
      }}

      a {{
        color: var(--primary);
        text-decoration: none;
      }}
    }}
  </style>
</head>
<body>
  <div class="page-shell">
    <aside class="sidebar">
      <div class="sidebar-brand">AIOSut User Guide</div>
      <div class="sidebar-title">Contents</div>
      {toc_html}
      <div class="sidebar-actions">
        <button class="print-btn" onclick="window.print()">Print / Save as PDF</button>
      </div>
    </aside>

    <main class="content">
      <header class="doc-cover">
        <div class="eyebrow">User Documentation &middot; Urban Planning Decision-Support Tool</div>
        <h1>{title}</h1>
        <p class="subtitle">{subtitle}</p>
        <div class="doc-meta">
          <span>Audience: Urban Planners &amp; Decision-Makers</span>
          <span>Example Case: Vihdintie, Helsinki</span>
          <span>Research Council of Finland (AIOSut)</span>
        </div>
      </header>

      <nav class="print-toc">
        <h2>Contents</h2>
        {toc_html}
      </nav>

      {body_html}
    </main>
  </div>
</body>
</html>
"""


def enhance_html(body_html: str) -> str:
    """Wrap standalone images in <figure class='screenshot'> and style callouts."""
    # Convert <p><img alt="..." src="..." /></p> into semantic <figure> with caption
    img_pattern = re.compile(
        r'<p>\s*<img\s+([^>]*?)\s*/?>\s*</p>',
        re.IGNORECASE | re.DOTALL,
    )

    def _to_figure(match):
        attrs = match.group(1)
        alt_m = re.search(r'alt="([^"]*)"', attrs)
        caption = alt_m.group(1).strip() if alt_m else ""
        cap_html = f"<figcaption>{caption}</figcaption>" if caption else ""
        return f'<figure class="screenshot"><img {attrs} />{cap_html}</figure>'

    body_html = img_pattern.sub(_to_figure, body_html)

    # Style GitHub-style callouts: > **Tip:** ..., > **Note:** ..., > **Important:** ...
    def _style_callout(match):
        inner = match.group(1)
        lower = inner.lstrip().lower()
        cls = "callout-note"
        if lower.startswith("<p><strong>tip"):
            cls = "callout-tip"
        elif lower.startswith("<p><strong>important") or lower.startswith("<p><strong>warning") or lower.startswith("<p><strong>prototype"):
            cls = "callout-important"
        return f'<blockquote class="{cls}">{inner}</blockquote>'

    body_html = re.sub(
        r"<blockquote>(.*?)</blockquote>",
        _style_callout,
        body_html,
        flags=re.DOTALL,
    )
    return body_html


def embed_images_as_data_uris(html: str, base_dir: Path) -> str:
    """Replace local image src attributes with base64 data URIs for standalone HTML."""
    def _replace(match):
        src = match.group(1)
        if src.startswith(("http://", "https://", "data:")):
            return match.group(0)
        img_path = (base_dir / src).resolve()
        if not img_path.exists():
            return match.group(0)
        mime, _ = mimetypes.guess_type(str(img_path))
        mime = mime or "image/png"
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        return f'src="data:{mime};base64,{b64}"'

    return re.sub(r'src="([^"]+)"', _replace, html)


def extract_title_and_subtitle(md_text: str):
    """Extract top H1 title and optional italic/lead subtitle line from Markdown."""
    lines = md_text.splitlines()
    title = "AIOSut User Guide"
    subtitle = (
        "Interactive guide to exploring traffic, noise, and air quality scenarios "
        "in the AI-based Optimisation Tool for Sustainable Urban Planning."
    )
    body_start = 0

    for i, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            body_start = i + 1
            # Check for an immediate subtitle blockquote or italic paragraph
            j = body_start
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and lines[j].startswith("*") and lines[j].endswith("*") and not lines[j].startswith("**"):
                subtitle = lines[j].strip("* ").strip()
                body_start = j + 1
            break

    remaining_md = "\n".join(lines[body_start:]).lstrip()
    return title, subtitle, remaining_md


def build_html(md_path: Path, html_path: Path, standalone: bool = False) -> Path:
    md_text = md_path.read_text(encoding="utf-8")
    title, subtitle, body_md = extract_title_and_subtitle(md_text)

    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "attr_list", "sane_lists"],
        extension_configs={"toc": {"toc_depth": "2-3"}},
    )
    body_html = enhance_html(md.convert(body_md))
    toc_html = md.toc

    full_html = HTML_TEMPLATE.format(
        title=title,
        subtitle=subtitle,
        toc_html=toc_html,
        body_html=body_html,
    )

    if standalone:
        full_html = embed_images_as_data_uris(full_html, md_path.parent)

    html_path.write_text(full_html, encoding="utf-8")
    print(f"Built HTML: {html_path}")
    return html_path


def build_pdf(html_path: Path, pdf_path: Path) -> Path:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
        page = browser.new_page()
        page.goto(html_path.resolve().as_uri(), wait_until="networkidle")
        page.pdf(
            path=str(pdf_path),
            format="A4",
            print_background=True,
            display_header_footer=True,
            margin={"top": "18mm", "bottom": "20mm", "left": "15mm", "right": "15mm"},
            header_template=(
                '<div style="width:100%;font-size:8.5px;color:#64748b;'
                'font-family:-apple-system,Segoe UI,Arial,sans-serif;'
                'padding:0 15mm;display:flex;justify-content:space-between;">'
                '<span>AIOSut Urban Planning Decision-Support Tool</span>'
                '<span>User Guide</span>'
                '</div>'
            ),
            footer_template=(
                '<div style="width:100%;font-size:8.5px;color:#64748b;'
                'font-family:-apple-system,Segoe UI,Arial,sans-serif;'
                'padding:0 15mm;display:flex;justify-content:space-between;">'
                '<span>Research Council of Finland &middot; University of Helsinki SDA Group</span>'
                '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>'
                '</div>'
            ),
        )
        browser.close()
    print(f"Built PDF:  {pdf_path}")
    return pdf_path


def main():
    parser = argparse.ArgumentParser(description="Build HTML and PDF from docs/user_guide.md")
    parser.add_argument("--input", type=Path, default=DEFAULT_MD, help="Input Markdown path")
    parser.add_argument("--html", type=Path, default=DEFAULT_HTML, help="Output HTML path")
    parser.add_argument("--pdf", type=Path, default=DEFAULT_PDF, help="Output PDF path")
    parser.add_argument("--html-only", action="store_true", help="Skip PDF generation")
    parser.add_argument(
        "--standalone",
        action="store_true",
        help="Embed images directly into HTML as base64 data URIs",
    )
    args = parser.parse_args()

    html_path = build_html(args.input, args.html, standalone=args.standalone)
    if not args.html_only:
        build_pdf(html_path, args.pdf)


if __name__ == "__main__":
    main()

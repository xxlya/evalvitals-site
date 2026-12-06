#!/usr/bin/env python3
"""Build the static site into docs/.

Sources (edit these):
    index.html                         landing page, authored as an Artifact fragment
    content/understanding-bottleneck.md  the essay, Chinese first, then English, then references
    benchmark/report.html              the English benchmark report (Artifact fragment,
                                       copied from evalwatch-mvp/benchmarks/glassbox/results)
    assets/                            logo, favicon, product media

Output (generated, served by GitHub Pages):
    docs/index.html
    docs/blog/understanding-bottleneck/index.html
    docs/benchmark/index.html
    docs/assets/
"""
from __future__ import annotations

import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
DIST = ROOT / "docs"

DOMAIN = "evalvitals.com"
DESCRIPTION = (
    "EvalVitals reads a model's inputs, its outputs and, above all, what happens "
    "inside it, so teams can see why a model fails, prove what fixes it, and "
    "carry every verified fix into the next model."
)
FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
    "family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700"
    "&family=Inter:wght@400;500;600;700"
    "&family=JetBrains+Mono:wght@400;500;600"
    '&family=Noto+Serif+SC:wght@400;600;700&display=swap">'
)

RESET = """
  *, *::before, *::after { box-sizing: border-box; }
  * { margin: 0; padding: 0; }
  img, svg, video, canvas { display: block; max-width: 100%; }
  button, input, select, textarea { font: inherit; color: inherit; }
  ul, ol { list-style: none; }
  html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }
  @media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
"""

PAGE = """<!doctype html>
<html lang="{lang}"{html_attrs}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="{og_type}">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="light">
<link rel="icon" href="{asset_prefix}assets/evalvitals-mark.svg" type="image/svg+xml">
{fonts}
<style>{reset}</style>
</head>
<body>
{body}
</body>
</html>
"""


def split_title(raw: str, fallback: str) -> tuple[str, str]:
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    if not m:
        return fallback, raw
    return m.group(1).strip(), raw.replace(m.group(0), "", 1)


# --------------------------------------------------------------------------
# Landing page
# --------------------------------------------------------------------------

def build_index() -> None:
    title, body = split_title((ROOT / "index.html").read_text(encoding="utf-8"), "EvalVitals")
    out = DIST / "index.html"
    out.write_text(
        PAGE.format(
            lang="en", html_attrs="", title=title, description=DESCRIPTION,
            og_type="website", asset_prefix="", fonts=FONTS, reset=RESET,
            body=body.strip(),
        ),
        encoding="utf-8",
    )
    print(f"built {out.relative_to(ROOT)}  ({out.stat().st_size / 1024:.1f} KB)  title: {title}")


# --------------------------------------------------------------------------
# Benchmark report
# --------------------------------------------------------------------------

BENCH_BAR = """
<style>
  /* The report is a self-editing Artifact; its edit controls have no backend here. */
  #edbar { display: none !important; }
  .ev-bar { position: sticky; top: 0; z-index: 50; display: flex; align-items: center;
    justify-content: space-between; gap: 1rem; padding: .65rem max(5vw, 16px);
    background: rgba(251, 251, 248, .82); backdrop-filter: saturate(180%) blur(16px);
    -webkit-backdrop-filter: saturate(180%) blur(16px);
    border-bottom: 1px solid rgba(11, 15, 25, .07);
    font: 500 13px/1.2 Inter, ui-sans-serif, system-ui, sans-serif; }
  .ev-bar a { color: #384152; text-decoration: none; display: inline-flex; align-items: center; gap: .45rem; }
  .ev-bar a:hover { color: #1D4ED8; }
  .ev-bar a span { transition: transform .4s cubic-bezier(.22, 1, .36, 1); }
  .ev-bar a:hover span { transform: translateX(-3px); }
  .ev-bar .ev-tag { font: 600 10.5px/1 "JetBrains Mono", ui-monospace, monospace; letter-spacing: .14em;
    text-transform: uppercase; color: #1D4ED8; padding: .4rem .65rem; border-radius: 999px;
    background: rgba(29, 78, 216, .08); }
</style>
<header class="ev-bar">
  <a href="../"><span>←</span> evalvitals.com</a>
  <span class="ev-tag">GlassBox Benchmark</span>
</header>
"""


def build_benchmark() -> None:
    src = ROOT / "benchmark" / "report.html"
    title, body = split_title(src.read_text(encoding="utf-8"), "Benchmark report")
    out_dir = DIST / "benchmark"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "index.html"
    out.write_text(
        PAGE.format(
            lang="en",
            # The report follows the system theme by default; the site is light.
            html_attrs=' data-theme="light"',
            title=f"{title} — EvalVitals",
            description=(
                "Can we tell, before a model answers, whether this particular answer "
                "will go wrong? A technical report on white-box monitorability."
            ),
            og_type="article", asset_prefix="../", fonts="", reset=RESET,
            body=BENCH_BAR + body.strip(),
        ),
        encoding="utf-8",
    )
    print(f"built {out.relative_to(ROOT)}  ({out.stat().st_size / 1024:.1f} KB)")


# --------------------------------------------------------------------------
# Essay: a small Markdown renderer for the subset the essay uses
# --------------------------------------------------------------------------

def inline_md(text: str) -> str:
    text = html.escape(text, quote=False)
    links: list[str] = []

    def keep_link(m: re.Match) -> str:
        label, url = m.group(1), m.group(2)
        links.append(f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{label}</a>')
        return f"\x00{len(links) - 1}\x00"

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", keep_link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: links[int(m.group(1))], text)
    # Inline formatting inside link labels.
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", text)
    return text


def render_md(md: str) -> tuple[str, list[tuple[str, str]], str]:
    """Return (body_html, toc, h1_text)."""
    out: list[str] = []
    toc: list[tuple[str, str]] = []
    h1 = ""
    para: list[str] = []
    listing: list[str] = []
    list_tag = ""

    def flush() -> None:
        nonlocal para, listing, list_tag
        if para:
            out.append(f"<p>{inline_md(' '.join(para))}</p>")
            para = []
        if listing:
            items = "".join(f"<li>{inline_md(i)}</li>" for i in listing)
            out.append(f"<{list_tag}>{items}</{list_tag}>")
            listing, list_tag = [], ""

    for line in md.splitlines():
        s = line.strip()
        if not s:
            flush()
            continue
        if s.startswith("# "):
            flush()
            h1 = s[2:].strip()
            continue
        if s.startswith("## "):
            flush()
            text = s[3:].strip()
            sid = f"s{len(toc) + 1}"
            toc.append((sid, text))
            out.append(f'<h2 id="{sid}">{inline_md(text)}</h2>')
            continue
        if s.startswith("### "):
            flush()
            out.append(f"<h3>{inline_md(s[4:].strip())}</h3>")
            continue
        if s == "---":
            flush()
            continue
        if s.startswith(">"):
            flush()
            inner = s.lstrip("> ").strip()
            m = re.match(r"\*\*(TL;DR[:：]?)\*\*\s*(.*)", inner)
            if m:
                out.append(f'<aside class="tldr"><span>TL;DR</span><p>{inline_md(m.group(2))}</p></aside>')
            else:
                out.append(f"<blockquote><p>{inline_md(inner)}</p></blockquote>")
            continue
        m = re.match(r"(\d+)\.\s+(.*)", s)
        if m and (list_tag in ("", "ol")) and not para:
            list_tag = "ol"
            listing.append(m.group(2))
            continue
        m = re.match(r"[-*]\s+(.*)", s)
        if m and (list_tag in ("", "ul")) and not para:
            list_tag = "ul"
            listing.append(m.group(1))
            continue
        if listing:
            flush()
        para.append(s)
    flush()
    return "\n".join(out), toc, h1


def build_essay() -> None:
    md = (ROOT / "content" / "understanding-bottleneck.md").read_text(encoding="utf-8")
    # Layout of the source: "# <zh title> ... # <en title> ... ## References / 参考文献 ..."
    heads = [m.start() for m in re.finditer(r"^# ", md, re.M)]
    refs_at = re.search(r"^## References", md, re.M).start()
    zh_md, en_md, refs_md = md[heads[0]:heads[1]], md[heads[1]:refs_at], md[refs_at:]

    zh_html, zh_toc, zh_title = render_md(zh_md)
    en_html, en_toc, en_title = render_md(en_md)
    refs_items = re.findall(r"^\d+\.\s+(.*)$", refs_md, re.M)
    refs_html = "".join(f"<li>{inline_md(r)}</li>" for r in refs_items)

    def toc_html(toc):
        return "".join(f'<li><a href="#{sid}">{inline_md(t)}</a></li>' for sid, t in toc)

    tpl = (ROOT / "content" / "essay-template.html").read_text(encoding="utf-8")
    page = (
        tpl.replace("{{EN_TITLE}}", inline_md(en_title))
        .replace("{{ZH_TITLE}}", inline_md(zh_title))
        .replace("{{EN_BODY}}", en_html.replace('id="s', 'id="en-s'))
        .replace("{{ZH_BODY}}", zh_html.replace('id="s', 'id="zh-s'))
        .replace("{{EN_TOC}}", toc_html(en_toc).replace('href="#s', 'href="#en-s'))
        .replace("{{ZH_TOC}}", toc_html(zh_toc).replace('href="#s', 'href="#zh-s'))
        .replace("{{REFS}}", refs_html)
        .replace("{{REF_COUNT}}", str(len(refs_items)))
    )
    title, body = split_title(page, en_title)
    out_dir = DIST / "blog" / "understanding-bottleneck"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "index.html"
    out.write_text(
        PAGE.format(
            lang="en", html_attrs="", title=title,
            description=(
                "As AI begins improving AI, the scarcest capability is no longer getting "
                "the right answer. It is understanding what changed, and whether to trust it."
            ),
            og_type="article", asset_prefix="../../", fonts=FONTS, reset=RESET,
            body=body.strip(),
        ),
        encoding="utf-8",
    )
    print(f"built {out.relative_to(ROOT)}  ({out.stat().st_size / 1024:.1f} KB)")


def main() -> int:
    DIST.mkdir(exist_ok=True)
    build_index()
    build_essay()
    build_benchmark()

    dst = DIST / "assets"
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(ROOT / "assets", dst)

    # GitHub Pages otherwise runs the output through Jekyll.
    (DIST / ".nojekyll").write_text("", encoding="utf-8")
    # The custom domain is part of the build, not a file that happens to be
    # sitting in docs/. Deleting docs/ and rebuilding used to drop this and
    # silently unbind evalvitals.com.
    (DIST / "CNAME").write_text(DOMAIN + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

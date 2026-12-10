import base64
import math
import os
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(r"E:\hackathons\founder-marketing-playbook")
SVG_DIR = ROOT / "svg"
PUBLIC_SVG_DIR = ROOT / "public" / "svg"
PNG_DIR = ROOT / "charts"
SVG_DIR.mkdir(exist_ok=True)
PUBLIC_SVG_DIR.mkdir(parents=True, exist_ok=True)
PNG_DIR.mkdir(exist_ok=True)

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# Exact Lime Design System Tokens
PAGE = "#FFFFFF"
SURFACE = "#F6F5F2"
SURFACE_2 = "#EFEEEA"
SURFACE_3 = "#E6E4DF"
LINE = "#E6E4DF"
LINE_STRONG = "#CFCDC6"
FG = "#0F0F0D"
FG_2 = "#4A4943"
FG_3 = "#6B6A63"
ACCENT = "#E4F222"
ACCENT_WASH = "#F5F9C4"
ACCENT_LINE = "#7C8700"
DANGER = "#D93636"
DANGER_TEXT = "#B42323"
DANGER_TINT = "#FDEBEB"

FONT_SANS = "'Geist', ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif"
FONT_MONO = "'Geist Mono', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

GEIST_B64 = base64.b64encode((ROOT / "scripts" / "fonts" / "geist-latin.woff2").read_bytes()).decode("ascii")
GEIST_MONO_B64 = base64.b64encode((ROOT / "scripts" / "fonts" / "geist-mono-latin.woff2").read_bytes()).decode("ascii")

FONT_DEFS = (
    "<defs><style>"
    f"@font-face {{ font-family: 'Geist'; font-style: normal; font-weight: 100 900; font-display: swap; src: url(data:font/woff2;base64,{GEIST_B64}) format('woff2'); }}"
    f"@font-face {{ font-family: 'Geist Mono'; font-style: normal; font-weight: 100 900; font-display: swap; src: url(data:font/woff2;base64,{GEIST_MONO_B64}) format('woff2'); }}"
    "</style></defs>"
)


def card_shell(w: int, h: int, title: str, subtitle: str, body: str, footer: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">
  {FONT_DEFS}
  <rect x="0" y="0" width="{w}" height="{h}" rx="22" fill="{SURFACE}" stroke="{LINE}" stroke-width="1"/>
  <text x="60" y="66" font-family="{FONT_SANS}" font-size="30" font-weight="600" letter-spacing="-0.025em" fill="{FG}">{escape(title)}</text>
  <text x="60" y="96" font-family="{FONT_SANS}" font-size="16" font-weight="400" fill="{FG_3}">{escape(subtitle)}</text>
  {body}
  <line x1="60" y1="{h - 60}" x2="{w - 60}" y2="{h - 60}" stroke="{LINE}" stroke-width="1"/>
  <text x="60" y="{h - 28}" font-family="{FONT_SANS}" font-size="13.5" fill="{FG_3}">{escape(footer)}</text>
</svg>"""


def write_svg(name: str, content: str) -> Path:
    data = content.strip() + "\n"
    ET.fromstring(data)  # Enforce strict XML validity immediately
    path = SVG_DIR / f"{name}.svg"
    path.write_text(data, encoding="utf-8")
    shutil.copy2(path, PUBLIC_SVG_DIR / f"{name}.svg")
    return path


def render_png(svg_path: Path, png_path: Path, width: int, height: int):
    svg_text = svg_path.read_text(encoding="utf-8")
    html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: {width}px; height: {height}px; overflow: hidden; background: {PAGE}; font-family: {FONT_SANS}; }}
  svg {{ display: block; width: {width}px; height: {height}px; }}
</style>
</head>
<body>{svg_text}</body>
</html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
        tmp = f.name
    try:
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--force-device-scale-factor=2",
                f"--window-size={width},{height}",
                f"--screenshot={png_path}",
                f"file:///{tmp.replace(os.sep, '/')}",
            ],
            check=True,
            capture_output=True,
        )
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


# ---------------------------------------------------------------------------
# 01: Platform Adoption — Segmented Tick-Meters (Hero card)
# ---------------------------------------------------------------------------
def build_01_platform_adoption():
    W, H = 1200, 540
    metrics = [
        ("77%", "Multi-channel stack", "Combine 2+ channels (avg 3.0)", 77, True),
        ("45%", "Communities & Reddit", "High-intent threads & niches", 45, False),
        ("34%", "X / Build in public", "Demos, diagrams & peer replies", 34, False),
    ]
    parts = []
    col_w = 330
    gap = 45
    start_x = 60
    ticks = 20
    bar_w = 11.5
    bar_gap = 5.2
    bar_h = 74

    for idx, (val_str, label, sub, pct, is_hero) in enumerate(metrics):
        cx = start_x + idx * (col_w + gap)
        scale_y = 152
        bars_y = 172
        total_bar_w = ticks * bar_w + (ticks - 1) * bar_gap

        for mark in [0, 25, 50, 75, 100]:
            anchor = "start" if mark == 0 else ("end" if mark == 100 else "middle")
            mx = cx + total_bar_w if mark == 100 else cx + (mark / 100.0) * total_bar_w
            parts.append(
                f'<text x="{mx:.1f}" y="{scale_y}" font-family="{FONT_MONO}" font-size="12.5" fill="{FG_3}" text-anchor="{anchor}">{mark}</text>'
            )

        filled_exact = (pct / 100.0) * ticks
        active_fill = ACCENT if is_hero else FG
        active_stroke = ACCENT_LINE if is_hero else "none"
        for t in range(ticks):
            rx = cx + t * (bar_w + bar_gap)
            diff = filled_exact - t
            if diff >= 1.0:
                fill, opacity, stroke = active_fill, "1.0", active_stroke
            elif diff > 0:
                fill, opacity, stroke = active_fill, f"{max(0.32, diff):.2f}", active_stroke
            elif diff > -1.0:
                fill, opacity, stroke = active_fill, "0.18", "none"
            else:
                fill, opacity, stroke = SURFACE_3, "1.0", "none"
            st_attr = f' stroke="{stroke}" stroke-width="0.7"' if stroke != "none" else ""
            parts.append(
                f'<rect x="{rx:.1f}" y="{bars_y}" width="{bar_w:.1f}" height="{bar_h}" rx="3" fill="{fill}" fill-opacity="{opacity}"{st_attr}/>'
            )

        parts.append(f'<text x="{cx}" y="318" font-family="{FONT_SANS}" font-size="56" font-weight="600" letter-spacing="-0.03em" fill="{FG}">{val_str}</text>')
        parts.append(f'<text x="{cx}" y="352" font-family="{FONT_SANS}" font-size="17" font-weight="600" fill="{FG}">{escape(label)}</text>')
        parts.append(f'<text x="{cx}" y="376" font-family="{FONT_SANS}" font-size="14" fill="{FG_3}">{escape(sub)}</text>')

    # Secondary channel pills along bottom strip (exact per-pill widths totaling 1080px)
    secondary = [
        ("Short-form video", "30%", 176),
        ("Paid ads", "27%", 126),
        ("SEO & tools", "27%", 148),
        ("YouTube", "24%", 126),
        ("Creators", "23%", 128),
        ("LinkedIn", "17%", 128),
        ("Cold outreach", "14%", 166),
    ]
    px = 60
    py = 420
    for name, pct, w_pill in secondary:
        parts.append(f'<rect x="{px}" y="{py}" width="{w_pill}" height="34" rx="17" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
        parts.append(f'<text x="{px + 14}" y="{py + 21}" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{FG_2}">{escape(name)}</text>')
        parts.append(f'<text x="{px + w_pill - 14}" y="{py + 21}" font-family="{FONT_MONO}" font-size="12.5" font-weight="600" fill="{FG}" text-anchor="end">{pct}</text>')
        px += w_pill + 13.5

    return W, H, card_shell(
        W, H,
        "Where founders actually get customers",
        "Share of growing startups using each acquisition channel — no single platform dominates",
        "\n  ".join(parts),
        "Most builders pair one fast-feedback channel with one compounding engine. Data: Founder Marketing Dataset (2026)."
    )


# ---------------------------------------------------------------------------
# 02: All 9 Platforms — Full Ranked Bar Chart
# ---------------------------------------------------------------------------
def build_02_all_platforms():
    W, H = 1200, 640
    rows = [
        ("Reddit & niche communities", 44.7, "Answer real buyer questions & launch breakdowns", True),
        ("X / Build in public", 34.1, "Diagrams, short demos & daily peer replies", True),
        ("Short-form video (TikTok / Reels)", 30.3, "2-3 daily hook clips or slideshows, then scale via UGC", False),
        ("Paid ads (Meta / Google / ASA)", 27.3, "Purchase-event optimization after organic proof", False),
        ("SEO & free utility tools", 27.3, "Zero-signup free tools + daily long-tail guides", False),
        ("YouTube & long-form", 23.5, "Dedicated how-to tutorials & creator reviews", False),
        ("Creators, affiliates & partners", 22.7, "Niche micro-creators on rev-share or collab posts", False),
        ("LinkedIn content", 17.4, "Founder teardowns & B2B buyer proof posts", False),
        ("Cold outreach (Email & DM)", 13.6, "Personalized DMs, free custom demos & discovery calls", False),
    ]
    parts = []
    start_y = 148
    row_h = 46
    label_x = 60
    bar_x = 345
    max_bar_w = 340
    note_x = 760

    for i, (name, pct, tactic, hi) in enumerate(rows):
        y = start_y + i * row_h
        bw = (pct / 50.0) * max_bar_w
        fill = ACCENT if hi else FG
        stroke = f' stroke="{ACCENT_LINE}" stroke-width="0.9"' if hi else ""
        parts.append(f'<text x="{label_x}" y="{y + 20}" font-family="{FONT_SANS}" font-size="15" font-weight="500" fill="{FG}">{escape(name)}</text>')
        parts.append(f'<rect x="{bar_x}" y="{y + 4}" width="{max_bar_w}" height="22" rx="6" fill="{SURFACE_3}"/>')
        parts.append(f'<rect x="{bar_x}" y="{y + 4}" width="{bw:.1f}" height="22" rx="6" fill="{fill}"{stroke}/>')
        parts.append(f'<text x="{bar_x + max_bar_w + 14}" y="{y + 20}" font-family="{FONT_MONO}" font-size="14" font-weight="600" fill="{FG}">{pct:.1f}%</text>')
        parts.append(f'<text x="{note_x}" y="{y + 20}" font-family="{FONT_SANS}" font-size="13.5" fill="{FG_2}">{escape(tactic)}</text>')
        if i < len(rows) - 1:
            parts.append(f'<line x1="60" y1="{y + 38}" x2="1140" y2="{y + 38}" stroke="{LINE}" stroke-width="1"/>')

    return W, H, card_shell(
        W, H,
        "Every major platform has a repeatable playbook",
        "Adoption share alongside the core tactic founders use on each channel",
        "\n  ".join(parts),
        "Percentages exceed 100% because 77% of startups run 2 to 3 channels in parallel."
    )


# ---------------------------------------------------------------------------
# 03: Marketing Pricing — Real Monthly Budgets & Costs
# ---------------------------------------------------------------------------
def build_03_marketing_pricing():
    W, H = 1200, 620
    # Log-like positioned ranges from $0 to $30K/mo
    # Scale ticks: $0, $150, $500, $1K, $3K, $6K, $30K mapped cleanly on x=360..1120
    tiers = [
        ("Reddit, X & DIY SEO", "$0 cash", "5-8 hrs/wk time", 0.0, 0.05, True, "Organic posts, replies, free tools"),
        ("Cold outreach stack", "$0 - $150/mo", "Domains + sequencer", 0.02, 0.19, False, "Manual X/LI DMs or 2-3 warmup inboxes"),
        ("ASO & marketplace tools", "$50 - $150/mo", "+ $99/yr Apple fee", 0.10, 0.21, False, "Keyword research before naming your app"),
        ("UGC slideshow VA", "$200 - $500/mo", "2-3 posts/day", 0.23, 0.36, False, "Scale winning organic TikTok/Reels hooks"),
        ("Niche creator retainer", "$500 - $1,500/mo", "or 20-50% rev-share", 0.36, 0.54, True, "Daily short-form clips with collab posts"),
        ("Freelance SEO writers", "$1,000 - $3,000/mo", "After 60+ clicks/day", 0.48, 0.67, False, "Scale long-tail guides once search converts"),
        ("Paid ads test budget", "$3,000 - $6,000/mo", "$100 - $200/day min", 0.67, 0.80, False, "Meta, TikTok, or Google purchase events"),
        ("Paid ads scale", "$20,000 - $30,000/mo", "After ROAS is proven", 0.86, 1.00, False, "Weekly creative refresh across winning funnels"),
    ]
    x0, x1 = 340, 1130
    span = x1 - x0
    parts = []

    # Scale labels at top
    axis_marks = [
        (0.0, "$0"),
        (0.18, "$150"),
        (0.36, "$500"),
        (0.50, "$1K"),
        (0.67, "$3K"),
        (0.80, "$6K"),
        (1.0, "$30K/mo"),
    ]
    for pos, lbl in axis_marks:
        mx = x0 + pos * span
        anchor = "start" if pos == 0 else ("end" if pos == 1 else "middle")
        parts.append(f'<text x="{mx:.1f}" y="140" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}" text-anchor="{anchor}">{lbl}</text>')
        parts.append(f'<line x1="{mx:.1f}" y1="150" x2="{mx:.1f}" y2="532" stroke="{LINE}" stroke-width="1" stroke-dasharray="3 4"/>')

    start_y = 162
    row_h = 46
    for i, (name, price, sub, a, b, hi, note) in enumerate(tiers):
        y = start_y + i * row_h
        bx = x0 + a * span
        bw = max(24.0, (b - a) * span)
        fill = ACCENT if hi else FG
        stroke = f' stroke="{ACCENT_LINE}" stroke-width="1"' if hi else ""
        parts.append(f'<text x="60" y="{y + 15}" font-family="{FONT_SANS}" font-size="15" font-weight="600" fill="{FG}">{escape(name)}</text>')
        parts.append(f'<text x="60" y="{y + 33}" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_3}">{escape(note)}</text>')
        parts.append(f'<rect x="{bx:.1f}" y="{y + 4}" width="{bw:.1f}" height="24" rx="7" fill="{fill}"{stroke}/>')
        # Place price badge cleanly beside bar
        if b < 0.72:
            tx = bx + bw + 10
            parts.append(f'<text x="{tx:.1f}" y="{y + 20}" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="{FG}">{escape(price)}</text>')
            parts.append(f'<text x="{tx + len(price)*8.2 + 8:.1f}" y="{y + 20}" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_3}">{escape(sub)}</text>')
        else:
            tx = bx - 10
            parts.append(f'<text x="{tx:.1f}" y="{y + 20}" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="{FG}" text-anchor="end">{escape(price)} ({escape(sub)})</text>')

    return W, H, card_shell(
        W, H,
        "What marketing actually costs in 2026",
        "Real monthly cash ranges and minimum viable budgets from founder benchmarks",
        "\n  ".join(parts),
        "Start at $0 to validate hooks and conversion before spending $100+/day on paid creative testing."
    )


# ---------------------------------------------------------------------------
# 04: Speed vs. Compounding — 2D Channel Positioning Chart
# ---------------------------------------------------------------------------
def build_04_speed_vs_compounding():
    W, H = 1200, 620
    px0, py0, pw, ph = 110, 146, 990, 380
    parts = []

    # Plot surface
    parts.append(f'<rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="14" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
    # Midlines
    mx = px0 + pw / 2
    my = py0 + ph / 2
    parts.append(f'<line x1="{mx:.1f}" y1="{py0}" x2="{mx:.1f}" y2="{py0 + ph}" stroke="{LINE}" stroke-width="1" stroke-dasharray="4 4"/>')
    parts.append(f'<line x1="{px0}" y1="{my:.1f}" x2="{px0 + pw}" y2="{my:.1f}" stroke="{LINE}" stroke-width="1" stroke-dasharray="4 4"/>')

    # Quadrant labels
    parts.append(f'<text x="{px0 + 18}" y="{py0 + 26}" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}">SLOW START · HIGH COMPOUNDING</text>')
    parts.append(f'<text x="{px0 + pw - 18}" y="{py0 + 26}" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{ACCENT_LINE}" text-anchor="end">FAST SIGNAL · COMPOUNDS OVER TIME</text>')
    parts.append(f'<text x="{px0 + 18}" y="{py0 + ph - 14}" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}">HIGHER EFFORT · LINEAR SCALE</text>')
    parts.append(f'<text x="{px0 + pw - 18}" y="{py0 + ph - 14}" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}" text-anchor="end">FASTEST CASH · NEEDS ONGOING FUEL</text>')

    # Points: (name, sub, x_speed 0..1 [slow->fast], y_compound 0..1 [low->high], highlight, label_dx, label_dy)
    pts = [
        ("SEO & Free Tools", "3-6 mo · Evergreen traffic", 0.08, 0.88, True, 16, 4),
        ("YouTube Tutorials", "2-4 mo · High-trust search", 0.22, 0.70, False, 16, 4),
        ("App Store ASO", "1-3 mo · Intent downloads", 0.24, 0.48, False, 16, 4),
        ("GitHub + Open Source", "Launch wk · Star flywheel", 0.60, 0.88, False, -16, 4),
        ("X / Build in Public", "Weeks 1-4 · Peer & share graph", 0.73, 0.78, True, 16, 4),
        ("Reddit & Communities", "Days 1-7 · Direct buyer threads", 0.82, 0.58, True, -16, -4),
        ("Short-form Video / UGC", "Days 3-14 · Repeatable formats", 0.68, 0.43, False, -16, -2),
        ("Product Hunt / AppSumo", "Launch day · Spike + proof", 0.56, 0.18, False, -16, 4),
        ("Paid Ads (Meta / Google)", "24-72 hrs · Scales with spend", 0.92, 0.32, False, -16, -4),
        ("Cold Outreach (DM / Email)", "Day 1 · Instant feedback", 0.94, 0.10, False, -16, -2),
    ]

    for name, sub, xs, yc, hi, dx, dy in pts:
        cx = px0 + 48 + xs * (pw - 96)
        cy = py0 + ph - 44 - yc * (ph - 88)
        r = 10 if hi else 7.5
        fill = ACCENT if hi else FG
        stroke = ACCENT_LINE if hi else PAGE
        anchor = "start" if dx > 0 else "end"
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        parts.append(f'<text x="{cx + dx:.1f}" y="{cy + dy:.1f}" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG}" text-anchor="{anchor}">{escape(name)}</text>')
        parts.append(f'<text x="{cx + dx:.1f}" y="{cy + dy + 16:.1f}" font-family="{FONT_SANS}" font-size="12" fill="{FG_3}" text-anchor="{anchor}">{escape(sub)}</text>')

    # Axis captions
    parts.append(f'<text x="{px0 + pw/2:.1f}" y="{py0 + ph + 32}" font-family="{FONT_MONO}" font-size="12.5" fill="{FG_2}" text-anchor="middle">TIME TO FIRST PAYING CUSTOMER   (MONTHS  &#8594;  DAYS)</text>')
    parts.append(f'<text x="48" y="{py0 + ph/2:.1f}" font-family="{FONT_MONO}" font-size="12.5" fill="{FG_2}" text-anchor="middle" transform="rotate(-90 48 {py0 + ph/2:.1f})">12-MONTH COMPOUNDING</text>')

    return W, H, card_shell(
        W, H,
        "Speed vs. compounding across every channel",
        "Pair one right-side channel for fast revenue with one top-side channel for durable traffic",
        "\n  ".join(parts),
        "Fast channels validate your message in days; compounding channels lower CAC month over month."
    )


# ---------------------------------------------------------------------------
# 05: What You Can Achieve — Real Milestone Benchmarks
# ---------------------------------------------------------------------------
def build_05_achievable_outcomes():
    W, H = 1200, 560
    stages = [
        ("STAGE 01", "$0 -> $1K MRR", "Weeks 1 - 6", "$0 cash", "First 10-50 customers",
         ["Reddit intent replies (Leeddit: $1.2K MRR in 6 wks)", "Cold X DMs & waitlist (Bazzly)", "DIY TikTok/Reels launch clips (FitFolio)"], False),
        ("STAGE 02", "$1K -> $15K MRR", "Months 2 - 4", "$0 - $1K/mo", "Repeatable weekly engine",
         ["X diagrams + PH launch (Buildpad: $5.8K MRR)", "Free SEO utility tool (Pep IQ: $14K MRR)", "1-2 niche creators (State Shift: $15K/mo)"], True),
        ("STAGE 03", "$15K -> $50K MRR", "Months 4 - 12", "$1K - $6K/mo", "Two-channel scale",
         ["Zero-signup free tool + SEO (Soundboost: $38K MRR)", "TikTok VA + UGC scale (Stacker: $50K/mo)", "Purchase-optimized ads (Excel Exercises: $30K/mo)"], False),
        ("STAGE 04", "$50K+ MRR", "Month 12+", "$6K - $30K/mo", "Multi-channel flywheel",
         ["Meta/TikTok ads + creators (Wrestle AI: $117K/28d)", "50-creator UGC engine (Symmetry: $160K/mo)", "X + SEO + outbound + ads (Bustem: $600K MRR)"], False),
    ]

    parts = []
    card_w = 256
    gap = 18
    start_x = 60
    top_y = 140
    card_h = 338

    for i, (tag, rev, time_lbl, spend, goal, bullets, hi) in enumerate(stages):
        cx = start_x + i * (card_w + gap)
        bg = ACCENT_WASH if hi else PAGE
        border = ACCENT_LINE if hi else LINE
        parts.append(f'<rect x="{cx}" y="{top_y}" width="{card_w}" height="{card_h}" rx="16" fill="{bg}" stroke="{border}" stroke-width="1"/>')
        parts.append(f'<text x="{cx + 18}" y="{top_y + 28}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG_3}">{tag}</text>')
        parts.append(f'<text x="{cx + card_w - 18}" y="{top_y + 28}" font-family="{FONT_MONO}" font-size="11.5" fill="{FG_3}" text-anchor="end">{escape(time_lbl)}</text>')
        parts.append(f'<text x="{cx + 18}" y="{top_y + 66}" font-family="{FONT_SANS}" font-size="25" font-weight="600" letter-spacing="-0.02em" fill="{FG}">{escape(rev)}</text>')

        # Spend pill
        pill_fill = ACCENT if hi else SURFACE_2
        parts.append(f'<rect x="{cx + 18}" y="{top_y + 82}" width="{card_w - 36}" height="28" rx="8" fill="{pill_fill}"/>')
        parts.append(f'<text x="{cx + 28}" y="{top_y + 100}" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG}">Budget: {escape(spend)}</text>')

        parts.append(f'<text x="{cx + 18}" y="{top_y + 136}" font-family="{FONT_SANS}" font-size="13.5" font-weight="600" fill="{FG}">{escape(goal)}</text>')
        parts.append(f'<line x1="{cx + 18}" y1="{top_y + 148}" x2="{cx + card_w - 18}" y2="{top_y + 148}" stroke="{LINE}" stroke-width="1"/>')

        by = top_y + 174
        for b in bullets:
            # Wrap cleanly at ~30 chars
            words = b.split(" ")
            lines_out = []
            cur = ""
            for w in words:
                if len(cur) + len(w) + 1 <= 29:
                    cur = (cur + " " + w).strip()
                else:
                    lines_out.append(cur)
                    cur = w
            if cur:
                lines_out.append(cur)
            parts.append(f'<circle cx="{cx + 23}" cy="{by - 4}" r="2.5" fill="{FG}"/>')
            for li, ln in enumerate(lines_out[:2]):
                parts.append(f'<text x="{cx + 33}" y="{by + li * 16}" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_2}">{escape(ln)}</text>')
            by += 16 * len(lines_out[:2]) + 14

    return W, H, card_shell(
        W, H,
        "What you can actually achieve at each stage",
        "Documented revenue milestones, typical timelines, and cash budgets from real launches",
        "\n  ".join(parts),
        "Every stage builds on the previous one: validate organic demand first, then layer paid or creator scale."
    )


# ---------------------------------------------------------------------------
# 06: Two-Channel Stacks — How 77% Combine Channels
# ---------------------------------------------------------------------------
def build_06_two_channel_stacks():
    W, H = 1200, 580
    stacks = [
        ("01", "X / Build in Public", "SEO & Free Utility Tool",
         "Daily X demos spark immediate signups while a zero-signup free tool compounds Google traffic.",
         "Cost: $0 cash · Soundboost ($38K MRR), Postiz ($17K MRR)", True),
        ("02", "Short-form UGC Video", "Paid Ads (Meta / TikTok)",
         "Test 15-20 organic hooks weekly for $0; move only top winners into $100/day purchase ads.",
         "Cost: $200 - $6K/mo · Stacker ($50K/mo), Wrestle AI ($117K/28d)", False),
        ("03", "Reddit & Communities", "YouTube & SEO Guides",
         "Mine repeated customer questions in subreddits, then turn every thread into a guide or video.",
         "Cost: $0 - $300/mo · Pep IQ (590K clicks/yr), Mentiohunt", False),
        ("04", "Cold Outreach (DM)", "LinkedIn & Referrals",
         "Offer custom demos or extra trial days for calls; publish customer wins on LinkedIn for inbound.",
         "Cost: $0 - $150/mo · Bazzly ($40K MRR), Fastlane ($69K MRR)", False),
    ]

    parts = []
    start_y = 140
    row_h = 92

    # Column headers
    parts.append(f'<text x="108" y="130" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}">FAST-VELOCITY LEVER</text>')
    parts.append(f'<text x="364" y="130" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}">COMPOUNDING ENGINE</text>')
    parts.append(f'<text x="614" y="130" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}">HOW THEY REINFORCE EACH OTHER</text>')

    for i, (num, left, right, desc, meta, hi) in enumerate(stacks):
        y = start_y + i * row_h
        bg = ACCENT_WASH if hi else PAGE
        border = ACCENT_LINE if hi else LINE
        parts.append(f'<rect x="60" y="{y}" width="1080" height="78" rx="14" fill="{bg}" stroke="{border}" stroke-width="1"/>')
        parts.append(f'<text x="80" y="{y + 44}" font-family="{FONT_MONO}" font-size="13.5" font-weight="600" fill="{FG_3}">{num}</text>')

        # Left pill
        parts.append(f'<rect x="108" y="{y + 18}" width="212" height="42" rx="10" fill="{SURFACE if hi else SURFACE_2}"/>')
        parts.append(f'<text x="214" y="{y + 44}" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG}" text-anchor="middle">{escape(left)}</text>')

        # Plus connector
        parts.append(f'<circle cx="342" cy="{y + 39}" r="11" fill="{ACCENT if hi else FG}"/>')
        plus_fg = FG if hi else PAGE
        parts.append(f'<text x="342" y="{y + 44}" font-family="{FONT_MONO}" font-size="14" font-weight="600" fill="{plus_fg}" text-anchor="middle">+</text>')

        # Right pill
        parts.append(f'<rect x="364" y="{y + 18}" width="224" height="42" rx="10" fill="{SURFACE if hi else SURFACE_2}"/>')
        parts.append(f'<text x="476" y="{y + 44}" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG}" text-anchor="middle">{escape(right)}</text>')

        # Description + proof (fits inside x=614..1120 = 506px)
        cut = desc.rfind(" ", 0, 66)
        parts.append(f'<text x="614" y="{y + 28}" font-family="{FONT_SANS}" font-size="13.5" font-weight="500" fill="{FG}">{escape(desc[:cut])}</text>')
        parts.append(f'<text x="614" y="{y + 46}" font-family="{FONT_SANS}" font-size="13.5" font-weight="500" fill="{FG}">{escape(desc[cut+1:])}</text>')
        parts.append(f'<text x="614" y="{y + 66}" font-family="{FONT_MONO}" font-size="11.5" fill="{FG_3}">{escape(meta)}</text>')

    return W, H, card_shell(
        W, H,
        "How 77% of growing startups pair two channels",
        "Pick one fast channel for weekly feedback and one compounding engine that keeps paying off",
        "\n  ".join(parts),
        "Single-channel launches stall after launch week. Two complementary channels reinforce each other."
    )


# ---------------------------------------------------------------------------
# 07: X Algorithm Live Weights (Diverging Positive vs Negative)
# ---------------------------------------------------------------------------
def build_07_x_algorithm_weights():
    W, H = 1200, 620
    pos = [
        ("Share via copy link", 20.0, True),
        ("Reply to mutual follow", 20.0, True),
        ("Reply, quote, or DM share", 5.0, False),
        ("Follow author", 4.0, False),
        ("General share", 2.12, False),
        ("Repost", 1.0, False),
        ("Like", 0.71, False),
        ("Click dwell (continuous)", 0.385, False),
    ]
    neg = [
        ("Not dwelled (scroll past)", -0.02),
        ("Block author", -31.2),
        ("Not interested", -55.7),
        ("Mute author", -58.8),
        ("Report", -234.0),
    ]
    parts = []
    # Left column: Positive weights
    parts.append(f'<text x="60" y="142" font-family="{FONT_MONO}" font-size="12.5" font-weight="600" fill="{ACCENT_LINE}">POSITIVE SIGNALS (xai-org/x-algorithm)</text>')
    bar_x = 278
    max_w = 270
    for i, (label, val, hi) in enumerate(pos):
        y = 166 + i * 46
        bw = max(6.0, (val / 20.0) * max_w)
        fill = ACCENT if hi else FG
        stroke = f' stroke="{ACCENT_LINE}" stroke-width="0.9"' if hi else ""
        parts.append(f'<text x="60" y="{y + 19}" font-family="{FONT_SANS}" font-size="14.5" font-weight="500" fill="{FG}">{escape(label)}</text>')
        parts.append(f'<rect x="{bar_x}" y="{y + 3}" width="{max_w}" height="22" rx="6" fill="{SURFACE_3}"/>')
        parts.append(f'<rect x="{bar_x}" y="{y + 3}" width="{bw:.1f}" height="22" rx="6" fill="{fill}"{stroke}/>')
        parts.append(f'<text x="{bar_x + max_w + 12}" y="{y + 19}" font-family="{FONT_MONO}" font-size="13.5" font-weight="600" fill="{FG}">+{val}</text>')

    # Divider
    parts.append(f'<line x1="636" y1="132" x2="636" y2="530" stroke="{LINE}" stroke-width="1"/>')

    # Right column: Negative penalties + key rule box
    parts.append(f'<text x="670" y="142" font-family="{FONT_MONO}" font-size="12.5" font-weight="600" fill="{DANGER_TEXT}">NEGATIVE PENALTIES</text>')
    nbar_x = 875
    nmax_w = 190
    for i, (label, val) in enumerate(neg):
        y = 166 + i * 48
        bw = max(6.0, (abs(val) / 234.0) * nmax_w)
        parts.append(f'<text x="670" y="{y + 19}" font-family="{FONT_SANS}" font-size="14.5" font-weight="500" fill="{FG}">{escape(label)}</text>')
        parts.append(f'<rect x="{nbar_x}" y="{y + 3}" width="{nmax_w}" height="22" rx="6" fill="{DANGER_TINT}"/>')
        parts.append(f'<rect x="{nbar_x}" y="{y + 3}" width="{bw:.1f}" height="22" rx="6" fill="{DANGER}"/>')
        parts.append(f'<text x="{nbar_x + nmax_w + 12}" y="{y + 19}" font-family="{FONT_MONO}" font-size="13.5" font-weight="600" fill="{DANGER_TEXT}">{val}</text>')

    # Takeaway callout card on bottom right
    parts.append(f'<rect x="670" y="422" width="470" height="106" rx="14" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<text x="690" y="450" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG}">FROM scoring.rs</text>')
    parts.append(f'<text x="690" y="476" font-family="{FONT_SANS}" font-size="13.5" fill="{FG_2}">1. Copy-link shares (+20) beat likes (+0.71) by 28x.</text>')
    parts.append(f'<text x="690" y="497" font-family="{FONT_SANS}" font-size="13.5" fill="{FG_2}">2. Mutual-follow replies add a +15 boost (+20 total).</text>')
    parts.append(f'<text x="690" y="518" font-family="{FONT_SANS}" font-size="13.5" fill="{FG_2}">3. Engagement pods via direct links score 0 weight.</text>')

    return W, H, card_shell(
        W, H,
        "How X's open-source algorithm scores posts",
        "Weights from xai-org/x-algorithm (Dec 2026) multiply each action's predicted probability",
        "\n  ".join(parts),
        "Design posts people copy-link into Slack or Discord, and reply daily to peers who follow you back."
    )


# ---------------------------------------------------------------------------
# 08: X Post Formats — Empirical Outlier Multiples (1,209-Post Study)
# ---------------------------------------------------------------------------
def build_08_x_post_formats():
    W, H = 1200, 580
    formats = [
        ("System map / diagram", 4.87, "Architecture, workflow, or benchmark visual", True),
        ("Launch post + short demo", 2.62, "25-45s zoomed outcome in frame one", True),
        ("Reply-gate (real artifact)", 2.03, "Share a real repo, template, or dataset", False),
        ("Save-list / folder tree", 1.66, "1.84% bookmark rate — best weekly staple", False),
        ("Milestone timeline", 1.15, "Concrete metric + exact lesson learned", False),
        ("Contrarian one-liner", 0.99, "Hits median — rarely sparks shares", False),
        ("Bare engagement question", 0.80, "Underperforms median — avoid standalone", False),
    ]
    parts = []
    bar_x = 310
    max_w = 420
    # 1.0x reference line
    ref_x = bar_x + (1.0 / 5.2) * max_w
    parts.append(f'<line x1="{ref_x:.1f}" y1="138" x2="{ref_x:.1f}" y2="496" stroke="{LINE_STRONG}" stroke-width="1" stroke-dasharray="4 4"/>')
    parts.append(f'<text x="{ref_x:.1f}" y="130" font-family="{FONT_MONO}" font-size="11.5" fill="{FG_3}" text-anchor="middle">1.0x MEDIAN</text>')

    for i, (label, mult, note, hi) in enumerate(formats):
        y = 148 + i * 48
        bw = (mult / 5.2) * max_w
        fill = ACCENT if hi else (FG if mult >= 1.0 else LINE_STRONG)
        stroke = f' stroke="{ACCENT_LINE}" stroke-width="0.9"' if hi else ""
        parts.append(f'<text x="60" y="{y + 20}" font-family="{FONT_SANS}" font-size="15" font-weight="600" fill="{FG}">{escape(label)}</text>')
        parts.append(f'<rect x="{bar_x}" y="{y + 4}" width="{max_w}" height="24" rx="6" fill="{SURFACE_3}"/>')
        parts.append(f'<rect x="{bar_x}" y="{y + 4}" width="{bw:.1f}" height="24" rx="6" fill="{fill}"{stroke}/>')
        parts.append(f'<text x="{bar_x + max_w + 14}" y="{y + 21}" font-family="{FONT_MONO}" font-size="14" font-weight="600" fill="{FG}">{mult:.2f}x</text>')
        parts.append(f'<text x="805" y="{y + 20}" font-family="{FONT_SANS}" font-size="13.5" fill="{FG_2}">{escape(note)}</text>')

    # Bottom stat pills
    stats = [
        ("140-280 chars", "1.54% peak engagement"),
        (">280 chars", "+36% outlier reach"),
        ("Thursday", "25.6% of 10x outliers"),
        ("Bare # opener", "0% of 10x outliers"),
    ]
    sx = 60
    for k, v in stats:
        parts.append(f'<rect x="{sx}" y="486" width="258" height="32" rx="10" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
        parts.append(f'<text x="{sx + 12}" y="507" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG}">{escape(k)}</text>')
        parts.append(f'<text x="{sx + 246}" y="507" font-family="{FONT_SANS}" font-size="12" fill="{FG_3}" text-anchor="end">{escape(v)}</text>')
        sx += 274

    return W, H, card_shell(
        W, H,
        "Which X post formats earn outlier reach",
        "Median engagement multiple vs. each creator's baseline across 1,209 build-in-public posts",
        "\n  ".join(parts),
        "Only 3.6% of posts reach 10x median. Diagrams, short demos, and save-lists drive repeatable lift."
    )


# ---------------------------------------------------------------------------
# 09: Short-form Video to Paid Ads Funnel
# ---------------------------------------------------------------------------
def build_09_shortform_paid_engine():
    W, H = 1200, 480
    steps = [
        ("01", "Organic hook testing", "$0 cash", "Post 2-3 daily clips or slideshows on TikTok & Reels. Copy proven niche hooks & audio.", "Target: 1 winner >50K views", False),
        ("02", "VA or creator scale", "$200 - $1K/mo", "Hire a VA for slideshows or 1-8 niche creators via collab posts and rev-share.", "Target: 5-10 daily clips", True),
        ("03", "Purchase-event ads", "$100 - $200/day", "Move only top organic winners into Meta, TikTok, or Apple Search Ads optimized for purchases.", "Never optimize for clicks/views", False),
        ("04", "Creative refresh loop", "$10K - $30K/mo", "Spin 5-10 variations of winning angles weekly to outrun ad fatigue and hold ROAS.", "Outcome: $30K - $160K/mo", False),
    ]
    parts = []
    box_w = 248
    gap = 29
    start_x = 60
    top_y = 144
    box_h = 246

    for i, (num, title, cost, desc, metric, hi) in enumerate(steps):
        x = start_x + i * (box_w + gap)
        bg = ACCENT_WASH if hi else PAGE
        border = ACCENT_LINE if hi else LINE
        parts.append(f'<rect x="{x}" y="{top_y}" width="{box_w}" height="{box_h}" rx="16" fill="{bg}" stroke="{border}" stroke-width="1"/>')
        parts.append(f'<text x="{x + 18}" y="{top_y + 30}" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG_3}">STEP {num}</text>')
        parts.append(f'<rect x="{x + box_w - 138}" y="{top_y + 14}" width="122" height="24" rx="12" fill="{ACCENT if hi else SURFACE_2}"/>')
        parts.append(f'<text x="{x + box_w - 77}" y="{top_y + 30}" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{FG}" text-anchor="middle">{escape(cost)}</text>')
        parts.append(f'<text x="{x + 18}" y="{top_y + 68}" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="{FG}">{escape(title)}</text>')

        # Wrap desc cleanly
        words = desc.split(" ")
        lines_out, cur = [], ""
        for w in words:
            if len(cur) + len(w) + 1 <= 29:
                cur = (cur + " " + w).strip()
            else:
                lines_out.append(cur)
                cur = w
        if cur:
            lines_out.append(cur)
        for li, ln in enumerate(lines_out[:4]):
            parts.append(f'<text x="{x + 18}" y="{top_y + 102 + li * 20}" font-family="{FONT_SANS}" font-size="13.5" fill="{FG_2}">{escape(ln)}</text>')

        parts.append(f'<line x1="{x + 18}" y1="{top_y + box_h - 46}" x2="{x + box_w - 18}" y2="{top_y + box_h - 46}" stroke="{LINE}" stroke-width="1"/>')
        parts.append(f'<text x="{x + 18}" y="{top_y + box_h - 20}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG}">{escape(metric)}</text>')

        # Arrow connector to next box
        if i < len(steps) - 1:
            ax1 = x + box_w + 4
            ax2 = x + box_w + gap - 6
            ay = top_y + box_h / 2
            parts.append(f'<line x1="{ax1}" y1="{ay:.1f}" x2="{ax2}" y2="{ay:.1f}" stroke="{FG}" stroke-width="1.6"/>')
            parts.append(f'<polygon points="{ax2},{ay - 4:.1f} {ax2 + 6},{ay:.1f} {ax2},{ay + 4:.1f}" fill="{FG}"/>')

    return W, H, card_shell(
        W, H,
        "How short-form video feeds predictable paid ads",
        "The four-stage consumer & app growth engine used by Stacker, Wrestle AI, and GetEbook.ai",
        "\n  ".join(parts),
        "Organic clips pay for creative discovery so you never burn ad budget testing unproven angles."
    )


# ---------------------------------------------------------------------------
# 10: Reddit + Free Tool + SEO Flywheel
# ---------------------------------------------------------------------------
def build_10_seo_community_flywheel():
    W, H = 1200, 480
    stages = [
        ("01", "Mine buyer threads", "Reddit & forums", "Track repeated questions, complaints, and competitor threads. Set keyword alerts for buying intent.", "Leeddit: $1.2K MRR in 6 wks", False),
        ("02", "Ship a zero-signup tool", "Exact-match search", "Release one narrow utility (calculator, splitter, checker) with no login wall on an exact search URL.", "Soundboost: 3K -> 30K / mo", True),
        ("03", "Publish daily guides", "SEO & long-tail", "Use Search Console & Keyword Planner each morning to answer high-impression queries with clear guides.", "Pep IQ: 590K clicks / yr", False),
        ("04", "Capture YouTube & AI", "Evergreen discovery", "Helpful community answers and guides earn unpaid YouTube reviews, backlinks, and LLM citations.", "Ongoing CAC approaches $0/user", False),
    ]
    parts = []
    box_w = 248
    gap = 29
    start_x = 60
    top_y = 144
    box_h = 246

    for i, (num, title, sub, desc, proof, hi) in enumerate(stages):
        x = start_x + i * (box_w + gap)
        bg = ACCENT_WASH if hi else PAGE
        border = ACCENT_LINE if hi else LINE
        parts.append(f'<rect x="{x}" y="{top_y}" width="{box_w}" height="{box_h}" rx="16" fill="{bg}" stroke="{border}" stroke-width="1"/>')
        parts.append(f'<text x="{x + 18}" y="{top_y + 30}" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG_3}">LOOP {num}</text>')
        parts.append(f'<text x="{x + box_w - 18}" y="{top_y + 30}" font-family="{FONT_MONO}" font-size="11.5" fill="{FG_3}" text-anchor="end">{escape(sub)}</text>')
        parts.append(f'<text x="{x + 18}" y="{top_y + 68}" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="{FG}">{escape(title)}</text>')

        words = desc.split(" ")
        lines_out, cur = [], ""
        for w in words:
            if len(cur) + len(w) + 1 <= 29:
                cur = (cur + " " + w).strip()
            else:
                lines_out.append(cur)
                cur = w
        if cur:
            lines_out.append(cur)
        for li, ln in enumerate(lines_out[:4]):
            parts.append(f'<text x="{x + 18}" y="{top_y + 102 + li * 20}" font-family="{FONT_SANS}" font-size="13.5" fill="{FG_2}">{escape(ln)}</text>')

        parts.append(f'<line x1="{x + 18}" y1="{top_y + box_h - 46}" x2="{x + box_w - 18}" y2="{top_y + box_h - 46}" stroke="{LINE}" stroke-width="1"/>')
        parts.append(f'<text x="{x + 18}" y="{top_y + box_h - 20}" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{FG}">{escape(proof)}</text>')

        if i < len(stages) - 1:
            ax1 = x + box_w + 4
            ax2 = x + box_w + gap - 6
            ay = top_y + box_h / 2
            parts.append(f'<line x1="{ax1}" y1="{ay:.1f}" x2="{ax2}" y2="{ay:.1f}" stroke="{FG}" stroke-width="1.6"/>')
            parts.append(f'<polygon points="{ax2},{ay - 4:.1f} {ax2 + 6},{ay:.1f} {ax2},{ay + 4:.1f}" fill="{FG}"/>')

    return W, H, card_shell(
        W, H,
        "The Reddit, free tool, and SEO compounding loop",
        "Turn community questions into zero-signup utilities and evergreen search traffic",
        "\n  ".join(parts),
        "Works across SaaS, utilities, and open source: real user questions give you exact search keywords."
    )


# ---------------------------------------------------------------------------
# 11: Conversion Multipliers That Amplify Every Traffic Channel
# ---------------------------------------------------------------------------
def build_11_conversion_multipliers():
    W, H = 1200, 520
    cards = [
        ("10x", "Monthly signups", "3,000 -> 30,000 / mo", "Remove signup wall before first value", "Soundboost let visitors master a track before creating an account.", True),
        ("5x", "Trial conversion", "3% -> 15% convert", "Deliver aha moment in 3 screens", "PrayerLock showed a personalized stat inside the first 60 seconds.", False),
        ("1.9x", "Customer LTV", "$800 -> $1,500 LTV", "Fix onboarding & churn before scaling", "Bazzly cut churn from 20% to 12%, lifting revenue from $15K to $40K/mo.", False),
        ("7 days", "Free extension", "$69K MRR discovered", "Trade extra trial days for 15m calls", "Fastlane added an in-app Calendly button to learn what buyers actually wanted.", False),
    ]
    parts = []
    cw = 256
    gap = 18
    sx = 60
    ty = 144
    ch = 286

    for i, (hero, metric, delta, title, desc, hi) in enumerate(cards):
        x = sx + i * (cw + gap)
        bg = ACCENT_WASH if hi else PAGE
        border = ACCENT_LINE if hi else LINE
        parts.append(f'<rect x="{x}" y="{ty}" width="{cw}" height="{ch}" rx="16" fill="{bg}" stroke="{border}" stroke-width="1"/>')
        parts.append(f'<text x="{x + 20}" y="{ty + 62}" font-family="{FONT_SANS}" font-size="48" font-weight="600" letter-spacing="-0.03em" fill="{FG}">{escape(hero)}</text>')
        parts.append(f'<text x="{x + 20}" y="{ty + 88}" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG_3}">{escape(metric.upper())}</text>')
        parts.append(f'<rect x="{x + 20}" y="{ty + 102}" width="{cw - 40}" height="28" rx="8" fill="{ACCENT if hi else SURFACE_2}"/>')
        parts.append(f'<text x="{x + 30}" y="{ty + 120}" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG}">{escape(delta)}</text>')
        parts.append(f'<text x="{x + 20}" y="{ty + 162}" font-family="{FONT_SANS}" font-size="14.5" font-weight="600" fill="{FG}">{escape(title[:28])}</text>')
        if len(title) > 28:
            cut = title.rfind(" ", 0, 28)
            parts[-1] = f'<text x="{x + 20}" y="{ty + 158}" font-family="{FONT_SANS}" font-size="14.5" font-weight="600" fill="{FG}">{escape(title[:cut])}</text>'
            parts.append(f'<text x="{x + 20}" y="{ty + 176}" font-family="{FONT_SANS}" font-size="14.5" font-weight="600" fill="{FG}">{escape(title[cut+1:])}</text>')
            dy = ty + 202
        else:
            dy = ty + 188

        words = desc.split(" ")
        lines_out, cur = [], ""
        for w in words:
            if len(cur) + len(w) + 1 <= 30:
                cur = (cur + " " + w).strip()
            else:
                lines_out.append(cur)
                cur = w
        if cur:
            lines_out.append(cur)
        for li, ln in enumerate(lines_out[:3]):
            parts.append(f'<text x="{x + 20}" y="{dy + li * 18}" font-family="{FONT_SANS}" font-size="13" fill="{FG_2}">{escape(ln)}</text>')

    return W, H, card_shell(
        W, H,
        "Conversion tweaks that multiply every marketing channel",
        "18% of growing startups unlocked their biggest jump by fixing activation before buying more traffic",
        "\n  ".join(parts),
        "Doubling trial-to-paid conversion cuts your effective acquisition cost in half on every platform."
    )


# ---------------------------------------------------------------------------
# 12: How the Skill + Dataset Help You Market Faster
# ---------------------------------------------------------------------------
def build_12_skill_dataset_workflow():
    W, H = 1200, 540
    parts = []

    # Left Column: Inputs (3 stacked cards)
    inputs = [
        ("INPUT 01", "Your repo or product pitch", "Codebase, landing page, pricing & target buyer"),
        ("INPUT 02", "SKILL.md playbook", "Platform tactics, pricing bands & live X algorithm rules"),
        ("INPUT 03", "Structured dataset (JSON)", "Real founder cases, channel shares & outlier data"),
    ]
    for i, (tag, title, sub) in enumerate(inputs):
        y = 148 + i * 106
        parts.append(f'<rect x="60" y="{y}" width="310" height="88" rx="14" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
        parts.append(f'<text x="78" y="{y + 25}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG_3}">{tag}</text>')
        parts.append(f'<text x="78" y="{y + 50}" font-family="{FONT_SANS}" font-size="16" font-weight="600" fill="{FG}">{escape(title)}</text>')
        parts.append(f'<text x="78" y="{y + 72}" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_2}">{escape(sub)}</text>')
        # Connector line to center engine
        cy = y + 44
        parts.append(f'<line x1="370" y1="{cy}" x2="438" y2="296" stroke="{LINE_STRONG}" stroke-width="1.5"/>')

    # Center Engine Box (Lime accent highlight)
    parts.append(f'<rect x="442" y="196" width="246" height="200" rx="18" fill="{ACCENT_WASH}" stroke="{ACCENT_LINE}" stroke-width="1.5"/>')
    parts.append(f'<rect x="462" y="216" width="128" height="26" rx="13" fill="{ACCENT}"/>')
    parts.append(f'<text x="526" y="233" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG}" text-anchor="middle">YOUR AI AGENT</text>')
    parts.append(f'<text x="462" y="274" font-family="{FONT_SANS}" font-size="21" font-weight="600" fill="{FG}">Distribution</text>')
    parts.append(f'<text x="462" y="300" font-family="{FONT_SANS}" font-size="21" font-weight="600" fill="{FG}">copilot</text>')
    parts.append(f'<text x="462" y="334" font-family="{FONT_SANS}" font-size="13" fill="{FG_2}">Matches your product &amp;</text>')
    parts.append(f'<text x="462" y="353" font-family="{FONT_SANS}" font-size="13" fill="{FG_2}">budget to proven tactics</text>')
    parts.append(f'<text x="462" y="372" font-family="{FONT_SANS}" font-size="13" fill="{FG_2}">instead of generic advice.</text>')

    # Right Column: 4 Concrete Outputs
    outputs = [
        ("01", "2-channel stack + budget plan", "Picks 1 fast lever + 1 compounding channel with exact $/mo"),
        ("02", "Platform-specific tactics", "Reddit threads, free tool ideas, UGC hooks, or ad test setup"),
        ("03", "Scored X posts & scripts", "Audits drafts against xai-org weights & 4.87x format data"),
        ("04", "90-day execution calendar", "Weekly shipping tasks, conversion fixes & milestone targets"),
    ]
    for i, (num, title, sub) in enumerate(outputs):
        y = 138 + i * 82
        cy = y + 34
        parts.append(f'<line x1="688" y1="296" x2="752" y2="{cy}" stroke="{FG}" stroke-width="1.4"/>')
        parts.append(f'<circle cx="754" cy="{cy}" r="3.5" fill="{FG}"/>')
        parts.append(f'<rect x="764" y="{y}" width="376" height="68" rx="14" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
        parts.append(f'<text x="782" y="{y + 28}" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{ACCENT_LINE}">{num}</text>')
        parts.append(f'<text x="808" y="{y + 28}" font-family="{FONT_SANS}" font-size="15.5" font-weight="600" fill="{FG}">{escape(title)}</text>')
        parts.append(f'<text x="782" y="{y + 50}" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_2}">{escape(sub)}</text>')

    return W, H, card_shell(
        W, H,
        "How the open-source skill and dataset help you",
        "Drop SKILL.md and data/ into any coding agent to turn your repo into a concrete marketing plan",
        "\n  ".join(parts),
        "Works in Claude Code, Cursor, Codex, and Factory Droid — zero CLI required, fully grounded in real data."
    )




# ---------------------------------------------------------------------------
# 13: The Only 4 Ways Into Any Channel (Owned vs Rented x Slow vs Fast)
# ---------------------------------------------------------------------------
def build_13_four_ways_to_access():
    W, H = 1200, 580
    px0, py0, pw, ph = 110, 142, 990, 344
    mx = px0 + pw / 2
    my = py0 + ph / 2
    parts = []

    # Main 2x2 grid frame
    parts.append(f'<rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="16" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<line x1="{mx:.1f}" y1="{py0}" x2="{mx:.1f}" y2="{py0 + ph}" stroke="{LINE_STRONG}" stroke-width="1" stroke-dasharray="4 4"/>')
    parts.append(f'<line x1="{px0}" y1="{my:.1f}" x2="{px0 + pw}" y2="{my:.1f}" stroke="{LINE_STRONG}" stroke-width="1" stroke-dasharray="4 4"/>')

    # Axis labels
    parts.append(f'<text x="48" y="{py0 + ph/2:.1f}" font-family="{FONT_MONO}" font-size="12" fill="{FG_2}" text-anchor="middle" transform="rotate(-90 48 {py0 + ph/2:.1f})">RENTED   &#8594;   OWNED</text>')
    parts.append(f'<text x="{px0 + pw/2:.1f}" y="{py0 + ph + 30}" font-family="{FONT_MONO}" font-size="12" fill="{FG_2}" text-anchor="middle">SPEED OF ACCESS   (SLOW   &#8594;   FAST)</text>')

    # Top-Left: BUILD (Owned + Slow)
    parts.append(f'<rect x="{px0 + 24}" y="{py0 + 22}" width="446" height="128" rx="14" fill="{SURFACE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<text x="{px0 + 44}" y="{py0 + 50}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG_3}">OWNED · SLOW</text>')
    parts.append(f'<text x="{px0 + 44}" y="{py0 + 80}" font-family="{FONT_SANS}" font-size="22" font-weight="600" fill="{FG}">01  Build</text>')
    parts.append(f'<text x="{px0 + 44}" y="{py0 + 106}" font-family="{FONT_SANS}" font-size="14" fill="{FG_2}">SEO, free tools, YouTube, newsletter, X audience.</text>')
    parts.append(f'<text x="{px0 + 44}" y="{py0 + 128}" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}">Slow ramp, $0 cash, compounds forever.</text>')

    # Top-Right: ACQUIRE (Owned + Fast)
    parts.append(f'<rect x="{mx + 24:.1f}" y="{py0 + 22}" width="446" height="128" rx="14" fill="{SURFACE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<text x="{mx + 44:.1f}" y="{py0 + 50}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG_3}">OWNED · DAY ONE</text>')
    parts.append(f'<text x="{mx + 44:.1f}" y="{py0 + 80}" font-family="{FONT_SANS}" font-size="22" font-weight="600" fill="{FG}">04  Acquire</text>')
    parts.append(f'<text x="{mx + 44:.1f}" y="{py0 + 106}" font-family="{FONT_SANS}" font-size="14" fill="{FG_2}">Buy a newsletter, free tool, or niche community.</text>')
    parts.append(f'<text x="{mx + 44:.1f}" y="{py0 + 128}" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}">Instant ownership, requires capital.</text>')

    # Bottom-Left: THE TRAP (Rented + Slow)
    parts.append(f'<rect x="{px0 + 24}" y="{my + 22:.1f}" width="446" height="128" rx="14" fill="{DANGER_TINT}" stroke="{DANGER}" stroke-width="1" stroke-dasharray="5 4"/>')
    parts.append(f'<text x="{px0 + 44}" y="{my + 50:.1f}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{DANGER_TEXT}">THE TRAP · RENTED + SLOW</text>')
    parts.append(f'<text x="{px0 + 44}" y="{my + 80:.1f}" font-family="{FONT_SANS}" font-size="20" font-weight="600" fill="{DANGER_TEXT}">Followers you never capture</text>')
    parts.append(f'<text x="{px0 + 44}" y="{my + 106:.1f}" font-family="{FONT_SANS}" font-size="14" fill="{FG_2}">Posting daily without a bridge to email or product.</text>')
    parts.append(f'<text x="{px0 + 44}" y="{my + 128:.1f}" font-family="{FONT_MONO}" font-size="12" fill="{DANGER_TEXT}">One algorithm shift erases your reach.</text>')

    # Bottom-Right: PARTNER + PAY (Rented + Fast)
    parts.append(f'<rect x="{mx + 24:.1f}" y="{my + 22:.1f}" width="215" height="128" rx="14" fill="{ACCENT_WASH}" stroke="{ACCENT_LINE}" stroke-width="1.2"/>')
    parts.append(f'<text x="{mx + 40:.1f}" y="{my + 48:.1f}" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{ACCENT_LINE}">FASTEST FROM ZERO</text>')
    parts.append(f'<text x="{mx + 40:.1f}" y="{my + 76:.1f}" font-family="{FONT_SANS}" font-size="20" font-weight="600" fill="{FG}">02  Partner</text>')
    parts.append(f'<text x="{mx + 40:.1f}" y="{my + 102:.1f}" font-family="{FONT_SANS}" font-size="13" fill="{FG_2}">Go deep with 5-10</text>')
    parts.append(f'<text x="{mx + 40:.1f}" y="{my + 120:.1f}" font-family="{FONT_SANS}" font-size="13" fill="{FG_2}">niche creators/apps.</text>')

    parts.append(f'<rect x="{mx + 255:.1f}" y="{my + 22:.1f}" width="215" height="128" rx="14" fill="{SURFACE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<text x="{mx + 271:.1f}" y="{my + 48:.1f}" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{FG_3}">INSTANT · BUDGET</text>')
    parts.append(f'<text x="{mx + 271:.1f}" y="{my + 76:.1f}" font-family="{FONT_SANS}" font-size="20" font-weight="600" fill="{FG}">03  Pay</text>')
    parts.append(f'<text x="{mx + 271:.1f}" y="{my + 102:.1f}" font-family="{FONT_SANS}" font-size="13" fill="{FG_2}">Meta, Google, TikTok</text>')
    parts.append(f'<text x="{mx + 271:.1f}" y="{my + 120:.1f}" font-family="{FONT_SANS}" font-size="13" fill="{FG_2}">ads &amp; sponsorships.</text>')

    return W, H, card_shell(
        W, H,
        "There are only 4 ways into any distribution channel",
        "Every platform fits into Build, Partner, Pay, or Acquire — avoid the slow-and-rented trap",
        "\n  ".join(parts),
        "Partner Test: if you stopped emailing a creator tomorrow, would they still mention you? Adapted from @VibeMarketer_."
    )


# ---------------------------------------------------------------------------
# 14: Outlier Multiple Math & 100/0 -> 80/20 Split
# ---------------------------------------------------------------------------
def build_14_outlier_multiple_split():
    W, H = 1200, 560
    parts = []

    # Left Panel: Judge against own account (0.9x vs 100x)
    parts.append(f'<rect x="60" y="138" width="530" height="332" rx="16" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<text x="86" y="170" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG_3}">STEP 1 · JUDGE BY OUTLIER MULTIPLE</text>')
    parts.append(f'<text x="86" y="196" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="{FG}">Raw views lie. Multiples expose the format.</text>')

    # Sub-chart A: Big account 0.9x
    parts.append(f'<text x="86" y="238" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG_2}">Big account</text>')
    parts.append(f'<text x="275" y="238" font-family="{FONT_MONO}" font-size="15" font-weight="600" fill="{DANGER_TEXT}" text-anchor="end">0.9x  SKIP</text>')
    # Bars for Big account (baseline at y=380)
    parts.append(f'<rect x="100" y="264" width="68" height="116" rx="6" fill="{SURFACE_3}"/>')
    parts.append(f'<rect x="184" y="276" width="68" height="104" rx="6" fill="{FG_3}"/>')
    parts.append(f'<line x1="86" y1="380" x2="275" y2="380" stroke="{LINE_STRONG}" stroke-width="1"/>')
    parts.append(f'<text x="134" y="400" font-family="{FONT_MONO}" font-size="11.5" fill="{FG_3}" text-anchor="middle">Avg: 1M</text>')
    parts.append(f'<text x="218" y="400" font-family="{FONT_MONO}" font-size="11.5" fill="{FG_2}" text-anchor="middle">Post: 900K</text>')
    parts.append(f'<text x="86" y="432" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_3}">Audience carried it.</text>')
    parts.append(f'<text x="86" y="450" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_3}">Below their normal.</text>')

    # Divider inside left panel
    parts.append(f'<line x1="316" y1="224" x2="316" y2="448" stroke="{LINE}" stroke-width="1"/>')

    # Sub-chart B: Small account 100x
    parts.append(f'<text x="342" y="238" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG}">Small account</text>')
    parts.append(f'<text x="562" y="238" font-family="{FONT_MONO}" font-size="15" font-weight="600" fill="{ACCENT_LINE}" text-anchor="end">100x  COPY</text>')
    parts.append(f'<rect x="358" y="366" width="68" height="14" rx="4" fill="{SURFACE_3}"/>')
    parts.append(f'<rect x="444" y="256" width="68" height="124" rx="6" fill="{ACCENT}" stroke="{ACCENT_LINE}" stroke-width="1"/>')
    parts.append(f'<line x1="342" y1="380" x2="562" y2="380" stroke="{LINE_STRONG}" stroke-width="1"/>')
    parts.append(f'<text x="392" y="400" font-family="{FONT_MONO}" font-size="11.5" fill="{FG_3}" text-anchor="middle">Avg: 1K</text>')
    parts.append(f'<text x="478" y="400" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG}" text-anchor="middle">Post: 100K</text>')
    parts.append(f'<text x="342" y="432" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_2}">The format did the work.</text>')
    parts.append(f'<text x="342" y="450" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_2}">5x = test · 10x+ = adapt now.</text>')

    # Right Panel: 100/0 -> 80/20 split
    parts.append(f'<rect x="614" y="138" width="526" height="332" rx="16" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<text x="640" y="170" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG_3}">STEP 2 · WHAT TO POST</text>')
    parts.append(f'<text x="640" y="196" font-family="{FONT_SANS}" font-size="18" font-weight="600" fill="{FG}">Shift from 100/0 to 80/20 once you have data</text>')

    # Bar 1: Starting from zero
    parts.append(f'<text x="640" y="242" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG}">Starting from zero</text>')
    parts.append(f'<text x="1114" y="242" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="{ACCENT_LINE}" text-anchor="end">100% proven skeletons</text>')
    parts.append(f'<rect x="640" y="256" width="474" height="36" rx="9" fill="{ACCENT}" stroke="{ACCENT_LINE}" stroke-width="1"/>')
    parts.append(f'<text x="877" y="279" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="{FG}" text-anchor="middle">100% ADAPTED FROM 5x - 300x OUTLIER FORMATS</text>')

    # Bar 2: Once you have data
    parts.append(f'<text x="640" y="332" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG}">Once your posts give you data</text>')
    parts.append(f'<text x="1114" y="332" font-family="{FONT_MONO}" font-size="13" font-weight="600" fill="{FG_2}" text-anchor="end">80% proven / 20% bets</text>')
    parts.append(f'<rect x="640" y="346" width="376" height="36" rx="9" fill="{FG}"/>')
    parts.append(f'<text x="828" y="369" font-family="{FONT_MONO}" font-size="12.5" font-weight="600" fill="{PAGE}" text-anchor="middle">80% PROVEN FORMATS</text>')
    parts.append(f'<rect x="1022" y="346" width="92" height="36" rx="9" fill="{SURFACE_2}" stroke="{LINE_STRONG}" stroke-width="1"/>')
    parts.append(f'<text x="1068" y="369" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG}" text-anchor="middle">20% NEW</text>')

    # Rule footer inside right panel
    parts.append(f'<rect x="640" y="404" width="474" height="48" rx="10" fill="{SURFACE}"/>')
    parts.append(f'<text x="656" y="425" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{FG}">Copy the structure, hook rhythm, and pacing — never footage or words.</text>')
    parts.append(f'<text x="656" y="443" font-family="{FONT_MONO}" font-size="11.5" fill="{FG_3}">Scratch AI: 20K downloads in 30 days at $0 ad spend.</text>')

    return W, H, card_shell(
        W, H,
        "How to find viral formats before everyone copies them",
        "Apply the outlier multiple rule across TikTok, Reels, YouTube, and X instead of guessing from scratch",
        "\n  ".join(parts),
        "Pick 5 accounts (including small ones), log their 10-post median, and remake any 5x+ skeleton. Adapted from @jakecoppen."
    )


# ---------------------------------------------------------------------------
# 15: The Capture Bridge, Raw Proof, and X Cold Start Boost
# ---------------------------------------------------------------------------
def build_15_capture_bridge_and_proof():
    W, H = 1200, 580
    parts = []

    # Top Section: The Capture Bridge (Rented -> Free Resource -> Owned)
    parts.append(f'<text x="60" y="138" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG_3}">THE CAPTURE BRIDGE · NEVER PAY FOR THE SAME CUSTOMER TWICE</text>')

    # Rented column
    rented = ["X / Build in public", "TikTok & Reels", "YouTube & Search", "Paid Ads & Creators"]
    for i, lbl in enumerate(rented):
        y = 154 + i * 44
        parts.append(f'<rect x="60" y="{y}" width="236" height="34" rx="9" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
        parts.append(f'<text x="178" y="{y + 21}" font-family="{FONT_SANS}" font-size="13.5" font-weight="500" fill="{FG}" text-anchor="middle">{escape(lbl)}</text>')
        parts.append(f'<line x1="296" y1="{y + 17}" x2="394" y2="236" stroke="{LINE_STRONG}" stroke-width="1.3"/>')

    # Bridge center box
    parts.append(f'<rect x="398" y="174" width="320" height="124" rx="16" fill="{ACCENT_WASH}" stroke="{ACCENT_LINE}" stroke-width="1.5"/>')
    parts.append(f'<text x="558" y="202" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{ACCENT_LINE}" text-anchor="middle">THE STEP MOST FOUNDERS SKIP</text>')
    parts.append(f'<text x="558" y="234" font-family="{FONT_SANS}" font-size="22" font-weight="600" fill="{FG}" text-anchor="middle">Free resource bridge</text>')
    parts.append(f'<text x="558" y="260" font-family="{FONT_SANS}" font-size="13.5" fill="{FG_2}" text-anchor="middle">Free tool · template · dataset · checklist</text>')
    parts.append(f'<text x="558" y="282" font-family="{FONT_MONO}" font-size="11.5" fill="{FG_3}" text-anchor="middle">Linked from bio, pinned post &amp; reply CTA</text>')

    # Owned column
    owned = [
        ("Email list", "Reach buyers again at $0"),
        ("Community / Discord", "Peer proof & feedback"),
        ("Product account", "In-app sharing & viral loop"),
    ]
    for i, (lbl, sub) in enumerate(owned):
        y = 160 + i * 56
        cy = y + 22
        parts.append(f'<line x1="718" y1="236" x2="818" y2="{cy}" stroke="{FG}" stroke-width="1.4"/>')
        parts.append(f'<circle cx="820" cy="{cy}" r="3.5" fill="{FG}"/>')
        parts.append(f'<rect x="832" y="{y}" width="308" height="44" rx="11" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
        parts.append(f'<text x="850" y="{y + 20}" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG}">{escape(lbl)}</text>')
        parts.append(f'<text x="850" y="{y + 36}" font-family="{FONT_SANS}" font-size="12" fill="{FG_3}">{escape(sub)}</text>')

    # Bottom Section: Two side-by-side practical cards (Raw Proof vs Polished + X Cold Start Boost)
    # Bottom Left: Raw Proof
    parts.append(f'<rect x="60" y="346" width="526" height="154" rx="16" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<text x="84" y="376" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG_3}">TRUST RULE · STRANGERS GET THE HOOK, WARM BUYERS GET PROOF</text>')
    parts.append(f'<rect x="84" y="392" width="226" height="88" rx="10" fill="{DANGER_TINT}" stroke="{DANGER}" stroke-width="0.8"/>')
    parts.append(f'<text x="98" y="416" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{DANGER_TEXT}">LOOKS LIKE AN AD</text>')
    parts.append(f'<text x="98" y="440" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_2}">"Transformed our workflow!</text>')
    parts.append(f'<text x="98" y="458" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_2}">Highly recommend!" - 5 stars</text>')

    parts.append(f'<rect x="326" y="392" width="236" height="88" rx="10" fill="{ACCENT_WASH}" stroke="{ACCENT_LINE}" stroke-width="1"/>')
    parts.append(f'<text x="340" y="416" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{ACCENT_LINE}">LOOKS LIKE THE TRUTH</text>')
    parts.append(f'<text x="340" y="440" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{FG}">Raw DM screenshot: "dude this</text>')
    parts.append(f'<text x="340" y="458" font-family="{FONT_SANS}" font-size="12.5" font-weight="500" fill="{FG}">just saved me 3 hours"</text>')

    # Bottom Right: X Small Account Cold Start + 60/30/10 Funnel
    parts.append(f'<rect x="614" y="346" width="526" height="154" rx="16" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<text x="638" y="376" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG_3}">X COLD START BOOST &amp; CONTENT FUNNEL</text>')
    parts.append(f'<text x="638" y="408" font-family="{FONT_SANS}" font-size="14" font-weight="600" fill="{FG}">Small account lift (~Slot 15 in For You feed):</text>')
    parts.append(f'<text x="638" y="430" font-family="{FONT_MONO}" font-size="12" fill="{FG_2}">&lt;50K followers · &lt;200 views · &lt;2 hrs old  &#8594;  first 2 hrs matter</text>')
    parts.append(f'<rect x="638" y="448" width="290" height="28" rx="7" fill="{ACCENT}" stroke="{ACCENT_LINE}" stroke-width="0.8"/>')
    parts.append(f'<text x="783" y="466" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{FG}" text-anchor="middle">60-70% TOF (Reach)</text>')
    parts.append(f'<rect x="934" y="448" width="122" height="28" rx="7" fill="{FG}"/>')
    parts.append(f'<text x="995" y="466" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{PAGE}" text-anchor="middle">30% MOF</text>')
    parts.append(f'<rect x="1062" y="448" width="54" height="28" rx="7" fill="{SURFACE_3}"/>')
    parts.append(f'<text x="1089" y="466" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{FG}" text-anchor="middle">10%</text>')

    return W, H, card_shell(
        W, H,
        "Turn rented attention into trust and owned distribution",
        "Bridge every social platform into an owned list, replace claims with raw proof, and win your first 2 hours",
        "\n  ".join(parts),
        "Welcome email tip: ask 'What are you working on right now?' Sources: @VibeMarketer_, @ryangrowthh, xai-org/x-algorithm."
    )


# ---------------------------------------------------------------------------
# 16: The AI Marketing Operating System (Context + Dataset Skill + 53 Skills)
# ---------------------------------------------------------------------------
def build_16_ai_marketing_os():
    W, H = 1200, 560
    parts = []

    cols = [
        ("LAYER 01", "7-file business context", "What your AI must know first", [
            "product.md  (features & pricing)",
            "customers.md  (pain & objections)",
            "positioning.md  (category & ICP)",
            "market.md  (rivals & channels)",
            "brand.md  (voice & taste rules)",
            "metrics.md + experiments.md",
            "decisions.md  (why you say no)",
        ], False),
        ("LAYER 02", "Empirical decision layer", "This repo: SKILL.md + data/", [
            "All 9 platform playbooks & tactics",
            "Real 2026 cost bands ($0-$30K/mo)",
            "Speed vs compounding 2-channel match",
            "Conversion audit before ad spend",
            "Live xai-org/x-algorithm weights",
            "Outlier multiple & 100/0->80/20 math",
            "Documented founder MRR benchmarks",
        ], True),
        ("LAYER 03", "53 specialist skills", "coreyhaines31/marketingskills", [
            "SEO & AI search (seo-audit, ai-seo, aso)",
            "CRO (cro, signup, onboarding, paywalls)",
            "Copy & email (copywriting, cold-email)",
            "Paid & data (ads, ad-creative, analytics)",
            "Growth (free-tools, referrals, community)",
            "GTM (launch, pricing, competitors)",
            "Install: npx skills add coreyhaines31/...",
        ], False),
    ]

    cw = 342
    gap = 27
    sx = 60
    ty = 138
    ch = 276

    for i, (tag, title, sub, items, hi) in enumerate(cols):
        x = sx + i * (cw + gap)
        bg = ACCENT_WASH if hi else PAGE
        border = ACCENT_LINE if hi else LINE
        parts.append(f'<rect x="{x}" y="{ty}" width="{cw}" height="{ch}" rx="16" fill="{bg}" stroke="{border}" stroke-width="1.2"/>')
        parts.append(f'<text x="{x + 20}" y="{ty + 28}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{ACCENT_LINE if hi else FG_3}">{tag}</text>')
        parts.append(f'<text x="{x + 20}" y="{ty + 56}" font-family="{FONT_SANS}" font-size="20" font-weight="600" fill="{FG}">{escape(title)}</text>')
        parts.append(f'<text x="{x + 20}" y="{ty + 78}" font-family="{FONT_MONO}" font-size="12" fill="{FG_3}">{escape(sub)}</text>')
        parts.append(f'<line x1="{x + 20}" y1="{ty + 90}" x2="{x + cw - 20}" y2="{ty + 90}" stroke="{LINE}" stroke-width="1"/>')

        for li, item in enumerate(items):
            iy = ty + 114 + li * 23
            parts.append(f'<circle cx="{x + 25}" cy="{iy - 4}" r="2.2" fill="{FG}"/>')
            parts.append(f'<text x="{x + 36}" y="{iy}" font-family="{FONT_SANS}" font-size="12.5" fill="{FG_2}">{escape(item)}</text>')

        if i < 2:
            ax1 = x + cw + 4
            ax2 = x + cw + gap - 6
            ay = ty + ch / 2
            parts.append(f'<line x1="{ax1}" y1="{ay:.1f}" x2="{ax2}" y2="{ay:.1f}" stroke="{FG}" stroke-width="1.6"/>')
            parts.append(f'<polygon points="{ax2},{ay - 4:.1f} {ax2 + 6},{ay:.1f} {ax2},{ay + 4:.1f}" fill="{FG}"/>')

    # Bottom Weekly Loop bar
    parts.append(f'<rect x="60" y="432" width="1080" height="54" rx="14" fill="{PAGE}" stroke="{LINE}" stroke-width="1"/>')
    parts.append(f'<text x="82" y="464" font-family="{FONT_MONO}" font-size="12" font-weight="600" fill="{FG}">WEEKLY LOOP</text>')
    steps = ["Research", "Strategy", "Build assets", "Distribute", "Measure CAC/LTV", "Update context"]
    lx = 205
    for idx, st in enumerate(steps):
        w_box = 132 if len(st) > 11 else 118
        pill_bg = ACCENT if idx == 4 else SURFACE_2
        parts.append(f'<rect x="{lx}" y="444" width="{w_box}" height="30" rx="8" fill="{pill_bg}"/>')
        parts.append(f'<text x="{lx + w_box/2:.1f}" y="463" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{FG}" text-anchor="middle">{escape(st)}</text>')
        if idx < len(steps) - 1:
            parts.append(f'<text x="{lx + w_box + 12}" y="463" font-family="{FONT_MONO}" font-size="13" fill="{FG_3}" text-anchor="middle">&#8594;</text>')
        lx += w_box + 24

    return W, H, card_shell(
        W, H,
        "The complete AI marketing operating system",
        "Combine your 7-file context, our empirical dataset skill, and Corey Haines' 53 specialist marketing skills",
        "\n  ".join(parts),
        "Works in Claude Code, Cursor, Codex, and Factory Droid. Synthesizes @daki3crypto + coreyhaines31/marketingskills + this dataset."
    )


BUILDERS = [
    ("01-platform-adoption", build_01_platform_adoption),
    ("02-all-platforms", build_02_all_platforms),
    ("03-marketing-pricing", build_03_marketing_pricing),
    ("04-speed-vs-compounding", build_04_speed_vs_compounding),
    ("05-achievable-outcomes", build_05_achievable_outcomes),
    ("06-two-channel-stacks", build_06_two_channel_stacks),
    ("07-x-algorithm-weights", build_07_x_algorithm_weights),
    ("08-x-post-formats", build_08_x_post_formats),
    ("09-shortform-paid-engine", build_09_shortform_paid_engine),
    ("10-seo-community-flywheel", build_10_seo_community_flywheel),
    ("11-conversion-multipliers", build_11_conversion_multipliers),
    ("12-skill-dataset-workflow", build_12_skill_dataset_workflow),
    ("13-four-ways-to-access", build_13_four_ways_to_access),
    ("14-outlier-multiple-split", build_14_outlier_multiple_split),
    ("15-capture-bridge-and-proof", build_15_capture_bridge_and_proof),
    ("16-ai-marketing-os", build_16_ai_marketing_os),
]


def main():
    # Clean old SVG and PNG outputs first so no stale files remain
    for folder in (SVG_DIR, PUBLIC_SVG_DIR, PNG_DIR):
        for f in folder.glob("*"):
            if f.is_file():
                f.unlink()

    for name, fn in BUILDERS:
        w, h, svg_str = fn()
        svg_path = write_svg(name, svg_str)
        png_path = PNG_DIR / f"{name}.png"
        render_png(svg_path, png_path, w, h)
        print(f"OK {name}: SVG {svg_path.stat().st_size:,} B | PNG {png_path.stat().st_size:,} B ({w}x{h})")


if __name__ == "__main__":
    main()

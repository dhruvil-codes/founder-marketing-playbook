import base64
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(r"E:\hackathons\founder-marketing-playbook")
SVG_DIR = ROOT / "svg"
PUBLIC_SVG_DIR = ROOT / "public" / "svg"
PNG_DIR = ROOT / "charts"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

FONT_SANS = "'Geist', ui-sans-serif, system-ui, -apple-system, 'Segoe UI', sans-serif"
FONT_MONO = "'Geist Mono', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

GEIST_B64 = base64.b64encode((ROOT / "scripts" / "fonts" / "geist-latin.woff2").read_bytes()).decode("ascii")
GEIST_MONO_B64 = base64.b64encode((ROOT / "scripts" / "fonts" / "geist-mono-latin.woff2").read_bytes()).decode("ascii")

FONT_CSS = (
    f"@font-face {{ font-family: 'Geist'; font-style: normal; font-weight: 100 900; font-display: block; src: url(data:font/woff2;base64,{GEIST_B64}) format('woff2'); }}\n"
    f"@font-face {{ font-family: 'Geist Mono'; font-style: normal; font-weight: 100 900; font-display: block; src: url(data:font/woff2;base64,{GEIST_MONO_B64}) format('woff2'); }}"
)

# Exact 5:2 X Articles cover aspect ratio (rendered at 2x = 2000 x 800 px)
W, H = 1000, 400


def selection_box(x: float, y: float, w: float, h: float, rotate_deg: float = 0.0) -> str:
    cx, cy = x + w / 2, y + h / 2
    hs = 7.5
    half = hs / 2
    corners = [
        (x - half, y - half),
        (x + w - half, y - half),
        (x - half, y + h - half),
        (x + w - half, y + h - half),
    ]
    handles = "\n".join(
        f'    <rect x="{hx:.1f}" y="{hy:.1f}" width="{hs:.1f}" height="{hs:.1f}" fill="#FFFFFF" stroke="#0D99FF" stroke-width="1.8"/>'
        for hx, hy in corners
    )
    tf = f' transform="rotate({rotate_deg} {cx:.1f} {cy:.1f})"' if rotate_deg else ""
    return f"""  <g{tf}>
    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="#0D99FF" stroke-width="1.8"/>
{handles}
  </g>"""


def cursor_pill(
    tip_x: float,
    tip_y: float,
    color: str,
    label: str,
    pill_dx: float,
    pill_dy: float,
    pill_w: float,
    arrow_rot: float = 0.0,
) -> str:
    arrow_path = "M 0 0 L 21 8.5 L 12.5 12.5 L 8.5 21 Z"
    pill_x = tip_x + pill_dx
    pill_y = tip_y + pill_dy
    pill_h = 32
    return f"""  <g filter="url(#cursorShadow)">
    <g transform="translate({tip_x:.1f} {tip_y:.1f}) rotate({arrow_rot})">
      <path d="{arrow_path}" fill="{color}" stroke="#FFFFFF" stroke-width="2.4" stroke-linejoin="round"/>
    </g>
    <rect x="{pill_x:.1f}" y="{pill_y:.1f}" width="{pill_w:.1f}" height="{pill_h}" rx="7" fill="{color}"/>
    <text x="{pill_x + pill_w / 2:.1f}" y="{pill_y + 21.5:.1f}" text-anchor="middle" font-family="{FONT_SANS}" font-size="15.5" font-weight="600" letter-spacing="-0.01em" fill="#FFFFFF">{label}</text>
  </g>"""


# Official context.dev logo mark (viewBox 0 0 772.32 531.2)
CONTEXT_LOGO_GROUP = """  <g transform="translate(794 344) scale(0.042)">
    <path fill="#2563EB" fill-rule="evenodd" d="M287.56,0H745.26A27.06,27.06,0,0,1,772.32,27.06V484.77A27.06,27.06,0,0,1,745.26,511.83H284.51A24.01,24.01,0,0,1,260.5,487.82V27.06A27.06,27.06,0,0,1,287.56,0ZM260.5,358.28a153.55,153.55,0,1,0,307.1,0a153.55,153.55,0,1,0,-307.1,0Z"/>
    <circle cx="153.55" cy="377.64" r="153.55" fill="#2563EB"/>
  </g>"""

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="How to get customers? 100+ founder stories by @bydhruvil with context.dev">
  <defs>
    <style>
      {FONT_CSS}
    </style>
    <filter id="cursorShadow" x="-25%" y="-25%" width="160%" height="160%">
      <feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000000" flood-opacity="0.14"/>
    </filter>
    <filter id="stickerShadow" x="-25%" y="-35%" width="150%" height="180%">
      <feDropShadow dx="0" dy="5" stdDeviation="7" flood-color="#0F0F0D" flood-opacity="0.14"/>
    </filter>
  </defs>

  <!-- Crisp pure white 5:2 canvas -->
  <rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>

  <!-- Die-cut sticker: 100+ founder stories (snug near the headline, safely inside 5:2) -->
  <g transform="translate(514 98) rotate(-2.8)" filter="url(#stickerShadow)">
    <rect x="-5" y="-5" width="236" height="54" rx="27" fill="#FFFFFF"/>
    <rect x="0" y="0" width="226" height="44" rx="22" fill="#E4F222" stroke="#0F0F0D" stroke-width="2"/>
    <circle cx="22" cy="22" r="4.2" fill="#0F0F0D"/>
    <text x="122" y="28" text-anchor="middle" font-family="{FONT_SANS}" font-size="18" font-weight="600" letter-spacing="-0.02em" fill="#0F0F0D">100+ founder stories</text>
  </g>

  <!-- Main headline in crisp Geist Semibold -->
  <text x="500" y="216" text-anchor="middle" font-family="{FONT_SANS}" font-size="70" font-weight="600" letter-spacing="-0.036em" fill="#0A0A0A">How to get customers?</text>

  <!-- Figma selection boxes cleanly framing "to" and "s?" -->
{selection_box(288, 150, 76, 84, rotate_deg=-5.0)}
{selection_box(792, 144, 80, 96, rotate_deg=0)}

  <!-- Figma multiplayer cursors: X (purple), r/SaaS (pink), YC (YC orange) -->
{cursor_pill(358, 114, "#8B3DFF", "X", 21, 15, 44, arrow_rot=-8)}
{cursor_pill(490, 242, "#FF2E93", "r/SaaS", 22, 18, 82, arrow_rot=-12)}
{cursor_pill(854, 160, "#F26522", "YC", 20, 18, 56, arrow_rot=-15)}

  <!-- Bottom-left handle (inside 5:2 safe zone) -->
  <text x="42" y="364" font-family="{FONT_MONO}" font-size="17.5" font-weight="500" letter-spacing="-0.01em" fill="#27272A">@bydhruvil</text>

  <!-- Bottom-right official context.dev logo + wordmark (inside 5:2 safe zone) -->
{CONTEXT_LOGO_GROUP}
  <text x="838" y="364" font-family="{FONT_SANS}" font-size="21" font-weight="600" letter-spacing="-0.025em" fill="#0A0A0A">context.dev</text>
</svg>
"""

ET.fromstring(svg)
svg_path = SVG_DIR / "cover-how-to-get-customers-5x2.svg"
svg_path.write_text(svg.strip() + "\n", encoding="utf-8")
shutil.copy2(svg_path, PUBLIC_SVG_DIR / "cover-how-to-get-customers-5x2.svg")

png_path = PNG_DIR / "cover-how-to-get-customers-5x2.png"
html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  {FONT_CSS}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #FFFFFF; font-family: {FONT_SANS}; }}
  svg {{ display: block; width: {W}px; height: {H}px; }}
</style>
</head>
<body>{svg}</body>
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
            "--no-sandbox",
            f"--window-size={W},{H}",
            "--force-device-scale-factor=2",
            "--virtual-time-budget=2500",
            f"--screenshot={png_path}",
            f"file:///{tmp.replace(chr(92), '/')}",
        ],
        check=True,
        capture_output=True,
    )
finally:
    Path(tmp).unlink(missing_ok=True)

print(f"Generated {svg_path} and {png_path} ({png_path.stat().st_size} bytes)")

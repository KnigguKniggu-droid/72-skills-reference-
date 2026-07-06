"""
viz/build.py - Generate visualization assets for 72-skills-reference README.

Outputs (to viz/):
  - hero_animation.gif      : character-by-character hero reveal animation
  - catalog_fadein.gif     : staggered card fade-in for the catalog grid
  - categories.png         : horizontal bar chart of 72 skills by category
  - sources.png            : top GitHub source repositories distributing skills
  - grid_layout.png        : full 72-skill grid mockup
  - ascii_diagram.png      : ASCII-style architecture diagram of the catalog

Usage:
  python viz/build.py
"""

import os
import re
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

# ----------------------------------------------------------------------------
# PALETTE (matches skills_reference.html --accent-dawn and the CRT theme)
# ----------------------------------------------------------------------------
BG_TACTICAL = "#0A0A0A"
BG_SURFACE = "#0F0F0F"
TEXT_PHOSPHOR = "#EAEAEA"
TEXT_SECONDARY = "#999999"
TEXT_MUTED = "#555555"
ACCENT_DAWN = "#5B9BD5"
BORDER_SUBTLE = "#1F1F1F"

# RGB conversions (PIL needs tuples, not hex strings)
def _h2r(hx):
    return tuple(int(hx[i:i+2], 16) for i in (1, 3, 5))

BG_T_R = _h2r(BG_TACTICAL)
BG_S_R = _h2r(BG_SURFACE)
TX_P_R = _h2r(TEXT_PHOSPHOR)
TX_S_R = _h2r(TEXT_SECONDARY)
TX_M_R = _h2r(TEXT_MUTED)
AC_D_R = _h2r(ACCENT_DAWN)
BD_S_R = _h2r(BORDER_SUBTLE)

CAT_NAMES = {"d": "DESIGN", "s": "SYSTEM", "u": "UTILITY", "v": "DEV", "c": "COMM"}
CAT_COLORS = {
    "d": "#5B9BD5",   # dawn blue - DESIGN
    "s": "#7AB87A",   # phosphor green - SYSTEM
    "u": "#C9A55B",   # amber - UTILITY
    "v": "#B57BD5",   # violet - DEV
    "c": "#D57B7B",   # rose - COMM
}
CAT_RGB = {k: _h2r(v) for k, v in CAT_COLORS.items()}

OUT_DIR = os.path.dirname(os.path.abspath(__file__))


# ----------------------------------------------------------------------------
# TOKENIZER-BASED PARSER for the JS S=[] array
# ----------------------------------------------------------------------------
def _extract_array_text(html_text):
    s_start = html_text.index("const S=[")
    s_end = html_text.index("];", s_start)
    return html_text[s_start + len("const S=["):s_end]


def _find_top_level_entries(array_text):
    """Walk the JS array, tracking string state and brace/bracket depth.
    Yield each top-level {...} entry text."""
    entries, start = [], None
    depth_brace = depth_bracket = 0
    in_string, esc = False, False
    for i, ch in enumerate(array_text):
        if esc:
            esc = False
            continue
        if in_string:
            if ch == "\\":
                esc = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
        elif ch == "{":
            if depth_brace == 0:
                start = i
            depth_brace += 1
        elif ch == "}":
            depth_brace -= 1
            if depth_brace == 0 and start is not None:
                entries.append(array_text[start:i + 1])
                start = None
        elif ch == "[":
            depth_bracket += 1
        elif ch == "]":
            depth_bracket -= 1
    return entries


def _unescape(s):
    return s.encode("utf-8").decode("unicode_escape")


def _extract_g_field(entry):
    """g has format `g:G+"owner/repo"` (concatenation) or `g:""` (built-in)."""
    m = re.search(r'\bg:G\+"((?:[^"\\]|\\.)*)"', entry, re.DOTALL)
    if m:
        return 'https://github.com/' + _unescape(m.group(1))
    return ""


def _extract_str_field(entry, key):
    m = re.search(rf'\b{re.escape(key)}:"((?:[^"\\]|\\.)*)"', entry, re.DOTALL)
    if not m:
        return ""
    return _unescape(m.group(1))


def _extract_bool_field(entry, key):
    m = re.search(rf'\b{re.escape(key)}:([01])', entry)
    return (m.group(1) == "1") if m else False


def _extract_tags_field(entry):
    pos = entry.rfind("t:")
    if pos < 0:
        return []
    # Find matching [ ... ] tracking strings
    i = pos + 2
    while i < len(entry) and entry[i].isspace():
        i += 1
    if i >= len(entry) or entry[i] != "[":
        return []
    start = i
    depth = 0
    in_str, esc = False, False
    for j in range(i, len(entry)):
        if esc:
            esc = False
            continue
        if in_str:
            if entry[j] == "\\":
                esc = True
            elif entry[j] == '"':
                in_str = False
            continue
        if entry[j] == '"':
            in_str = True
        elif entry[j] == "[":
            depth += 1
        elif entry[j] == "]":
            depth -= 1
            if depth == 0:
                inner = entry[start + 1:j]
                return re.findall(r'"([^"]*)"', inner)
    return []


def parse_skills(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        text = f.read()
    array_text = _extract_array_text(text)
    entries = _find_top_level_entries(array_text)
    skills = []
    for entry in entries:
        if 'n:"' not in entry:
            continue
        skill = {
            "n": _extract_str_field(entry, "n"),
            "g": _extract_g_field(entry),
            "c": _extract_str_field(entry, "c") or "d",
            "p": _extract_bool_field(entry, "p"),
            "d": _extract_str_field(entry, "d"),
            "cmd": _extract_str_field(entry, "cmd"),
            "pr": _extract_str_field(entry, "pr"),
            "t": _extract_tags_field(entry),
        }
        if skill["n"]:
            skills.append(skill)
    return skills


# ----------------------------------------------------------------------------
# HERO ANIMATION GIF - character-by-character reveal
# ----------------------------------------------------------------------------
def build_hero_gif(_skills):
    w, h = 1200, 460
    hero_lines = ["Tactical Design", "Systems Orchestrate", "& Deploy"]
    secondary = "Every formation links to its exact GitHub repository with a ready-to-paste install command. No placeholders. Works in PowerShell, Bash, CMD."

    try:
        font_big = ImageFont.truetype("arialbd.ttf", 52)
        font_small = ImageFont.truetype("arial.ttf", 18)
        font_tag = ImageFont.truetype("arialbd.ttf", 22)
    except Exception:
        font_big = ImageFont.load_default()
        font_small = ImageFont.load_default()
        font_tag = ImageFont.load_default()

    full = " ".join(hero_lines)
    total = len(full)
    frames = []

    for _ in range(8):
        frames.append(Image.new("RGB", (w, h), BG_TACTICAL))

    # Pre-compute line starts/ends
    line_starts, line_ends = [], []
    cursor = 0
    for line in hero_lines:
        line_starts.append(cursor)
        cursor += len(line) + 1
        line_ends.append(cursor - 1)

    for progress in range(total + 1):
        img = Image.new("RGB", (w, h), BG_TACTICAL)
        draw = ImageDraw.Draw(img)

        for gx in range(0, w, 80):
            draw.line([(gx, 0), (gx, h)], fill=(30, 30, 30), width=1)
        for gy in range(0, h, 80):
            draw.line([(0, gy), (w, gy)], fill=(30, 30, 30), width=1)

        draw.text((60, 35), "[ SKILL CATALOG ] /// REV 4.1", font=font_tag, fill=AC_D_R)

        offset_y = 130
        line_h = 60
        for idx, line in enumerate(hero_lines):
            visible = max(0, min(len(line), progress - line_starts[idx]))
            if visible > 0:
                draw.text((60, offset_y + idx * line_h),
                          line[:visible], font=font_big, fill=TX_P_R)

        # Decorative accent block to the right of line 1
        draw.rectangle([700, 220, 770, 250], fill=AC_D_R)

        # Bottom secondary
        draw.text((60, 380), secondary, font=font_small, fill=TX_M_R)
        frames.append(img)

    last = frames[-1]
    for _ in range(35):
        frames.append(last.copy())

    out = os.path.join(OUT_DIR, "hero_animation.gif")
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=80, loop=0, optimize=True)
    return out


# ----------------------------------------------------------------------------
# CATALOG FADE-IN GIF - staggered card animation
# ----------------------------------------------------------------------------
def build_catalog_fadein_gif(skills):
    w, h = 1200, 800
    cols = 3
    rows = 4
    card_w = 350
    card_h = 165
    margin = 12
    sample = skills[:cols * rows]

    try:
        font_name = ImageFont.truetype("arialbd.ttf", 17)
        font_cat = ImageFont.truetype("arial.ttf", 11)
        font_desc = ImageFont.truetype("arial.ttf", 10)
        font_tag = ImageFont.truetype("arial.ttf", 10)
        font_h = ImageFont.truetype("arialbd.ttf", 22)
    except Exception:
        font_name = ImageFont.load_default()
        font_cat = ImageFont.load_default()
        font_desc = ImageFont.load_default()
        font_tag = ImageFont.load_default()
        font_h = ImageFont.load_default()

    steps = 6
    settle = 35
    frames = []

    for frame_idx in range(len(sample) * steps + settle):
        img = Image.new("RGB", (w, h), BG_TACTICAL)
        draw = ImageDraw.Draw(img)

        for gx in range(0, w, 80):
            draw.line([(gx, 0), (gx, h)], fill=(30, 30, 30), width=1)
        for gy in range(0, h, 80):
            draw.line([(0, gy), (w, gy)], fill=(30, 30, 30), width=1)

        draw.text((40, 20), "[ SKILL CATALOG ] /// REV 4.1", font=font_h, fill=AC_D_R)
        draw.text((40, 55),
                  f"// {len(skills)} SKILLS  |  card stagger animation",
                  font=font_tag, fill=TX_M_R)

        for i, s in enumerate(sample):
            col = i % cols
            row = i // cols
            x = 40 + col * (card_w + margin)
            y = 100 + row * (card_h + margin)

            prog = min(1.0, max(0.0, (frame_idx - i * steps) / float(steps)))
            if prog <= 0:
                continue
            slide = int((1 - prog) * 28)
            cy = y + slide

            cat_rgb = CAT_RGB.get(s["c"], AC_D_R)

            # Outer border
            draw.rectangle([x, cy, x + card_w, cy + card_h],
                           outline=TX_P_R, width=1, fill=BG_S_R)
            # Accent left bar
            draw.rectangle([x + 14, cy + 14, x + 16, cy + 28], fill=cat_rgb)

            # Name
            draw.text((x + 24, cy + 14), s["n"], font=font_name, fill=TX_P_R)
            # Category badge
            cat_label = CAT_NAMES.get(s["c"], "CORE")
            draw.rectangle([x + 24, cy + 40, x + 24 + len(cat_label) * 6 + 12, cy + 40 + 16],
                           outline=TX_M_R, width=1, fill=BG_TACTICAL)
            draw.text((x + 28, cy + 42), cat_label, font=font_cat, fill=TX_M_R)
            # Description
            d_text = s["d"][:60] + ("..." if len(s["d"]) > 60 else "")
            draw.text((x + 24, cy + 64), d_text, font=font_desc, fill=TX_S_R)
            # Install cmd row
            cmd_text = "$ " + s["cmd"][:48] + ("..." if len(s["cmd"]) > 48 else "")
            draw.text((x + 24, cy + card_h - 38), cmd_text, font=font_tag, fill=AC_D_R)
            draw.text((x + card_w - 56, cy + card_h - 38), "COPY", font=font_tag, fill=TX_M_R)

        frames.append(img)

    out = os.path.join(OUT_DIR, "catalog_fadein.gif")
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=80, loop=0, optimize=True)
    return out


# ----------------------------------------------------------------------------
# CATEGORIES BAR CHART
# ----------------------------------------------------------------------------
def build_categories_chart(skills):
    counts = Counter([s["c"] for s in skills])
    labels = [CAT_NAMES.get(c, c) for c in ["d", "s", "u", "v", "c"]]
    values = [counts.get(c, 0) for c in ["d", "s", "u", "v", "c"]]
    colors_list = [CAT_COLORS[c] for c in ["d", "s", "u", "v", "c"]]

    fig, ax = plt.subplots(figsize=(11, 5.2), dpi=140)
    fig.patch.set_facecolor(BG_TACTICAL)
    ax.set_facecolor(BG_TACTICAL)

    bars = ax.barh(labels, values, color=colors_list, edgecolor=TEXT_PHOSPHOR, linewidth=1.0)

    for bar, value in zip(bars, values):
        ax.text(value + 1.0, bar.get_y() + bar.get_height() / 2,
                f"{value}", va="center", ha="left",
                color=TEXT_PHOSPHOR, fontsize=13, fontweight="bold")

    ax.set_xlim(0, max(values) * 1.22)
    ax.set_title("72 SKILLS  |  DISTRIBUTION BY CATEGORY",
                 color=TEXT_PHOSPHOR, fontsize=15, fontweight="bold",
                 loc="left", pad=18)
    ax.set_xlabel("Count", color=TEXT_MUTED, fontsize=10)
    ax.tick_params(colors=TEXT_MUTED, labelsize=11)
    for spine in ax.spines.values():
        spine.set_color(BORDER_SUBTLE)
    ax.invert_yaxis()
    ax.grid(axis="x", color=BORDER_SUBTLE, linewidth=0.6, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)

    fig.text(0.02, 0.01,
             "Pre-loaded: 10  |  Design: 19  |  System: 4  |  "
             "Utility: 13  |  Dev: 12  |  Comm: 4",
             color=TEXT_MUTED, fontsize=9, family="monospace")

    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = os.path.join(OUT_DIR, "categories.png")
    plt.savefig(out, dpi=140, facecolor=BG_TACTICAL)
    plt.close(fig)
    return out


# ----------------------------------------------------------------------------
# SOURCES CHART
# ----------------------------------------------------------------------------
def build_sources_chart(skills):
    src_counter = Counter()
    for s in skills:
        if s["g"]:
            parts = s["g"].rstrip("/").split("/")
            if len(parts) >= 2:
                src = parts[-2] + "/" + parts[-1]
                src_counter[src] += 1

    top = src_counter.most_common(10)
    labels = [src for src, _ in top]
    values = [cnt for _, cnt in top]

    fig, ax = plt.subplots(figsize=(11, 6), dpi=140)
    fig.patch.set_facecolor(BG_TACTICAL)
    ax.set_facecolor(BG_TACTICAL)

    bars = ax.barh(labels, values, color=ACCENT_DAWN, edgecolor=TEXT_PHOSPHOR, linewidth=0.8)

    for bar, value in zip(bars, values):
        ax.text(value + 0.2, bar.get_y() + bar.get_height() / 2,
                f"{value}", va="center", ha="left",
                color=TEXT_PHOSPHOR, fontsize=11, fontweight="bold")

    ax.set_xlim(0, max(values) * 1.3)
    ax.set_title("TOP GITHUB SOURCE REPOSITORIES DISTRIBUTING SKILLS",
                 color=TEXT_PHOSPHOR, fontsize=14, fontweight="bold",
                 loc="left", pad=18)
    ax.set_xlabel("Skills distributed", color=TEXT_MUTED, fontsize=10)
    ax.tick_params(colors=TEXT_MUTED, labelsize=9)
    for spine in ax.spines.values():
        spine.set_color(BORDER_SUBTLE)
    ax.invert_yaxis()
    ax.grid(axis="x", color=BORDER_SUBTLE, linewidth=0.6, linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)

    plt.tight_layout()
    out = os.path.join(OUT_DIR, "sources.png")
    plt.savefig(out, dpi=140, facecolor=BG_TACTICAL)
    plt.close(fig)
    return out


# ----------------------------------------------------------------------------
# FULL GRID MOCK-UP PNG - all 72 skills in a CRT-styled grid
# ----------------------------------------------------------------------------
def build_grid_layout(skills):
    cols = 6
    card_w = 360
    card_h = 200
    margin_x = 28
    margin_y = 24

    rows = (len(skills) + cols - 1) // cols
    header_h = 160
    footer_h = 60
    w = 80 + cols * card_w + (cols - 1) * margin_x + 80
    h = header_h + rows * card_h + (rows - 1) * margin_y + footer_h

    img = Image.new("RGB", (w, h), BG_TACTICAL)
    draw = ImageDraw.Draw(img)

    for gx in range(0, w, 80):
        draw.line([(gx, 0), (gx, h)], fill=(20, 20, 20), width=1)
    for gy in range(0, h, 80):
        draw.line([(0, gy), (w, gy)], fill=(20, 20, 20), width=1)

    try:
        font_h = ImageFont.truetype("arialbd.ttf", 36)
        font_name = ImageFont.truetype("arialbd.ttf", 18)
        font_cat = ImageFont.truetype("arial.ttf", 11)
        font_tag = ImageFont.truetype("arialbd.ttf", 14)
        font_body = ImageFont.truetype("arial.ttf", 11)
    except Exception:
        font_h = ImageFont.load_default()
        font_name = ImageFont.load_default()
        font_cat = ImageFont.load_default()
        font_tag = ImageFont.load_default()
        font_body = ImageFont.load_default()

    draw.text((40, 30), "[ SKILL CATALOG ] /// REV 4.1", font=font_h, fill=AC_D_R)
    draw.text((40, 80),
              f"// {len(skills)} skills  |  filter live  |  search live  |  click-to-copy install + prompt",
              font=font_tag, fill=TX_M_R)

    start_x, start_y = 40, header_h

    for i, s in enumerate(skills):
        col = i % cols
        row = i // cols
        x = start_x + col * (card_w + margin_x)
        y = start_y + row * (card_h + margin_y)

        cat_rgb = CAT_RGB.get(s["c"], AC_D_R)

        draw.rectangle([x, y, x + card_w, y + card_h], outline=TX_P_R, width=1, fill=BG_S_R)
        draw.rectangle([x + 14, y + 14, x + 16, y + 28], fill=cat_rgb)

        # Pre-loaded badge
        if s["p"]:
            draw.rectangle([x + card_w - 96, y + 12, x + card_w - 14, y + 28],
                           fill=BG_TACTICAL, outline=cat_rgb, width=1)
            draw.text((x + card_w - 92, y + 14), "PRE-LOADED", font=font_cat, fill=cat_rgb)

        draw.text((x + 24, y + 14), s["n"], font=font_name, fill=TX_P_R)

        cat_label = CAT_NAMES.get(s["c"], "CORE")
        cat_label_w = len(cat_label) * 6 + 14
        draw.rectangle([x + 24, y + 40, x + 24 + cat_label_w, y + 40 + 18],
                       outline=TX_M_R)
        draw.text((x + 30, y + 42), cat_label, font=font_cat, fill=TX_M_R)

        d_text = s["d"][:62] + ("..." if len(s["d"]) > 62 else "")
        draw.text((x + 24, y + 70), d_text, font=font_body, fill=TX_S_R)

        cmd_text = ">" + s["cmd"][:50] + ("..." if len(s["cmd"]) > 50 else "")
        draw.text((x + 24, y + card_h - 60), cmd_text, font=font_body, fill=cat_rgb)
        pr_text = ">" + s["pr"][:48] + ("..." if len(s["pr"]) > 48 else "")
        draw.text((x + 24, y + card_h - 36), pr_text, font=font_body, fill=TX_S_R)

    preloaded = sum(1 for s in skills if s["p"])
    draw.text((40, h - 50),
              f" // {len(skills)} TOTAL  |  {preloaded} PRE-LOADED  |  "
              f"FILTER: ALL / DESIGN / SYSTEM / UTILITY / DEV / COMM",
              font=font_tag, fill=TX_M_R)

    out = os.path.join(OUT_DIR, "grid_layout.png")
    img.save(out, optimize=True)
    return out


# ----------------------------------------------------------------------------
# ASCII ARCHITECTURE DIAGRAM
# ----------------------------------------------------------------------------
def build_ascii_diagram(skills):
    w, h = 1400, 1100
    img = Image.new("RGB", (w, h), BG_TACTICAL)
    draw = ImageDraw.Draw(img)

    for gx in range(0, w, 80):
        draw.line([(gx, 0), (gx, h)], fill=(20, 20, 20), width=1)
    for gy in range(0, h, 80):
        draw.line([(0, gy), (w, gy)], fill=(20, 20, 20), width=1)

    try:
        font_h = ImageFont.truetype("consolab.ttf", 18)
        font_b = ImageFont.truetype("consolab.ttf", 14)
        font_r = ImageFont.truetype("consola.ttf", 14)
    except Exception:
        font_h = ImageFont.load_default()
        font_b = ImageFont.load_default()
        font_r = ImageFont.load_default()

    lines = [
        ("// 72-SKILLS CATALOG  -  ARCHITECTURE", font_h, TX_P_R),
        ("", font_r, TX_P_R),
        ("+--------------------------------------------------------------+", font_r, TX_M_R),
        ("|  [ HERO ]                                                   |", font_b, TX_P_R),
        ("|   Tactical Design Systems Orchestrate & Deploy              |", font_r, AC_D_R),
        ("|   -----  -----                                              |", font_r, TX_M_R),
        ("|   Sequential char reveal animation (blur + slide)           |", font_r, TX_M_R),
        ("|   Every skill links to its exact GitHub repo                |", font_r, TX_M_R),
        ("+--------------------------------------------------------------+", font_r, TX_M_R),
        ("                          |", font_r, TX_M_R),
        ("                          v", font_r, TX_M_R),
        ("+--------------------------------------------------------------+", font_r, TX_M_R),
        ("|  [ CONTROLS ]  (sticky glass pill, blur 20px)               |", font_b, TX_P_R),
        ("|   [ search ]  ALL  PRE  DESIGN  SYSTEM  UTIL  DEV  COMM     |", font_r, AC_D_R),
        ("|   <-- 72 SKILLS -->                              live counter|", font_r, TX_M_R),
        ("+--------------------------------------------------------------+", font_r, TX_M_R),
        ("                          |", font_r, TX_M_R),
        ("                          v", font_r, TX_M_R),
        ("+--------------------------------------------------------------+", font_r, TX_M_R),
        ("|  [ STATS BAR ]                                              |", font_b, TX_P_R),
        ("|   Total  Pre-loaded  Design  System  Utility  Dev  Comm     |", font_r, TX_P_R),
        ("+--------------------------------------------------------------+", font_r, TX_M_R),
        ("                          |", font_r, TX_M_R),
        ("                          v", font_r, TX_M_R),
        ("+--------------------------------------------------------------+", font_r, TX_M_R),
        ("|  [ CARD GRID ]                                              |", font_b, TX_P_R),
        ("|   +-------------+  +-------------+  +-------------+          |", font_r, TX_M_R),
        ("|   | name        |  | name        |  | name        |          |", font_r, TX_P_R),
        ("|   | [category]  |  | [category]  |  | [category]  |          |", font_r, TX_M_R),
        ("|   | desc...     |  | desc...     |  | desc...     |          |", font_r, TX_S_R),
        ("|   | github URL  |  | github URL  |  | built-in    |          |", font_r, AC_D_R),
        ("|   | > install   |  | > install   |  | > install   |          |", font_b, AC_D_R),
        ("|   | > prompt    |  | > prompt    |  | > prompt    |          |", font_r, TX_M_R),
        ("|   +-------------+  +-------------+  +-------------+          |", font_r, TX_M_R),
        ("|   ... 72 cards total, IntersectionObserver fade-in          |", font_r, TX_M_R),
        ("+--------------------------------------------------------------+", font_r, TX_M_R),
        ("", font_r, TX_P_R),
        ("// KEY INTERACTIONS", font_b, TX_P_R),
        ("   - Click install cmd or prompt -> navigator.clipboard.writeText", font_r, TX_M_R),
        ("   - Hover card -> 3D rotateX/rotateY mouse tilt (12deg max)", font_r, TX_M_R),
        ("   - Mouse parallax on hero elements (4-18px displacement)", font_r, TX_M_R),
        ("   - Filter chips: render() filters S[] then re-renders grid", font_r, TX_M_R),
        ("   - Particle canvas: 50 nodes, proximity lines, mouse interaction", font_r, TX_M_R),
        ("", font_r, TX_P_R),
        ("// PALETTE", font_b, TX_P_R),
        ("   -bg-tactical   #0A0A0A   -bg-surface   #0F0F0F", font_r, TX_P_R),
        ("   -text-phosphor  #EAEAEA   -text-muted    #555555", font_r, TX_P_R),
        ("   -accent-dawn    #5B9BD5   -border-subtle rgba(234,234,234,.10)", font_r, TX_P_R),
        ("   -cubic-editorial cubic-bezier(0.32,0.72,0,1)", font_r, TX_P_R),
    ]

    y = 30
    for text, font, color in lines:
        draw.text((50, y), text, font=font, fill=color)
        y += 22

    out = os.path.join(OUT_DIR, "ascii_diagram.png")
    img.save(out, optimize=True)
    return out


# ----------------------------------------------------------------------------
# MAIN
# ----------------------------------------------------------------------------
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.normpath(os.path.join(here, "..", "skills_reference.html"))
    if not os.path.exists(html_path):
        raise SystemExit(f"skills_reference.html not found at {html_path}")

    print(f"Parsing {html_path} ...")
    skills = parse_skills(html_path)
    print(f"  -> {len(skills)} skills parsed")
    if len(skills) < 70:
        raise SystemExit(f"Expected ~72 skills, got {len(skills)}")

    print("Generating hero_animation.gif ...")
    build_hero_gif(skills)

    print("Generating catalog_fadein.gif ...")
    build_catalog_fadein_gif(skills)

    print("Generating categories.png ...")
    build_categories_chart(skills)

    print("Generating sources.png ...")
    build_sources_chart(skills)

    print("Generating grid_layout.png ...")
    build_grid_layout(skills)

    print("Generating ascii_diagram.png ...")
    build_ascii_diagram(skills)

    print("\nDone. Artifacts in:", OUT_DIR)
    for f in sorted(os.listdir(OUT_DIR)):
        if f.endswith((".gif", ".png")):
            size = os.path.getsize(os.path.join(OUT_DIR, f))
            print(f"  {f:<28} {size // 1024} KB")


if __name__ == "__main__":
    main()

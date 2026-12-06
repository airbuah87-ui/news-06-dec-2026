#!/usr/bin/env python3
"""Render THE WORLD TODAY — Sunday 6 December 2026.

Draws a 1024x1024 newspaper front page with forty-one verified stories
from the weekend's news cycle plus eight drawn scenes (Pillow
illustrations, no photos), and writes entry.png next to this script.
Pure Pillow, no network, fully deterministic: the same fonts, text and
layout produce the same bytes on every run.

Layout: masthead, lead story (F-16) with a large drawn scene, a two-story
medium band (Reko Diq, MI6), a 10x3 grid of compact stories (seven with
a small drawn scene beside the headline), an IN BRIEF strip of 8 one-line
items, and a footer. 41 stories total: 1 lead + 2 medium + 30 grid + 8
briefs = 33 FULL stories. Every fact is documented in
../news-06dec-research.md (original 21) and SOURCES.md (12 new stories).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
CW = W - 2 * MARGIN  # 968

PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (158, 24, 24)
GREY = (96, 92, 84)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns the lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw a wrapped text block; return y just below its last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, x, y, text, size=11):
    draw.text((x, y), text, font=font(SANS_B, size), fill=RED)
    return y + size + 4


# ---------------------------------------------------------------- scenes
# Every scene is a small flat illustration drawn with Pillow primitives
# inside the box (x, y, w, h). Deterministic: fixed coordinates, no random.

def scene_f16(d, x, y, w, h):
    """F-16 jet over the sea, drone rescue boat below."""
    d.rectangle([x, y, x + w, y + h], fill=(176, 214, 235))
    d.ellipse([x + w - 52, y + 8, x + w - 22, y + 38], fill=(250, 238, 180))
    for cx, cy, rw in ((x + 18, y + 18, 46), (x + 130, y + 10, 58),
                       (x + 230, y + 26, 40)):
        d.ellipse([cx, cy, cx + rw, cy + 14], fill=(255, 255, 255))
    sea = y + int(h * 0.62)
    d.rectangle([x, sea, x + w, y + h], fill=(44, 110, 160))
    for wx in range(x + 8, x + w - 10, 34):
        d.line([(wx, sea + 12), (wx + 18, sea + 12)], fill=(255, 255, 255),
               width=2)
    # jet: delta wing + fuselage, dark grey, flying left to right
    jx, jy = x + int(w * 0.30), y + int(h * 0.30)
    d.polygon([(jx - 58, jy + 12), (jx + 42, jy - 6), (jx + 66, jy),
               (jx + 42, jy + 8), (jx - 30, jy + 20), (jx - 58, jy + 12)],
              fill=(58, 62, 68))
    d.polygon([(jx - 8, jy - 2), (jx + 18, jy - 26), (jx + 24, jy - 2)],
              fill=(58, 62, 68))
    # drone rescue boat on the sea
    bx, by = x + int(w * 0.66), sea + 16
    d.rectangle([bx, by, bx + 44, by + 10], fill=(240, 240, 240))
    d.line([(bx + 22, by), (bx + 22, by - 14)], fill=(90, 90, 90), width=2)
    d.polygon([(bx + 22, by - 14), (bx + 34, by - 6), (bx + 22, by - 6)],
              fill=(200, 40, 40))


def scene_satellite(d, x, y, w, h):
    """Shiyan-33 satellite beaming down at Earth."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    for sx, sy in ((x + 8, y + 6), (x + 30, y + 14), (x + 78, y + 8),
                   (x + 60, y + 20), (x + 16, y + 24)):
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    d.ellipse([x - 20, y + h - 14, x + w + 20, y + h + 60],
              fill=(52, 110, 190))
    d.ellipse([x + 14, y + h - 8, x + 44, y + h + 22], fill=(96, 160, 220))
    sx, sy = x + 44, y + 8
    d.rectangle([sx - 12, sy, sx + 12, sy + 6], fill=(150, 150, 150))
    d.rectangle([sx - 4, sy + 6, sx + 4, sy + 14], fill=(110, 110, 110))
    d.line([(sx, sy + 14), (sx - 6, y + h - 10)], fill=(250, 220, 80),
           width=2)
    d.ellipse([sx - 10, y + h - 14, sx - 2, y + h - 6], fill=(250, 220, 80))


def scene_tunnel(d, x, y, w, h):
    """Road tunnel mouth with fire and smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 40))
    d.pieslice([x + 14, y + 4, x + w - 14, y + h + 26], 180, 360,
               fill=(88, 88, 88))
    d.rectangle([x + 14, y + int(h * 0.55), x + w - 14, y + h],
                fill=(58, 58, 58))
    d.line([(x + w // 2, y + int(h * 0.62)), (x + w // 2, y + h - 4)],
           fill=(220, 220, 120), width=2)
    fx, fy = x + w // 2, y + h - 8
    d.polygon([(fx - 14, fy), (fx - 4, fy - 18), (fx + 2, fy - 8),
               (fx + 10, fy - 20), (fx + 16, fy)], fill=(240, 130, 20))
    d.polygon([(fx - 7, fy), (fx, fy - 10), (fx + 7, fy)],
              fill=(250, 210, 60))
    for sx, sy, r in ((x + 20, y + 6, 6), (x + 32, y + 2, 5),
                      (x + w - 26, y + 4, 6)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 150, 150))


def scene_asteroid(d, x, y, w, h):
    """Asteroid Kamo'oalewa with a sampling arm reaching in."""
    d.rectangle([x, y, x + w, y + h], fill=(8, 8, 16))
    for sx, sy in ((x + 6, y + 5), (x + 22, y + 12), (x + 44, y + 4),
                   (x + 84, y + 10), (x + 70, y + 22), (x + 10, y + 26)):
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    ax, ay = x + int(w * 0.68), y + int(h * 0.55)
    d.polygon([(ax - 18, ay - 8), (ax - 4, ay - 16), (ax + 14, ay - 10),
               (ax + 18, ay + 4), (ax + 6, ay + 14), (ax - 12, ay + 10)],
              fill=(150, 140, 125))
    d.ellipse([ax - 4, ay - 4, ax + 4, ay + 4], fill=(110, 100, 85))
    d.line([(x + 4, y + 8), (ax - 14, ay - 6)], fill=(200, 200, 200),
           width=2)
    d.rectangle([ax - 20, ay - 12, ax - 12, ay - 2], fill=(200, 200, 200))


def scene_chip(d, x, y, w, h):
    """AI chip with circuit traces."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 60, 60))
    for tx, ty in ((x + 6, y + 6), (x + w - 10, y + 8), (x + 10, y + h - 10),
                   (x + w - 8, y + h - 12)):
        d.line([(tx, ty), (tx + 8, ty)], fill=(120, 200, 200), width=1)
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 16, cy - 12, cx + 16, cy + 12], fill=(24, 24, 24),
                outline=(200, 200, 200), width=2)
    d.rectangle([cx - 8, cy - 5, cx + 8, cy + 5], fill=(60, 140, 140))
    for px in range(cx - 12, cx + 13, 6):
        d.line([(px, cy - 16), (px, cy - 12)], fill=(200, 200, 200), width=1)
        d.line([(px, cy + 12), (px, cy + 16)], fill=(200, 200, 200), width=1)
    for py in range(cy - 8, cy + 9, 6):
        d.line([(cx - 20, py), (cx - 16, py)], fill=(200, 200, 200), width=1)
        d.line([(cx + 16, py), (cx + 20, py)], fill=(200, 200, 200), width=1)


def scene_chart(d, x, y, w, h):
    """Falling market chart."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255))
    for gy in range(y + 8, y + h - 4, 9):
        d.line([(x + 4, gy), (x + w - 4, gy)], fill=(225, 225, 225), width=1)
    pts = [(x + 6, y + 8), (x + 24, y + 12), (x + 40, y + 10),
           (x + 56, y + 20), (x + 72, y + 26), (x + w - 6, y + h - 8)]
    d.line(pts, fill=(200, 30, 30), width=3)
    d.polygon([(x + w - 6, y + h - 8), (x + w - 14, y + h - 10),
               (x + w - 12, y + h - 2)], fill=(200, 30, 30))
    d.text((x + 4, y + 2), "-2.4%", font=font(SANS_B, 10), fill=(200, 30, 30))


def scene_football(d, x, y, w, h):
    """Football pitch with ball and goal."""
    d.rectangle([x, y, x + w, y + h], fill=(34, 139, 34))
    d.rectangle([x, y, x + w, y + h], outline=(255, 255, 255), width=1)
    d.line([(x, y + h // 2), (x + w, y + h // 2)], fill=(255, 255, 255),
           width=1)
    d.ellipse([x + w // 2 - 10, y + h // 2 - 10, x + w // 2 + 10,
               y + h // 2 + 10], outline=(255, 255, 255), width=1)
    d.line([(x + 4, y + 6), (x + 4, y + h - 6)], fill=(255, 255, 255),
           width=2)
    bx, by = x + int(w * 0.68), y + int(h * 0.55)
    d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(255, 255, 255),
              outline=(0, 0, 0), width=1)
    for dx, dy in ((-4, -3), (4, -3), (0, 4)):
        d.ellipse([bx + dx - 1, by + dy - 1, bx + dx + 1, by + dy + 1],
                  fill=(0, 0, 0))


def scene_f1(d, x, y, w, h):
    """Formula 1 car on track with chequered flag."""
    d.rectangle([x, y, x + w, y + h], fill=(70, 70, 70))
    d.polygon([(x, y + h - 6), (x + w, y + 10), (x + w, y + h - 6)],
              fill=(110, 110, 110))
    d.line([(x, y + h - 6), (x + w, y + 10)], fill=(255, 255, 255), width=1)
    cx, cy = x + int(w * 0.45), y + int(h * 0.55)
    d.polygon([(cx - 26, cy + 6), (cx - 10, cy - 2), (cx + 16, cy - 2),
               (cx + 28, cy + 4), (cx + 10, cy + 8), (cx - 18, cy + 8)],
              fill=(200, 30, 30))
    d.polygon([(cx - 2, cy - 2), (cx + 6, cy - 10), (cx + 12, cy - 2)],
              fill=(200, 30, 30))
    for wx in (cx - 16, cx + 18):
        d.ellipse([wx - 6, cy + 2, wx + 6, cy + 14], fill=(10, 10, 10))
    for i in range(3):
        for j in range(2):
            if (i + j) % 2 == 0:
                d.rectangle([x + w - 22 + i * 7, y + 3 + j * 7,
                             x + w - 15 + i * 7, y + 10 + j * 7],
                            fill=(0, 0, 0))


SCENES = {
    "f16": scene_f16,
    "satellite": scene_satellite,
    "tunnel": scene_tunnel,
    "asteroid": scene_asteroid,
    "chip": scene_chip,
    "chart": scene_chart,
    "football": scene_football,
    "f1": scene_f1,
}

# ---------------------------------------------------------------- content
LEAD = {
    "kick": "STRAIT OF HORMUZ  —  FRIENDLY-FIRE PROBE",
    "head": "F-16 DOWN IN THE GULF — U.S. PROBES FRIENDLY FIRE",
    "body": (
        "An American F-16 fighter jet went down near the Strait of Hormuz on "
        "Friday. Its pilot ejected and was pulled from the sea off Oman by an "
        "uncrewed U.S. drone boat. On Saturday the U.S. opened an inquiry "
        "into whether another American jet shot it down. The pilot is in "
        "good condition."
    ),
    "scene": "f16",
    "cap": "DRAWN SCENE — F-16 over the Strait of Hormuz",
}

MEDIUM = [
    {
        "kick": "REKO DIQ, PAKISTAN  —  SIEGE ENDS",
        "head": "SIEGE ENDS: 8 HOSTAGES KILLED",
        "body": (
            "Pakistani forces ended the siege of Barrick's Reko Diq "
            "copper-and-gold mine on Saturday night. Eight hostages were "
            "killed — one Australian, two South Africans and five "
            "Pakistanis — all seven gunmen died, and 1,000+ workers were "
            "rescued. The Balochistan Liberation Front claimed it; the "
            "mine is shut."
        ),
        "toll": "8 KILLED  •  1,000+ RESCUED  •  7 GUNMEN DEAD  •  MINE SHUT",
    },
    {
        "kick": "DOHA FORUM",
        "head": "MI6: 600,000 RUSSIANS DEAD",
        "body": (
            "MI6 chief Blaise Metreweli said on Saturday that 600,000+ "
            "Russian troops have been killed in Ukraine since 2022, of "
            "1.6 million casualties — 50,000 a month. Russia took just "
            "0.3% more land this year."
        ),
    },
]

# Grid: 10 rows x 3 columns = 30 full stories. Each item: kicker,
# headline (1 line target, <=2 max), dek (1 line target, 2 max),
# optional scene key. Rows 1-6 keep the banked entry's 18 stories;
# rows 7-10 are the 12 new stories (see SOURCES.md).
GRID = [
    [
        {"kick": "SPACE WARFARE", "head": "CHINA FIRED A WEAPON FROM SPACE",
         "dek": "Shiyan-33 shot at a missile from Earth.",
         "scene": "satellite"},
        {"kick": "REAGAN FORUM", "head": "TRUMP THREATENS 300% TARIFFS",
         "dek": "Foreign firms face 100%-300% tariffs."},
        {"kick": "FUJIAN, CHINA", "head": "TUNNEL FIRE KILLS 26",
         "dek": "A truck fire trapped a bus in Jikeng.",
         "scene": "tunnel"},
    ],
    [
        {"kick": "UKRAINE", "head": "RUSSIA HITS KYIV AND DNIPRO DAM",
         "dek": "At least 12 killed across Ukraine."},
        {"kick": "BEIJING", "head": "CHINA PURGE REACHES POLITBURO",
         "dek": "A third party chief probed in 20 days."},
        {"kick": "PYONGYANG", "head": "KIM'S BEACH CAMP SPARKS ROW",
         "dek": "Children sent to Kim's camp, critics say."},
    ],
    [
        {"kick": "STRAIT OF HORMUZ", "head": "IRAN HIT 15 U.S.-ESCORTED SHIPS",
         "dek": "Fifteen ships hit in about two weeks."},
        {"kick": "CYBER WAR", "head": "CHINESE HACKERS BREACH CIA, FBI",
         "dek": "U.S. networks breached with an AI tool."},
        {"kick": "SENATE HEARING", "head": "HUANG GRILLED OVER CHINA CHIPS",
         "dek": "Nvidia's chief faced bipartisan fury."},
    ],
    [
        {"kick": "GAZA", "head": "GAZA FORCE 'WITHIN A MONTH'",
         "dek": "A Gaza force could enter within a month."},
        {"kick": "SPACE", "head": "TIANWEN-2 SAMPLES ASTEROID",
         "dek": "Kamo'oalewa sampled; smallest body ever.",
         "scene": "asteroid"},
        {"kick": "HEALTH", "head": "HIV DRUG REACHES ZAMBIA AT $40",
         "dek": "Twice-yearly shot is ~100% effective."},
    ],
    [
        {"kick": "AI BOOM", "head": "COGNITION RAISES $3B AT $78B",
         "dek": "Devin serves 14,000 engineers at Citi.",
         "scene": "chip"},
        {"kick": "U.S. ECONOMY", "head": "U.S. SHEDS 6,000 JOBS",
         "dek": "Payrolls fell short; jobless rate 4.0%."},
        {"kick": "MARKETS", "head": "WALL ST SLUMPS ON AI SELL-OFF",
         "dek": "S&P 500 fell 1.5% to 7,297 on Friday.",
         "scene": "chart"},
    ],
    [
        {"kick": "BOSTON", "head": "JUDGE STRIKES DOWN REFUGEE RULE",
         "dek": "A refugee detention policy was voided."},
        {"kick": "SPORT", "head": "CHELSEA THRASH LIVERPOOL 3-0",
         "dek": "Caicedo, Emegha, Estevao scored.",
         "scene": "football"},
        {"kick": "FORMULA 1", "head": "HADJAR TAKES FIRST F1 POLE",
         "dek": "Rookie topped Abu Dhabi qualifying.",
         "scene": "f1"},
    ],
    [
        {"kick": "NIGERIA", "head": "30+ KILLED IN PLATEAU ATTACKS",
         "dek": "At least 30 killed; houses, churches burned."},
        {"kick": "TUNISIA", "head": "23 MIGRANTS DROWN OFF CHEBBA",
         "dek": "Boat sank off Chebba; 4 children among dead."},
        {"kick": "PARDONS", "head": "TRUMP ISSUES 63 PARDONS",
         "dek": "63 pardons; drug and Clean Air Act cases."},
    ],
    [
        {"kick": "KENNEDY CENTER", "head": "MAIN HALL SHUTS FOR 2 YEARS",
         "dek": "$250M revamp; Honors move to Capital One."},
        {"kick": "DEFENCE", "head": "DEFENCE BUDGET SPLIT IN TWO",
         "dek": "$1.5T split: $1.15T base, $350B in bill."},
        {"kick": "PERMITS", "head": "ENERGY PERMIT OVERHAUL SIGNED",
         "dek": "Biggest overhaul in decades; $1.5T unlocked."},
    ],
    [
        {"kick": "SOLIDIGM", "head": "SOLIDIGM SCRAPS $45B NY PLANT",
         "dek": "SK hynix unit drops Marcy NAND complex."},
        {"kick": "QWEN4", "head": "ALIBABA OPENS 1M-TOKEN MODEL",
         "dek": "35B open-weight model, 1M-token context."},
        {"kick": "UTAH", "head": "UTAH STUNS TEXAS TECH 34-33",
         "dek": "Dampier's last-second TD caps 19-pt rally."},
    ],
    [
        {"kick": "JAPAN", "head": "JAPAN RAISES SKILLED-VISA FLOOR",
         "dek": "Managers face ¥9M floor from April 2027."},
        {"kick": "IRELAND", "head": "IRELAND BEAT POLAND, BRAZIL BOUND",
         "dek": "2-0 at Aviva; 3-0 on aggregate, 50,549 fans."},
        {"kick": "PEACE TALKS", "head": "ALLIES TO PUTIN: SET A DATE",
         "dek": "E5, EU, NATO, U.S. demand talks date."},
    ],
]

BRIEFS = [
    ("BITCOIN — ", "steadies near $44,000."),
    ("FORT HOOD — ", "execution called 'barbaric'."),
    ("DOHA — ", "frustration over unclear Iran exit."),
    ("GAMBIA — ", "marbles pick a president."),
    ("ZAGREB — ", "dachshund Christmas parade."),
    ("VENEZUELA — ", "Gonzalez returns home."),
    ("RIYADH — ", "Saudi hits back at Houthis."),
    ("BELGIUM — ", "talks to avert a collapse."),
]

# ---------------------------------------------------------------- layout

def grid_cell(d, img, x, y, w, item):
    """Draw one compact grid story; return height used. Scene cells keep
    the scene beside the headline (right). Raises if the headline needs
    more than 2 lines or the dek more than 2."""
    y0 = y
    y = kicker(d, x, y, item["kick"], size=9)
    scene = item.get("scene")
    head_f = font(SERIF_B, 11)
    dek_f = font(SANS, 9)
    if scene:
        sw, sh = 84, 26
        sx, sy = x + w - sw, y
        # Draw the scene on its own tile and paste it: the tile clips
        # everything to the box, so no scene can paint outside its cell.
        tile = Image.new("RGB", (sw, sh), PAPER)
        SCENES[scene](ImageDraw.Draw(tile), 0, 0, sw, sh)
        img.paste(tile, (sx, sy))
        head_w = w - sw - 8
        head_lines = wrap(d, item["head"], head_f, head_w)
        assert len(head_lines) <= 2, f"headline too long: {item['head']}"
        hy = y
        for line in head_lines:
            d.text((x, hy), line, font=head_f, fill=INK)
            hy += 13
        y = max(hy, sy + sh) + 2
    else:
        head_lines = wrap(d, item["head"], head_f, w)
        assert len(head_lines) <= 2, f"headline too long: {item['head']}"
        for line in head_lines:
            d.text((x, y), line, font=head_f, fill=INK)
            y += 13
        y += 2
    dek_lines = wrap(d, item["dek"], dek_f, w)
    assert len(dek_lines) <= 2, f"dek too long: {item['dek']}"
    for line in dek_lines:
        d.text((x, y), line, font=dek_f, fill=INK)
        y += 11
    return y - y0 + 3


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    report = []

    # ---- Masthead ----
    d.text((W / 2, 8), "THE WORLD TODAY", font=font(SERIF_B, 62),
           fill=INK, anchor="ma")
    rule(d, MARGIN, 84, W - MARGIN, 3)
    date_f = font(SANS_B, 14)
    d.text((MARGIN, 92), "SUNDAY 6 DECEMBER 2026", font=date_f, fill=INK)
    d.text((W - MARGIN, 92), "WORLD EDITION  •  No. 340", font=date_f,
           fill=INK, anchor="ra")
    rule(d, MARGIN, 114, W - MARGIN, 1)
    rule(d, MARGIN, 118, W - MARGIN, 3)
    y = 130
    report.append(f"masthead ends {y}")

    # ---- Lead story: F-16, text left, drawn scene right ----
    lead_top = y
    tx0, tx1 = MARGIN, 648
    sx0, sx1 = 660, W - MARGIN
    y = kicker(d, tx0, y, LEAD["kick"], 13)
    y = block(d, tx0, y, LEAD["head"], font(SERIF_B, 27), tx1 - tx0, 33)
    y += 4
    body_f = font(SANS, 11)
    body_lines = wrap(d, LEAD["body"], body_f, tx1 - tx0)
    ly = y
    for line in body_lines:
        d.text((tx0, ly), line, font=body_f, fill=INK)
        ly += 14
    # Draw the scene on its own tile and paste it: the tile clips
    # everything to the box, so no scene can paint outside its cell.
    lead_tile = Image.new("RGB", (sx1 - sx0, 96), PAPER)
    SCENES[LEAD["scene"]](ImageDraw.Draw(lead_tile), 0, 0, sx1 - sx0, 96)
    img.paste(lead_tile, (sx0, lead_top + 24))
    d.text((sx0, lead_top + 24 + 96 + 4), LEAD["cap"],
           font=font(SANS, 9), fill=GREY)
    y = max(ly, lead_top + 24 + 96 + 4 + 12) + 6
    rule(d, MARGIN, y, W - MARGIN, 2)
    y += 10
    report.append(f"lead ends {y} (body {len(body_lines)} lines)")

    # ---- Medium band: Reko Diq (left) + MI6 (right) ----
    band_top = y
    col_a = 620
    x_b = MARGIN + col_a + 20
    w_b = W - MARGIN - x_b
    ya = kicker(d, MARGIN, band_top, MEDIUM[0]["kick"], 12)
    ya = block(d, MARGIN, ya, MEDIUM[0]["head"], font(SERIF_B, 21),
               col_a, 26)
    ya += 3
    ya = block(d, MARGIN, ya, MEDIUM[0]["body"], font(SANS, 11),
               col_a, 14)
    ya += 5
    d.text((MARGIN, ya), MEDIUM[0]["toll"], font=font(SANS_B, 11),
           fill=RED)
    ya += 16
    yb = kicker(d, x_b, band_top, MEDIUM[1]["kick"], 12)
    yb = block(d, x_b, yb, MEDIUM[1]["head"], font(SERIF_B, 19), w_b, 24)
    yb += 3
    yb = block(d, x_b, yb, MEDIUM[1]["body"], font(SANS, 11), w_b, 14)
    y = max(ya, yb) + 8
    rule(d, MARGIN, y, W - MARGIN, 2)
    y += 10
    report.append(f"medium band ends {y}")

    # ---- Grid: 10 rows x 3 columns ----
    col_w = (CW - 24) // 3
    xs = [MARGIN, MARGIN + col_w + 12, MARGIN + 2 * (col_w + 12)]
    for ri, row in enumerate(GRID):
        heights = [grid_cell(d, img, xs[ci], y, col_w, item)
                   for ci, item in enumerate(row)]
        rh = max(heights)
        report.append(f"grid row {ri + 1} height {rh} "
                      f"(cells {heights})")
        y += rh + 3
    rule(d, MARGIN, y, W - MARGIN, 2)
    y += 8
    report.append(f"grid ends {y}")

    # ---- IN BRIEF strip: 2 rows x 4 columns, one line each ----
    d.text((MARGIN, y), "IN BRIEF", font=font(SANS_B, 12), fill=RED)
    y += 17
    bcol = (CW - 36) // 4
    bxs = [MARGIN + i * (bcol + 12) for i in range(4)]
    by = y
    max_lines = 1
    for i, (lead, rest) in enumerate(BRIEFS):
        bx = bxs[i % 4]
        yy = by + (i // 4) * 14
        f_reg = font(SANS, 10)
        f_bold = font(SANS_B, 10)
        lw = d.textlength(lead, font=f_bold)
        d.text((bx, yy), lead, font=f_bold, fill=INK)
        lines = wrap(d, rest, f_reg, bcol - lw)
        max_lines = max(max_lines, len(lines))
        for j, line in enumerate(lines):
            d.text((bx + lw, yy + j * 13), line, font=f_reg, fill=INK)
    y = by + 2 * 14
    report.append(f"brief ends {y} (max lines per item {max_lines})")

    # ---- Footer ----
    rule(d, MARGIN, y, W - MARGIN, 1)
    foot = font(SANS, 10)
    d.text((W / 2, y + 7),
           "Sources: CNN  •  Reuters  •  AP  •  The Wall Street Journal  •  "
           "The Times  •  CCTV  •  ISW  •  USA Today  •  The Guardian",
           font=foot, fill=GREY, anchor="ma")
    d.text((W / 2, y + 23),
           "THE WORLD TODAY  —  SUNDAY 6 DECEMBER 2026  —  WORLD EDITION  —  "
           "41 STORIES — 33 FULL + 8 IN BRIEF",
           font=font(SANS_B, 9), fill=GREY, anchor="ma")
    y += 38
    report.append(f"footer ends {y} of {H}")
    for line in report:
        print("layout:", line)
    assert y < H, f"page overflow: content ends {y} > {H}"

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()

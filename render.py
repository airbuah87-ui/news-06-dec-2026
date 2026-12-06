#!/usr/bin/env python3
"""Render THE WORLD TODAY — Sunday 6 December 2026.

Draws a 1024x1024 newspaper front page with seven verified stories from
the weekend's news cycle plus an IN BRIEF strip, and writes entry.png next
to this script. Pure Pillow, no network, fully deterministic: the same
fonts, text and layout produce the same bytes on every run.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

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


def kicker(draw, x, y, text, size=15):
    draw.text((x, y), text, font=font(SANS_B, size), fill=RED)
    return y + size + 6


def story(draw, x, y, w, kick, head, body, head_size=22, head_lead=27,
          body_size=13, body_lead=18):
    """One column story: red kicker, serif headline, sans body.
    Returns y just below the body."""
    y = kicker(draw, x, y, kick)
    y = block(draw, x, y, head, font(SERIF_B, head_size), w, head_lead)
    y += 4
    y = block(draw, x, y, body, font(SANS, body_size), w, body_lead)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.text((W / 2, 24), "THE WORLD TODAY", font=font(SERIF_B, 84),
           fill=INK, anchor="ma")
    rule(d, MARGIN, 128, W - MARGIN, 3)
    date_f = font(SANS_B, 15)
    d.text((MARGIN, 138), "SUNDAY 6 DECEMBER 2026", font=date_f, fill=INK)
    d.text((W - MARGIN, 138), "WORLD EDITION  •  No. 340", font=date_f,
           fill=INK, anchor="ra")
    rule(d, MARGIN, 164, W - MARGIN, 1)
    rule(d, MARGIN, 168, W - MARGIN, 3)

    # ---- Lead story: F-16 down in the Strait of Hormuz ----
    y = 186
    y = kicker(d, MARGIN, y, "STRAIT OF HORMUZ  —  FRIENDLY-FIRE PROBE", 16)
    y = block(d, MARGIN, y, "F-16 DOWN IN THE GULF — U.S. PROBES FRIENDLY FIRE",
              font(SERIF_B, 36), CW, 44)
    y += 6
    lead_body = (
        "An American F-16 fighter jet went down near the Strait of Hormuz on "
        "Friday. Its pilot ejected and was pulled from the sea off Oman by an "
        "uncrewed U.S. drone boat. On Saturday the U.S. military opened an "
        "investigation into whether another American jet shot it down, as "
        "Iran blamed U.S. friendly fire and claimed to have seized the "
        "rescue boat. The pilot is in good condition."
    )
    col_w = (CW - 20) // 2
    lines = wrap(d, lead_body, font(SANS, 15), col_w)
    half = (len(lines) + 1) // 2
    left_lines = wrap(d, " ".join(lines[:half]), font(SANS, 15), col_w)
    right_lines = wrap(d, " ".join(lines[half:]), font(SANS, 15), col_w)
    ly = y
    for line in left_lines:
        d.text((MARGIN, ly), line, font=font(SANS, 15), fill=INK)
        ly += 19
    ry = y
    for line in right_lines:
        d.text((MARGIN + col_w + 20, ry), line, font=font(SANS, 15),
               fill=INK)
        ry += 19
    y = max(ly, ry) + 8
    rule(d, MARGIN, y, W - MARGIN, 2)
    y += 12

    # ---- Reko Diq band, with a toll panel on the right ----
    band_top = y
    y = kicker(d, MARGIN, y, "REKO DIQ, PAKISTAN  —  SIEGE ENDS", 15)
    y = block(d, MARGIN, y, "SIEGE ENDS: 8 HOSTAGES KILLED",
              font(SERIF_B, 27), 600, 33)
    y += 4
    reko_body = (
        "Pakistani forces ended the siege of Barrick's Reko Diq copper-and-"
        "gold mine on Saturday night. Eight hostages were killed — one "
        "Australian, two South Africans and five Pakistanis — all seven "
        "gunmen died, and more than 1,000 workers were brought to safety. "
        "The Balochistan Liberation Front claimed the attack; operations "
        "are suspended."
    )
    y = block(d, MARGIN, y, reko_body, font(SANS, 13), 600, 18)
    band_bottom = max(y, band_top + 140)
    px0, px1 = 668, W - MARGIN
    d.rectangle([px0, band_top, px1, band_bottom], outline=INK, width=2)
    d.text(((px0 + px1) / 2, band_top + 12), "8 KILLED",
           font=font(SERIF_B, 40), fill=RED, anchor="ma")
    d.text(((px0 + px1) / 2, band_top + 62), "1,000+ RESCUED",
           font=font(SANS_B, 17), fill=INK, anchor="ma")
    d.text(((px0 + px1) / 2, band_top + 88), "7 GUNMEN DEAD",
           font=font(SANS_B, 17), fill=INK, anchor="ma")
    d.text(((px0 + px1) / 2, band_top + 116), "MINE SHUT",
           font=font(SANS_B, 13), fill=GREY, anchor="ma")
    y = band_bottom + 10
    rule(d, MARGIN, y, W - MARGIN, 2)
    y += 12

    # ---- Three-column row ----
    col_w3 = (CW - 40) // 3
    x2 = MARGIN + col_w3 + 20
    x3 = MARGIN + 2 * (col_w3 + 20)
    y3 = y
    end1 = story(d, MARGIN, y3, col_w3,
                 "DOHA FORUM",
                 "MI6: 600,000+ RUSSIAN TROOPS KILLED",
                 "MI6 chief Blaise Metreweli said on Saturday that more than "
                 "600,000 Russian troops have been killed in Ukraine since "
                 "2022, among 1.6 million casualties — 50,000 a month. "
                 "Russia seized just over 0.3% of its territory this year.",
                 head_size=21, head_lead=26, body_size=12, body_lead=17)
    end2 = story(d, x2, y3, col_w3,
                 "SPACE WARFARE",
                 "CHINA FIRED A WEAPON FROM SPACE",
                 "China fired a projectile from its Shiyan-33 satellite at a "
                 "missile launched from Earth in late October, Reuters "
                 "reported — the first known test of its kind. On Saturday a "
                 "top U.S. admiral called the test 'brazen'. It is unclear "
                 "whether the shot hit.",
                 head_size=21, head_lead=26, body_size=12, body_lead=17)
    end3 = story(d, x3, y3, col_w3,
                 "REAGAN FORUM",
                 "TRUMP THREATENS 300% TARIFFS",
                 "President Trump told the Reagan National Defense Forum that "
                 "foreign firms selling into America without building there "
                 "could face tariffs of '100%, 200%, or 300%'. He also asked "
                 "Congress for a $1.5 trillion defence budget.",
                 head_size=21, head_lead=26, body_size=12, body_lead=17)
    y = max(end1, end2, end3) + 8
    rule(d, MARGIN, y, W - MARGIN, 2)
    y += 12

    # ---- Two-column row ----
    col_w2 = (CW - 20) // 2
    x2b = MARGIN + col_w2 + 20
    end4 = story(d, MARGIN, y, col_w2,
                 "WASHINGTON",
                 "WALTZ TO THE PODIUM",
                 "President Trump named U.N. Ambassador Mike Waltz, the "
                 "former national security adviser ousted after the Signal "
                 "chat leak, as his next White House press secretary. Waltz, "
                 "52, starts on 1 January.",
                 head_size=24, head_lead=29, body_size=13, body_lead=18)
    end5 = story(d, x2b, y, col_w2,
                 "FUJIAN, CHINA",
                 "TUNNEL FIRE KILLS 26",
                 "A truck fire in the Jikeng tunnel on the Shenyang–Haikou "
                 "expressway trapped a bus behind it on Friday night. "
                 "Twenty-six people died — the deadliest road tunnel fire "
                 "in the world in years, state media said.",
                 head_size=24, head_lead=29, body_size=13, body_lead=18)
    y = max(end4, end5) + 10

    # ---- IN BRIEF strip ----
    rule(d, MARGIN, y, W - MARGIN, 1)
    y += 8
    d.text((MARGIN, y), "IN BRIEF", font=font(SANS_B, 13), fill=RED)
    y += 20
    briefs = [
        ("NIGERIA — ", "At least 30 killed in gunmen attacks on Plateau State "
         "villages."),
        ("TUNISIA — ", "23 migrants drowned and 14 rescued after a boat sank "
         "off Chebba."),
        ("MARKETS — ", "Bitcoin steadied near $44,000 after Friday's plunge "
         "below $42,000."),
        ("FORT HOOD — ", "Rights groups called Saturday's firing-squad "
         "execution 'barbaric'."),
    ]
    by = y
    for i, (lead, rest) in enumerate(briefs):
        # two columns, two rows: even items left, odd items right
        bx = MARGIN if i % 2 == 0 else MARGIN + col_w2 + 20
        yy = by + (i // 2) * 34
        # Bold lead-in, then the rest wrapped to the width left beside it
        # and hung at the same indent on later lines: nothing ever crosses
        # into the other column.
        f_reg = font(SANS, 12)
        f_bold = font(SANS_B, 12)
        lw = d.textlength(lead, font=f_bold)
        d.text((bx, yy), lead, font=f_bold, fill=INK)
        for j, line in enumerate(wrap(d, rest, f_reg, col_w2 - lw)):
            d.text((bx + lw, yy + j * 16), line, font=f_reg, fill=INK)
    y = by + 68

    # ---- Footer ----
    rule(d, MARGIN, y, W - MARGIN, 1)
    foot = font(SANS, 11)
    d.text((W / 2, y + 8),
           "Sources: CNN  •  Reuters  •  AP  •  The Wall Street Journal  •  "
           "The Times  •  CCTV  •  ISW",
           font=foot, fill=GREY, anchor="ma")
    d.text((W / 2, y + 26),
           "THE WORLD TODAY  —  SUNDAY 6 DECEMBER 2026  —  WORLD EDITION",
           font=font(SANS_B, 10), fill=GREY, anchor="ma")
    assert y + 42 < H, "footer overflow"

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()

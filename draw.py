#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page (1024x1024 PNG).

Run:  python3 draw.py            (writes entry.png next to this file)
The graded entrypoint is main.py, which only copies entry.png to the
grader's output directory; this script is the build tool that drew it.
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
NAVY = (20, 33, 61)
GOLD = (232, 184, 75)
INK = (28, 28, 28)
GREY = (85, 85, 85)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)      # noqa: E731
REG = lambda s: font("DejaVuSans.ttf", s)            # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines fitting max_w pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_burst(d, cx, cy, colour, r=24):
    """Starburst: explosion pictogram for the Kunar blast."""
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=colour)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 214, 90))


def draw_drone(d, cx, cy, colour):
    """Quadcopter drone pictogram for the Ukraine drone night."""
    for sx, sy in ((-22, -14), (22, -14), (-22, 14), (22, 14)):
        d.line([cx, cy, cx + sx, cy + sy], fill=colour, width=3)
        d.ellipse([cx + sx - 6, cy + sy - 6, cx + sx + 6, cy + sy + 6],
                  outline=colour, width=3)
    d.ellipse([cx - 13, cy - 8, cx + 13, cy + 8], fill=colour)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=GOLD)


def draw_building(d, cx, cy, colour):
    """Cracked building pictogram for the Myanmar airstrikes."""
    d.rectangle([cx - 20, cy - 22, cx + 20, cy + 24], fill=colour)
    for wx in (-11, 3):
        d.rectangle([cx + wx, cy - 12, cx + wx + 7, cy - 2], fill=PAPER)
    d.line([cx - 20, cy - 6, cx - 8, cy + 2, cx - 14, cy + 10, cx - 2, cy + 18],
           fill=(192, 90, 30), width=4)
    d.polygon([(cx + 8, cy + 24), (cx + 16, cy + 2), (cx + 24, cy + 24)],
              fill=(232, 120, 40))


def draw_shield(d, cx, cy, colour):
    """Shield pictogram for the intercepted missile over Riyadh."""
    d.polygon([(cx, cy - 24), (cx + 22, cy - 14), (cx + 22, cy + 4),
               (cx, cy + 24), (cx - 22, cy + 4), (cx - 22, cy - 14)],
              fill=colour)
    d.line([cx - 11, cy + 1, cx - 3, cy + 9, cx + 12, cy - 9],
           fill=WHITE, width=5)


def draw_cross(d, cx, cy, colour):
    """Medical cross pictogram for the Gaza MSF deaths."""
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=colour)
    d.rectangle([cx - 6, cy - 17, cx + 6, cy + 17], fill=WHITE)
    d.rectangle([cx - 17, cy - 6, cx + 17, cy + 6], fill=WHITE)


def draw_ballot(d, cx, cy, colour):
    """Ballot-box pictogram for the Taiwan vote."""
    d.rectangle([cx - 22, cy - 2, cx + 22, cy + 24], fill=colour)
    d.rectangle([cx - 12, cy + 8, cx + 12, cy + 14], fill=PAPER)
    d.polygon([(cx - 9, cy - 24), (cx + 7, cy - 26), (cx + 5, cy - 4),
               (cx - 11, cy - 2)], fill=WHITE, outline=colour)


ICONS = {
    "burst": draw_burst,
    "drone": draw_drone,
    "building": draw_building,
    "shield": draw_shield,
    "cross": draw_cross,
    "ballot": draw_ballot,
}

# (kicker, colour, icon, headline, body)
STORIES = [
    ("AFGHANISTAN \u00b7 KUNAR", (179, 64, 42), "burst",
     "Blast beside a school kills 10 pupils",
     "An explosion at a mining-explosives depot next to a school in "
     "Asadabad wounded about 110 people, most of them children."),
    ("UKRAINE \u00b7 RUSSIA", (47, 93, 138), "drone",
     "A record night of drones over the war",
     "Russia says it shot down 1,246 Ukrainian drones overnight. Kyiv "
     "says Russia fired 162 \u2014 and proposes a Black Sea ceasefire."),
    ("MYANMAR \u00b7 SHAN STATE", (192, 90, 30), "building",
     "Airstrikes kill dozens; a wedding is hit",
     "Military jets struck towns across Shan State over several days. "
     "About 20 people died when a wedding venue was bombed."),
    ("RED SEA \u00b7 RIYADH", (15, 118, 110), "shield",
     "Missile aimed at Riyadh is intercepted",
     "Saudi defences downed a Houthi cruise missile aimed at the "
     "capital. The Houthis claim strikes on an airport, a refinery "
     "and power plants."),
    ("GAZA \u00b7 GAZA CITY", (46, 125, 50), "cross",
     "Strike kills two M\u00e9decins Sans Fronti\u00e8res medics",
     "An Israeli strike outside a Gaza City clinic killed two MSF "
     "staff. Seventeen of the charity\u2019s staff have now been killed "
     "in Gaza."),
    ("TAIWAN \u00b7 TAIPEI", (74, 63, 140), "ballot",
     "Taiwan votes as China circles the island",
     "Voters cast ballots in local elections and a nuclear-power "
     "referendum, as 33 Chinese warplanes and eight warships "
     "operated nearby."),
]

FOOTER_ITEMS = [
    "Zelensky likens Trump\u2019s friendship with Putin to befriending Hitler",
    "Victoria: conservatives end 12 years of Labor in a landslide",
    "Germany passes a record \u20ac556bn budget for 2027",
    "Kenya: cult leader guilty over the deaths of 123 followers",
    "Peru: army helicopter crash kills eight in the VRAEM valley",
    "US Black Friday online sales hit a record $13.1bn",
]


def draw_panel(d, x, y, w, h, story):
    kicker, colour, icon, headline, body = story
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=(200, 195, 185))
    d.rectangle([x, y, x + w, y + 6], fill=colour)
    pad = 16
    d.text((x + pad, y + 16), kicker, font=BOLD(17), fill=colour)
    ICONS[icon](d, x + w - pad - 22, y + 34, colour)
    text_w = w - 2 * pad
    head_lines = wrap(d, headline, BOLD(26), text_w)[:2]
    hy = y + 60
    for line in head_lines:
        d.text((x + pad, hy), line, font=BOLD(26), fill=INK)
        hy += 32
    body_lines = wrap(d, body, REG(19), text_w)[:3]
    by = hy + 6
    for line in body_lines:
        d.text((x + pad, by), line, font=REG(19), fill=(51, 51, 51))
        by += 24


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    d.rectangle([0, 0, W, 148], fill=NAVY)
    title = "THE WORLD IN ONE DAY"
    tf = BOLD(56)
    d.text(((W - d.textlength(title, font=tf)) / 2, 22), title,
           font=tf, fill=WHITE)
    date = "SATURDAY, 28 NOVEMBER 2026"
    df = BOLD(33)
    d.text(((W - d.textlength(date, font=df)) / 2, 92), date,
           font=df, fill=GOLD)
    d.rectangle([0, 148, W, 152], fill=GOLD)

    # Subhead.
    sub = "Six stories that defined the day \u2014 from a school in Kunar " \
          "to the ballot boxes of Taiwan"
    sf = REG(20)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 162), sub,
           font=sf, fill=GREY)

    # Story grid: 2 columns x 3 rows.
    pw, ph, gap = 488, 222, 12
    for i, story in enumerate(STORIES):
        x = 16 + (i % 2) * (pw + gap)
        y = 194 + (i // 2) * (ph + gap)
        draw_panel(d, x, y, pw, ph, story)

    # Footer band.
    d.rectangle([0, 884, W, H], fill=NAVY)
    d.text((16, 894), "ALSO ON 28 NOVEMBER", font=BOLD(18), fill=GOLD)
    col_w = (W - 32) // 3
    for i, item in enumerate(FOOTER_ITEMS):
        col = i % 3
        row = i // 3
        lines = wrap(d, item, REG(16), col_w - 14)[:2]
        ly = 920 + row * 38
        for line in lines:
            d.text((16 + col * col_w, ly), line, font=REG(16), fill=WHITE)
            ly += 19
    credit = "Drawn in code \u00b7 Reports: AP, Reuters, AFP \u00b7 " \
             "Saturday 28 November 2026"
    cf = REG(13)
    d.text(((W - d.textlength(credit, font=cf)) / 2, 1005), credit,
           font=cf, fill=(170, 175, 190))

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()

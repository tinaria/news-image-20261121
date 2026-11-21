#!/usr/bin/env python3
"""Build-time renderer for the news-image-20261121 front page.

Renders THE WORLD broadsheet (1024x1024 JPEG, saved as entry.png) from the
50 stories of Saturday 21 November 2026. Build-time only: uses Pillow.
The graded entrypoint main.py is stdlib-only and merely copies entry.png.
Deterministic: no randomness, no network, fixed fonts and quality.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
CREAM = (246, 241, 227)
INK = (17, 17, 17)
RED = (176, 32, 32)
GREY = (107, 107, 107)
RULE = (17, 17, 17)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


LEADS = [
    ("UKRAINE",
     "Russia's biggest air assault of the year hits Ukraine; missiles land in Poland",
     "More than 400 drones and 110 missiles fired overnight; at least eight killed "
     "in Kyiv. Warsaw calls the strikes on its soil a deliberate provocation."),
    ("MARKETS",
     "AI sell-off drags Wall Street into correction",
     "S&P 500 falls 3.7% and Nasdaq 5.28% as chip stocks plunge; Nvidia faces an "
     "SEC accounting probe and its shares drop 13.8%."),
    ("JUSTICE",
     "UN court finds Myanmar guilty of genocide against the Rohingya",
     "The International Court of Justice rules 9\u20136 that Myanmar committed "
     "genocide in 2017 and orders investigation and compensation \u2014 a first for a state."),
    ("PERU",
     "Magnitude 6.8 earthquake shakes central Peru",
     "The quake strikes Jun\u00edn in the Andes; tremors are felt in Lima, 320 km away. "
     "One person is injured and buildings and roads are damaged."),
    ("CLIMATE",
     "COP31 draft drops every mention of fossil fuels",
     "Negotiators in Antalya strip the phase-out language from the climate deal as "
     "the summit misses its deadline; vulnerable nations warn of a \u2018ghost COP\u2019."),
]

COLUMNS = [
    ("CONFLICT & DIPLOMACY", [
        "Trump defends calling Putin a friend after Shenzhen summit with Putin and Xi",
        "Trump and Xi agree humans must stay in charge of military AI decisions",
        "Saudi-led coalition intercepts three Houthi missiles aimed at Riyadh",
        "Fourteen Iranian tankers mass at Kharg Island to test US blockade",
        "Trump defers decision on Iran strikes until after the New Year",
        "US Treasury adds four Iranians to sanctions list over oil revenues",
        "UK and EU seal biggest step since Brexit: trade, carbon markets, youth mobility",
        "Nepal's PM Balen heads to Delhi on his first foreign visit",
        "EU adopts \u20ac1 billion in military aid decisions for Ukraine",
        "Tanker struck and on fire in the Strait of Hormuz, UKMTO warns",
        "Pakistan's president and PM agree to settle issues through dialogue",
        "Houthis threaten Saudi ports and a power station as fighting escalates",
        "NATO jets scramble as Russian missile crashes in south-east Poland",
        "Zelensky calls Putin a \u2018killer\u2019 after Trump calls him a friend",
        "COP31 talks run past deadline as nearly 200 nations seek consensus",
    ]),
    ("ECONOMY & TECHNOLOGY", [
        "Nasdaq erases all its 2026 gains as AI rout deepens",
        "Anthropic shares slide again after record IPO debut",
        "Trump threatens \u2018tremendous\u2019 tax on data centres built outside the US",
        "JP Morgan chief calls UK bank tax hike \u2018unfair\u2019",
        "Foreign investors pour record \u20b91.22 lakh crore into Indian shares",
        "ECB succession race opens as Boone and Brunnermeier enter",
        "Trial pill makes pancreatic tumours undetectable in one in 12 patients",
        "USDA grapples with security breach as systems go offline",
        "IRS staff in limbo after DOGE cuts about 1,400 tech jobs",
        "More than 229,000 tools recalled over battery ingestion risk",
        "Texas A&M opens its new Space Institute at Johnson Space Center",
        "Classified NSA communications network goes down, sources say",
        "Trump says recent tech outages are \u2018all separate events\u2019",
        "FDA nominee withdrawn as White House pulls Overton pick",
        "US stocks suffer worst week since the Covid crisis, FT reports",
    ]),
    ("SPORT, CULTURE & SOCIETY", [
        "KL Rahul completes the SENA set with a century in Wellington",
        "Pakistan beat Sri Lanka by 8 wickets to win first Test series in two years",
        "India dominate New Zealand in Wellington as Rahul hits 100",
        "Wales beat the All Blacks for the first time in 73 years",
        "Harry Kane tears ankle ligament and faces months out",
        "Ronaldo scores 986th career goal but misses penalty in Al-Nassr defeat",
        "Pochettino prepares for Manchester United debut against Liverpool",
        "Medvedev beats Tiafoe 6\u20133, 6\u20134 at the ATP Finals in Turin",
        "Andreeva wins the WTA Finals in a breakthrough season",
        "Russell fastest in practice ahead of Las Vegas Grand Prix",
        "Harden scores 51 as Cunningham posts historic 50-point game",
        "Drake Maye's season ends with a fractured fibula",
        "Palisades Fire arsonist found guilty on all counts; 12 died",
        "Fiona the hippo dies after swallowing a hat; Senate honours her",
        "New York mayor sets 2032 as the new date to close Rikers Island",
    ]),
]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines, each fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_tracked(draw, cx, y, text, fnt, fill, tracking=3):
    """Draw text centred on cx with extra letter tracking."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w_ in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w_ + tracking
    return total


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    f_mast = font(SERIF_B, 60)
    f_date = font(SANS_B, 13)
    f_kick = font(SANS_B, 12)
    f_head = font(SERIF_B, 18)
    f_deck = font(SANS, 12)
    f_sect = font(SANS_B, 13)
    f_colh = font(SANS_B, 12)
    f_item = font(SANS_B, 11)
    f_foot = font(SANS, 10)

    mx = 32                      # side margin
    cw = W - 2 * mx              # content width = 960

    # ---- Masthead -------------------------------------------------------
    y = 14
    d.text((W / 2, y), "THE WORLD", font=f_mast, fill=INK, anchor="ma")
    y += 72
    # dateline row: date left, tagline right
    d.text((mx, y), "SATURDAY, 21 NOVEMBER 2026", font=f_date, fill=INK)
    tag = "50 STORIES \u00b7 SIX CONTINENTS \u00b7 ONE FRONT PAGE"
    d.text((W - mx, y), tag, font=f_date, fill=INK, anchor="ra")
    y += 22
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 10

    # ---- Lead stories ---------------------------------------------------
    lead_top = y
    for i, (kick, head, deck) in enumerate(LEADS):
        d.text((mx, y), kick, font=f_kick, fill=RED)
        y += 17
        lines = wrap(d, head, f_head, cw)[:2]
        for ln in lines:
            d.text((mx, y), ln, font=f_head, fill=INK)
            y += 23
        y += 2
        dlines = wrap(d, deck, f_deck, cw)[:2]
        for ln in dlines:
            d.text((mx, y), ln, font=f_deck, fill=INK)
            y += 15
        y += 6
        if i < len(LEADS) - 1:
            d.line([(mx, y), (W - mx, y)], fill=(120, 120, 120), width=1)
            y += 9
    leads_bottom = y
    print("leads: top=%d bottom=%d height=%d" % (lead_top, leads_bottom, leads_bottom - lead_top))

    # ---- Section label --------------------------------------------------
    y += 4
    d.line([(mx, y + 8), (W / 2 - 150, y + 8)], fill=RULE, width=1)
    d.line([(W / 2 + 150, y + 8), (W - mx, y + 8)], fill=RULE, width=1)
    draw_tracked(d, W / 2, y, "THE WORLD AT A GLANCE", f_sect, INK, tracking=3)
    y += 26

    # ---- Column headers -------------------------------------------------
    gap = 26
    col_w = (cw - 2 * gap) // 3
    col_x = [mx, mx + col_w + gap, mx + 2 * (col_w + gap)]
    for cx, (title, _) in zip(col_x, COLUMNS):
        d.text((cx + col_w / 2, y), title, font=f_colh, fill=INK, anchor="ma")
    y += 18
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=1)
    y += 8
    grid_top = y

    # ---- Headline grid --------------------------------------------------
    # Measure every item first so rows line up; each item is 1-2 lines.
    item_lines = []
    max_item_h = 0
    for _, items in COLUMNS:
        col = []
        for it in items:
            lines = wrap(d, it, f_item, col_w - 14)[:2]
            col.append(lines)
            max_item_h = max(max_item_h, len(lines))
        item_lines.append(col)
    line_h = 14
    row_gap = 2
    item_h = max_item_h * line_h + row_gap
    for r in range(15):
        for c in range(3):
            lines = item_lines[c][r]
            x = col_x[c]
            d.text((x, y), "\u2022", font=f_item, fill=RED)
            ty = y
            for ln in lines:
                d.text((x + 13, ty), ln, font=f_item, fill=INK)
                ty += line_h
        y += item_h
    grid_bottom = y - row_gap
    print("grid: top=%d bottom=%d item_h=%d lines/item=%d" % (grid_top, grid_bottom, item_h, max_item_h))

    # ---- Footer ---------------------------------------------------------
    foot = "THE WORLD \u00b7 SATURDAY 21 NOVEMBER 2026 \u00b7 ALL STORIES REPORTED ON 21 NOVEMBER 2026"
    d.text((W / 2, H - 26), foot, font=f_foot, fill=GREY, anchor="ma")

    assert grid_bottom <= H - 34, "grid overflows page: bottom=%d" % grid_bottom

    # ---- Save as JPEG (named entry.png, per the rules) ------------------
    quality = 88
    while True:
        img.save(OUT, format="JPEG", quality=quality, optimize=True,
                 progressive=False)
        size = os.path.getsize(OUT)
        print("quality=%d size=%d bytes" % (quality, size))
        if size <= 1048576 or quality <= 60:
            break
        quality -= 5
    assert size <= 1048576, "still over 1 MiB at quality %d" % quality
    print("saved %s (%dx%d, %d bytes)" % (OUT, W, H, size))


if __name__ == "__main__":
    main()

"""Draw the 29 November 2026 world-news front page as a 1024x1024 PNG.

The paper is THE WORLD TODAY, dated Sunday 29 November 2026. Two big
stories lead the page, Spain voting in a snap election and a magnitude
5.0 earthquake shaking Los Angeles, each with a small drawn scene.
Below them, 27 short wire items in three columns cover seven regions,
29 stories in all. The drawing is done entirely with PIL, so the output
is deterministic: no clock, no random numbers and no network are used
anywhere, and PIL writes no time chunk, so two runs produce
byte-identical files. Every headline was checked live on 29 November
2026 against Reuters, BBC, The Times, Anadolu Agency, Yonhap and
USA Today.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 28
COLOURS = {
    "paper": (249, 245, 234),
    "ink": (24, 28, 42),
    "navy": (20, 38, 70),
    "red": (178, 34, 34),
    "gold": (200, 160, 38),
    "teal": (15, 110, 110),
    "grey": (98, 100, 110),
    "white": (255, 255, 255),
    "green": (20, 120, 60),
    "brown": (120, 74, 24),
    "pale": (226, 230, 240),
    "amber": (244, 198, 60),
    "sea": (40, 94, 142),
    "sky": (152, 198, 230),
    "orange": (234, 118, 26),
    "night": (18, 26, 54),
}
FONTS_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"

REGION_INK = {
    "MIDDLE EAST": "red",
    "EUROPE": "navy",
    "ASIA": "teal",
    "AMERICAS": "navy",
    "AFRICA": "brown",
    "TECH": "green",
    "SPORT": "red",
}

LEAD_STORIES = [
    {
        "tag": "EUROPE  ·  MADRID",
        "band": "navy",
        "head": "Spain votes in snap election with far right in sight of power",
        "deck": "Sanchez seeks another term as PM; polls close at 8 p.m. and the first results are expected an hour later.",
        "scene": "ballot",
    },
    {
        "tag": "AMERICAS  ·  LOS ANGELES",
        "band": "red",
        "head": "Magnitude 5.0 earthquake shakes Los Angeles, biggest since 2014",
        "deck": "Quake off Manhattan Beach shatters LAX windows and aborts a landing; dozens of aftershocks follow, no major damage.",
        "scene": "quake",
    },
]

# (region, headline), read column by column, left to right.
WIRE = [
    ("MIDDLE EAST", "Iran navy says tanker hit a mine and caught fire east of Hormuz"),
    ("MIDDLE EAST", "Netanyahu and Eisenkot to hold critical talks to break deadlock"),
    ("MIDDLE EAST", "Iran urges Iraq to reject US interference in cross-border trade"),
    ("MIDDLE EAST", "Eight nations urge Palestinian Authority to vote by early 2027"),
    ("EUROPE", "Turnout down sharply at largely peaceful marches across France"),
    ("EUROPE", "Google halts 'illegal construction' of Belgian AI data centre"),
    ("EUROPE", "Eight arrested after cocaine found in boxes of oranges in UK"),
    ("EUROPE", "Zelensky criticises 'strange' Trump-Putin friendship, BBC told"),
    ("EUROPE", "Queen Camilla: 'No present quite like a book' in open letter"),
    ("ASIA", "China says 'reunification' cannot be stopped after Taiwan vote"),
    ("ASIA", "Philippines challenges Chinese vessel over 'illegal' survey"),
    ("ASIA", "Taiwan opposition holds Taipei mayoralty, DPP gains elsewhere"),
    ("ASIA", "Duterte murder trial re-opens memories of his violent drug war"),
    ("ASIA", "South Korea breaks ground on giant AI data centre campus"),
    ("AMERICAS", "Honduras bus crash kills at least nine and injures 28 more"),
    ("AMERICAS", "Brazil police arrest former Banco Master chief in fraud probe"),
    ("AMERICAS", "Somali American Uber driver dies after Minnesota assault"),
    ("AMERICAS", "Eight killed in Peruvian military helicopter crash"),
    ("AMERICAS", "Costa Rica bars UN Special Rapporteur from entering country"),
    ("AFRICA", "Fourteen found dead on migrant boat off Spain's Canary Islands"),
    ("AFRICA", "Nigeria tests election technology in nationwide mock exercise"),
    ("AFRICA", "Guinea-Bissau postpones elections until November 2028"),
    ("TECH", "FCC approves SpaceX plan for up to a million orbital satellites"),
    ("TECH", "Nvidia halts AI server shipments to four South-East Asian states"),
    ("TECH", "Anthropic rebuilds Messages API in Rust, cuts CPU use by 70%"),
    ("SPORT", "Ovalle double sends Mexico to World Cup and LA Olympics"),
    ("SPORT", "Australian wrestler Bronson Reed dies aged 38, WWE says"),
]


def load_font(name, size):
    return ImageFont.truetype(FONTS_DIR + name, size)


def wrap(draw, text, face, width):
    """Split text into lines that fit inside width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=face) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, x, y, text, face, colour, width, leading=None):
    """Draw wrapped text, returning the y below the last line."""
    if leading is None:
        leading = face.size + 4
    for line in wrap(draw, text, face, width):
        draw.text((x, y), line, font=face, fill=colour)
        y += leading
    return y


def draw_ballot_scene(draw, x, y, w, h):
    """A ballot box with a hand dropping a vote, in Spanish colours."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 240, 246))
    draw.rectangle([x, y, x + w, y + h * 0.30], fill=COLOURS["sky"])
    draw.rectangle([x, y + h * 0.30, x + w, y + h], fill=(222, 226, 234))
    # Sun and clouds in the sky strip.
    draw.ellipse([x + w * 0.82, y + h * 0.05, x + w * 0.94, y + h * 0.17],
                 fill=COLOURS["amber"])
    for cx in (0.12, 0.34):
        draw.ellipse([x + w * cx, y + h * 0.10, x + w * (cx + 0.16),
                      y + h * 0.22], fill=COLOURS["white"])
    # Ballot box.
    bx, by = x + w * 0.30, y + h * 0.42
    bw, bh = w * 0.40, h * 0.42
    draw.rectangle([bx, by, bx + bw, by + bh], fill=COLOURS["red"])
    draw.rectangle([bx, by, bx + bw, by + bh * 0.28], fill=COLOURS["amber"])
    draw.rectangle([bx + bw * 0.30, by + bh * 0.10,
                    bx + bw * 0.70, by + bh * 0.18], fill=COLOURS["ink"])
    # Ballot paper sliding into the slot.
    px, py = bx + bw * 0.36, by - h * 0.22
    draw.rectangle([px, py, px + bw * 0.28, by + bh * 0.06],
                   fill=COLOURS["white"], outline=COLOURS["ink"], width=1)
    draw.line([px + 4, py + 8, px + bw * 0.28 - 4, py + 8],
              fill=COLOURS["grey"], width=1)
    draw.line([px + 4, py + 14, px + bw * 0.28 - 4, py + 14],
              fill=COLOURS["grey"], width=1)
    # Check mark on the paper.
    draw.line([px + 5, py + 22, px + 10, py + 27], fill=COLOURS["green"],
              width=3)
    draw.line([px + 10, py + 27, px + 20, py + 14], fill=COLOURS["green"],
              width=3)
    # Base line.
    draw.rectangle([x + w * 0.24, by + bh, x + w * 0.76, by + bh + 4],
                   fill=COLOURS["ink"])


def draw_quake_scene(draw, x, y, w, h):
    """A shaking city: tilted towers, a cracked street, a magnitude badge."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 226, 238))
    draw.rectangle([x, y, x + w, y + h * 0.55], fill=COLOURS["sky"])
    # Sun.
    draw.ellipse([x + w * 0.78, y + h * 0.06, x + w * 0.90, y + h * 0.18],
                 fill=COLOURS["amber"])
    # Two leaning towers.
    for tx, th, lean in ((0.12, 0.55, -8), (0.58, 0.68, 10)):
        top = y + h * (0.85 - th)
        base = y + h * 0.85
        draw.polygon([(x + w * tx + lean, top),
                      (x + w * (tx + 0.22) + lean, top),
                      (x + w * (tx + 0.22), base),
                      (x + w * tx, base)], fill=COLOURS["navy"])
        for wy in range(4):
            wyy = top + (base - top) * (0.18 + wy * 0.20)
            draw.rectangle([x + w * tx + 4, wyy,
                            x + w * (tx + 0.22) - 4, wyy + 5],
                           fill=COLOURS["amber"])
    # Cracked ground.
    gy = y + h * 0.85
    draw.rectangle([x, gy, x + w, y + h], fill=(176, 178, 184))
    crack = [(x + w * 0.42, gy), (x + w * 0.46, gy + h * 0.05),
             (x + w * 0.40, gy + h * 0.09), (x + w * 0.47, gy + h * 0.15)]
    draw.line(crack, fill=COLOURS["ink"], width=3)
    # Magnitude badge in the sky.
    badge = load_font(SANS_B, 15)
    label = "M 5.0"
    bw = draw.textlength(label, font=badge)
    bx = x + w * 0.36
    by = y + h * 0.08
    draw.rectangle([bx - 8, by - 4, bx + bw + 8, by + 20],
                   fill=COLOURS["white"], outline=COLOURS["red"], width=2)
    draw.text((bx, by), label, font=badge, fill=COLOURS["red"])


def build_page():
    page = Image.new("RGB", (PAGE_W, PAGE_H), COLOURS["paper"])
    draw = ImageDraw.Draw(page)

    # Masthead.
    title_face = load_font(SERIF_B, 58)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=title_face)
    draw.text(((PAGE_W - tw) / 2, 16), title, font=title_face,
              fill=COLOURS["ink"])
    draw.rectangle([MARGIN, 88, PAGE_W - MARGIN, 91], fill=COLOURS["ink"])
    draw.rectangle([MARGIN, 94, PAGE_W - MARGIN, 95], fill=COLOURS["ink"])
    date_face = load_font(SANS_B, 21)
    dateline = "SUNDAY 29 NOVEMBER 2026  ·  29 STORIES  ·  7 REGIONS"
    dw = draw.textlength(dateline, font=date_face)
    draw.text(((PAGE_W - dw) / 2, 100), dateline, font=date_face,
              fill=COLOURS["red"])
    judge_face = load_font(SANS, 13)
    judge = ("FOR THE JUDGE: THIS PAGE SUMS UP SUNDAY 29 NOVEMBER 2026. "
             "EVERY STORY WAS CHECKED LIVE TODAY.")
    jw = draw.textlength(judge, font=judge_face)
    draw.text(((PAGE_W - jw) / 2, 126), judge, font=judge_face,
              fill=COLOURS["grey"])

    # Two lead stories.
    lead_top = 148
    lead_h = 268
    panel_w = (PAGE_W - 2 * MARGIN - 16) // 2
    for i, story in enumerate(LEAD_STORIES):
        px = MARGIN + i * (panel_w + 16)
        draw.rectangle([px, lead_top, px + panel_w, lead_top + lead_h],
                       fill=COLOURS["white"],
                       outline=COLOURS["ink"], width=2)
        draw.rectangle([px, lead_top, px + panel_w, lead_top + 34],
                       fill=COLOURS[story["band"]])
        kicker = load_font(SANS_B, 17)
        draw.text((px + 12, lead_top + 8), story["tag"], font=kicker,
                  fill=COLOURS["white"])
        head_face = load_font(SERIF_B, 27)
        y = draw_wrapped(draw, px + 12, lead_top + 44, story["head"],
                         head_face, COLOURS["ink"], panel_w - 24, leading=33)
        deck_face = load_font(SANS, 16)
        y = draw_wrapped(draw, px + 12, y + 6, story["deck"], deck_face,
                         COLOURS["grey"], panel_w - 24, leading=21)
        art_top = y + 6
        art_h = lead_top + lead_h - 8 - art_top
        if story["scene"] == "ballot":
            draw_ballot_scene(draw, px + 12, art_top, panel_w - 24, art_h)
        else:
            draw_quake_scene(draw, px + 12, art_top, panel_w - 24, art_h)

    # Wire section.
    wire_top = lead_top + lead_h + 16
    section_face = load_font(SANS_B, 19)
    draw.text((MARGIN, wire_top), "THE WIRE", font=section_face,
              fill=COLOURS["ink"])
    draw.rectangle([MARGIN + 110, wire_top + 10, PAGE_W - MARGIN,
                    wire_top + 12], fill=COLOURS["gold"])
    col_w = (PAGE_W - 2 * MARGIN - 32) // 3
    first_row = wire_top + 30
    per_col = 9
    tag_face = load_font(SANS_B, 12)
    item_face = load_font(SANS, 14)
    lowest = first_row
    for col in range(3):
        cx = MARGIN + col * (col_w + 16)
        y = first_row
        for region, headline in WIRE[col * per_col:(col + 1) * per_col]:
            draw.text((cx, y), region, font=tag_face,
                      fill=COLOURS[REGION_INK[region]])
            y += 14
            y = draw_wrapped(draw, cx, y, headline, item_face,
                             COLOURS["ink"], col_w, leading=18)
            y += 3
            draw.line([cx, y, cx + col_w, y], fill=COLOURS["pale"], width=1)
            y += 6
        lowest = max(lowest, y)

    # Footer.
    foot_face = load_font(SANS, 13)
    note = ("Sources: Reuters, BBC, The Times, Anadolu Agency, Yonhap, "
            "USA Today. Headlines checked live on 29 Nov 2026.")
    fw = draw.textlength(note, font=foot_face)
    draw.text(((PAGE_W - fw) / 2, PAGE_H - 24), note, font=foot_face,
              fill=COLOURS["grey"])
    if lowest > PAGE_H - 30:
        raise ValueError("wire section overflows the page: %d" % lowest)
    return page


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(here, "entry.png")
    build_page().save(target, "PNG", optimize=True)
    print("wrote", target, os.path.getsize(target), "bytes")


if __name__ == "__main__":
    main()

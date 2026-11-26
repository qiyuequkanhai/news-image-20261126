#!/usr/bin/env python3
"""Build the front-page image for The World Today - Thursday 26 November 2026.

Renders a 1024x1024 newspaper front page with Pillow (already installed on
this machine) and DejaVu fonts from the system font directory. The output is
fully deterministic: fixed strings, fixed layout, no timestamps, no random
input, so the same PNG bytes are produced on every run.

Usage:
    python3 tools/build_image.py
Writes entry.png next to the repository root (the directory above tools/).
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
OUT = os.path.join(REPO, "entry.png")

WIDTH, HEIGHT = 1024, 1024
PAPER = (255, 255, 255)
INK = (17, 17, 17)
RED = (139, 0, 0)
GREY = (90, 90, 90)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

MARGIN = 36
RIGHT = WIDTH - MARGIN
CONTENT = RIGHT - MARGIN


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that fit max_width pixels."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split(" ")
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill=INK, leading=None, align="left",
               width=None):
    """Draw lines of text; return the y coordinate just below the block."""
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in lines:
        if align == "center":
            lx = x + (width - draw.textlength(line, font=fnt)) / 2
        elif align == "right":
            lx = x + width - draw.textlength(line, font=fnt)
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, x0=MARGIN, x1=RIGHT, width=1):
    draw.line([(x0, y), (x1, y)], fill=INK, width=width)
    return y + width


def kicker(draw, y, text):
    fnt = font(SANS_BOLD, 14)
    draw.text((MARGIN, y), text, font=fnt, fill=RED)
    return y + 22


def headline(draw, y, text, size, max_width):
    fnt = font(SERIF_BOLD, size)
    lines = wrap(draw, text, fnt, max_width)
    return draw_lines(draw, MARGIN, y, lines, fnt,
                       leading=int(size * 1.18))


def body(draw, y, text, size, max_width, x=MARGIN):
    fnt = font(SERIF, size)
    lines = wrap(draw, text, fnt, max_width)
    return draw_lines(draw, x, y, lines, fnt, leading=int(size * 1.38))


def column(draw, x, y, width, kicker_text, head, head_size, text, body_size):
    fnt_k = font(SANS_BOLD, 13)
    draw.text((x, y), kicker_text, font=fnt_k, fill=RED)
    y += 21
    fnt_h = font(SERIF_BOLD, head_size)
    lines = wrap(draw, head, fnt_h, width)
    y = draw_lines(draw, x, y, lines, fnt_h, leading=int(head_size * 1.18))
    y += 6
    fnt_b = font(SERIF, body_size)
    lines = wrap(draw, text, fnt_b, width)
    y = draw_lines(draw, x, y, lines, fnt_b, leading=int(body_size * 1.38))
    return y


def build():
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    y = 22
    y = rule(draw, y, width=3)
    y += 8
    mast = font(SERIF_BOLD, 62)
    draw.text(((WIDTH - draw.textlength("THE WORLD TODAY", font=mast)) / 2,
               y), "THE WORLD TODAY", font=mast, fill=INK)
    y += 76
    y = rule(draw, y, width=1)
    y += 7
    fnt_date = font(SANS_BOLD, 15)
    draw.text((MARGIN, y), "THURSDAY, 26 NOVEMBER 2026", font=fnt_date,
              fill=INK)
    right_text = "THE DAY IN WORLD NEWS"
    draw.text((RIGHT - draw.textlength(right_text, font=fnt_date), y),
              right_text, font=fnt_date, fill=INK)
    y += 24
    y = rule(draw, y, width=3)

    # ---- Lead story: new U.S. tariffs -----------------------------------
    y += 10
    y = kicker(draw, y, "TRADE WAR - SECOND ACT  |  WASHINGTON")
    fnt_head = font(SERIF_BOLD, 44)
    head_lines = ["U.S. Unveils New Tariffs on 14",
                  "Trading Partners"]
    y = draw_lines(draw, MARGIN, y, head_lines, fnt_head, leading=50,
                   align="center", width=CONTENT)
    y += 6
    fnt_deck = font(SERIF_ITALIC, 19)
    deck = ("China faces 20%, rising to 40% if the truce lapses; India 25%, "
            "or 17% with a deal. Hearings begin 25 January.")
    deck_lines = wrap(draw, deck, fnt_deck, 880)
    y = draw_lines(draw, MARGIN + 36, y, deck_lines, fnt_deck, leading=24,
                   align="center", width=CONTENT - 72)
    y += 6
    y = body(draw, y,
             "The Trump administration proposed the duties on Wednesday "
             "under Section 301 of the Trade Act, accusing 14 economies of "
             "excess industrial capacity that harms American manufacturers. "
             "The rates, announced by U.S. Trade Representative Jamieson "
             "Greer, run from 15% to 35% and would not take effect before "
             "February.",
             17, CONTENT)
    y += 8

    # Tariff table
    box_top = y
    box_h = 78
    draw.rectangle([MARGIN, box_top, RIGHT, box_top + box_h], outline=INK,
                   width=1)
    fnt_th = font(SANS_BOLD, 12)
    header = "PROPOSED RATES - SECTION 301 (NET OF EXISTING DUTIES)"
    draw.text(((WIDTH - draw.textlength(header, font=fnt_th)) / 2,
               box_top + 6), header, font=fnt_th, fill=INK)
    draw.line([(MARGIN, box_top + 26), (RIGHT, box_top + 26)], fill=INK,
              width=1)
    rates = [("CHINA", "20%*"), ("INDIA", "25% / 17%"),
             ("VIETNAM", "35% / 20%"), ("EU", "15%"),
             ("JAPAN", "15%"), ("S. KOREA", "15%")]
    cell_w = CONTENT / 6.0
    fnt_c = font(SANS_BOLD, 12)
    fnt_r = font(SERIF_BOLD, 21)
    for i, (country, rate) in enumerate(rates):
        cx = MARGIN + i * cell_w
        if i:
            draw.line([(cx, box_top + 26), (cx, box_top + box_h)], fill=GREY,
                      width=1)
        draw.text((cx + (cell_w - draw.textlength(country, font=fnt_c)) / 2,
                   box_top + 31), country, font=fnt_c, fill=GREY)
        draw.text((cx + (cell_w - draw.textlength(rate, font=fnt_r)) / 2,
                   box_top + 48), rate, font=fnt_r, fill=INK)
    y = box_top + box_h + 4
    fnt_fn = font(SERIF_ITALIC, 13)
    footnote = ("* China rises to 40% if the U.S.-China trade truce expires "
                "on 10 January without a deal. Lower rates apply where "
                "trade deals are reached.")
    fn_lines = wrap(draw, footnote, fnt_fn, CONTENT)
    y = draw_lines(draw, MARGIN, y, fn_lines, fnt_fn, leading=17)
    y += 4
    y = rule(draw, y, width=2)

    # ---- Middle row: parade and Kyiv ------------------------------------
    y += 8
    mid_y = y
    col_w = (CONTENT - 30) / 2.0
    left_end = column(
        draw, MARGIN, mid_y, col_w,
        "NEW YORK - THANKSGIVING",
        "100th Macy's Parade Put Off by Storm - a First", 26,
        "The 100th Macy's Thanksgiving Day Parade was postponed from "
        "Thursday to Saturday, 28 November, as a nor'easter brought gusts "
        "of up to 60 mph to New York. It is the first weather postponement "
        "in the parade's 100 years; the march was last suspended in "
        "1942-44, during World War II. It now starts at 8:30 a.m. on "
        "Saturday.", 15)
    right_end = column(
        draw, MARGIN + col_w + 30, mid_y, col_w,
        "UKRAINE - WAR",
        "Missiles Hit Kyiv; Grain Ships Struck Near Odesa", 26,
        "Russian ballistic missiles struck Kyiv overnight, wounding seven "
        "people and hitting a shopping centre and two other buildings, "
        "Mayor Vitali Klitschko said. Two foreign grain ships carrying "
        "more than 100,000 tonnes were attacked near Odesa, and strikes "
        "across seven regions left at least 10 people injured.", 15)
    y = max(left_end, right_end) + 8
    y = rule(draw, y, width=2)

    # ---- Lower row: Gaza, North Korea, Egypt ----------------------------
    y += 8
    low_y = y
    col3_w = (CONTENT - 48) / 3.0
    ends = []
    ends.append(column(
        draw, MARGIN, low_y, col3_w,
        "GAZA",
        "Nine Killed in Gaza as Ceasefire Frays", 20,
        "Israeli strikes and gunfire killed at least nine Palestinians "
        "overnight, medics said, including Hamas-appointed deputy education "
        "minister Khaled Abu Nada and his wife in Deir al-Balah. It was a "
        "third straight night of strikes despite a year-old ceasefire.", 13))
    ends.append(column(
        draw, MARGIN + col3_w + 24, low_y, col3_w,
        "NORTH KOREA",
        "Kim Vows to Build More Nuclear Weapons", 20,
        "Kim Jong Un inspected two nuclear-material plants - one newly "
        "opened, one being expanded - and called wider deployment of "
        "tactical nuclear arms 'crucial and urgent', days after ignoring "
        "President Trump's offer to meet.", 13))
    ends.append(column(
        draw, MARGIN + 2 * (col3_w + 24), low_y, col3_w,
        "EGYPT",
        "Tanker Fire Near Cairo Kills 31", 20,
        "A fuel tanker overturned and caught fire above a tunnel in Giza's "
        "Warraq district, killing at least 31 people and injuring 21, "
        "Egyptian authorities said. Twenty-seven vehicles, including cars "
        "and motorcycles, were charred.", 13))
    y = max(ends) + 8
    y = rule(draw, y, width=2)

    # ---- In brief + sources ----------------------------------------------
    y += 8
    fnt_b = font(SERIF, 14)
    fnt_b_bold = font(SANS_BOLD, 14)
    brief = ("FedEx MD-11 cargo jet overruns a runway at Miami airport  -  "
             "U.S. court blocks a new birthright-citizenship order  -  "
             "India marks 18 years since the 26/11 Mumbai attacks; 166 "
             "victims remembered.")
    label = "IN BRIEF:  "
    label_w = draw.textlength(label, font=fnt_b_bold)
    draw.text((MARGIN, y), label, font=fnt_b_bold, fill=RED)
    brief_lines = wrap(draw, brief, fnt_b, CONTENT - label_w)
    y = draw_lines(draw, MARGIN + label_w, y, brief_lines, fnt_b, leading=19)
    y += 5
    y = rule(draw, y, width=1)
    y += 5
    fnt_src = font(SANS, 12)
    src = "Sources: Reuters, AP, CNN, Al Jazeera, USTR  -  Thursday 26 November 2026"
    draw.text(((WIDTH - draw.textlength(src, font=fnt_src)) / 2, y), src,
              font=fnt_src, fill=GREY)

    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    build()

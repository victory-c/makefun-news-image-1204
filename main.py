"""Render the December 4, 2026 edition to the make.fun output directory."""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True

from illustration import CREAM, FOAM, RUST, SEA, spot, tanker
from lettering import Font
from raster import Canvas, rgb

PAPER = rgb("fbf3e5")
INK = rgb("1d3237")
MUTED = rgb("445957")
RULE = rgb("c7c5af")
VERMILION = rgb("a63d25")

# Place, headline, follow-up, illustration, color.
STORIES = (
    ("GAZA / HUMANITARIAN", ("Winter floods", "swamp Gaza camps"),
     ("UN chief calls for aid access", "as storms destroy shelters."), "tent", "d6e5dd"),
    ("NORTH KOREA / DIPLOMACY", ("Kim Jong Un", "back from China"),
     ("He met Xi Jinping on his", "first state visit to China."), "train", "e9dfc2"),
    ("ETHIOPIA / POLITICS", ("Abiy set to become", "Ethiopia's president"),
     ("Parliament sets Dec. 8 for", "the constitutional overhaul."), "parliament", "e9dfc2"),
    ("UNITED STATES / ECONOMY", ("U.S. sheds", "6,000 jobs"),
     ("November payrolls fell as", "unemployment dipped to 4.0%."), "jobs", "ecd8ca"),
    ("RUSSIA / UKRAINE WAR", ("Russia summons", "UK, French envoys"),
     ("London and Paris say an alleged", "Ukraine war transcript is fake."), "document", "e1dfd2"),
    ("URUGUAY / TRADE", ("Mercosur meets", "amid trade rift"),
     ("Lula and Milei differ on letting", "members strike their own deals."), "summit", "d6e5dd"),
)


def render():
    c = Canvas(1024, 1024, PAPER)
    serif = Font(ROOT / "fonts" / "DejaVuSerif-Bold.ttf")
    sans = Font(ROOT / "fonts" / "DejaVuSans.ttf")
    bold = Font(ROOT / "fonts" / "DejaVuSans-Bold.ttf")

    def text(font, label, x, y, size, color=INK, spacing=0, limit=None):
        if limit is not None:
            assert font.width(label, size, spacing) <= limit, label
        font.draw(c, label, x, y, size, color, spacing)

    c.rect(34, 27, 956, 5, INK)
    text(bold, "WORLD NEWS", 37, 61, 21, VERMILION, 2.3)
    edition = "FRIDAY  /  4 DECEMBER 2026"
    text(bold, edition, 990 - bold.width(edition, 27, 1.3), 63, 27, INK, 1.3)
    text(serif, "The World Brief", 33, 149, 92, INK, -2.3, 956)
    c.rect(34, 168, 956, 2, INK)

    c.rect(34, 184, 956, 263, SEA)
    c.rect(34, 184, 6, 263, RUST)
    tanker(c, 666, 194)
    text(bold, "STRAIT OF HORMUZ / SHIPPING", 59, 223, 19, FOAM, 1.2)
    text(serif, "Iran says 3 tankers", 55, 283, 49, CREAM, -.65, 610)
    text(serif, "hit mines in Hormuz", 55, 338, 49, CREAM, -.65, 607)
    text(sans, "The claim remains unverified. Tehran also", 60, 386, 24, CREAM, limit=600)
    text(sans, "hosts trade talks under a U.S. naval blockade.", 60, 415, 24, CREAM, limit=600)

    for index, (label, headline, copy, icon, tint) in enumerate(STORIES):
        x = 36 + (index % 2) * 488
        y = 471 + (index // 2) * 171
        c.rect(x, y, 464, 1, RULE)
        text(bold, label, x, y + 25, 16, VERMILION, 1.1, 375)
        for line, words in enumerate(headline):
            text(serif, words, x - 1, y + 64 + 37 * line, 35, INK, -.65, 383)
        for line, words in enumerate(copy):
            text(sans, words, x, y + 132 + 25 * line, 22, INK, limit=448)
        spot(c, icon, x + 396, y + 33, rgb(tint), INK)

    c.rect(511, 471, 1, 500, RULE)
    c.rect(34, 981, 956, 2, INK)
    text(bold, "REPORTING: AP / REUTERS / AL JAZEERA / ABAY TIMES / U.S. BLS",
         36, 1005, 13, MUTED, 1.1)
    return c.png()


if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.png").write_bytes(render())

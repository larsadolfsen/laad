"""The four built-in text/caption designs.

Each design is expressed as a factory that, given the video height, returns the
Advanced SubStation Alpha (ASS) style fields used to render captions and text
overlays. ASS gives us full control over font, colour, outline, and boxed
backgrounds — the same knobs CapCut exposes for its caption presets.

ASS colours are &HAABBGGRR (alpha, blue, green, red). Alpha 00 = opaque.
"""
from __future__ import annotations

from .config import FONT_NAME

WHITE = "&H00FFFFFF"
BLACK = "&H00000000"
YELLOW = "&H0000FFFF"
BOX_BLACK = "&H80000000"  # semi-transparent black box

# Public metadata surfaced to the UI.
DESIGNS = [
    {
        "id": "clean",
        "name": "Clean",
        "description": "White text, crisp black outline. The classic subtitle look.",
    },
    {
        "id": "boxed",
        "name": "Boxed",
        "description": "White text on a rounded dark box. The TikTok default.",
    },
    {
        "id": "pop",
        "name": "Pop",
        "description": "Big bold yellow with a heavy outline. High-energy, MrBeast-style.",
    },
    {
        "id": "minimal",
        "name": "Minimal",
        "description": "Thin white text with a soft shadow. Understated and elegant.",
    },
]

DESIGN_IDS = {d["id"] for d in DESIGNS}


def style_fields(design: str, height: int) -> dict:
    """Return ASS V4+ style fields for a design, scaled to the video height."""
    h = max(height, 1)

    if design == "boxed":
        return {
            "fontsize": round(h * 0.055),
            "primary": WHITE,
            "outline_colour": BLACK,
            "back_colour": BOX_BLACK,
            "bold": -1,
            "border_style": 3,   # opaque box
            "outline": round(h * 0.010),  # doubles as box padding
            "shadow": 0,
        }
    if design == "pop":
        return {
            "fontsize": round(h * 0.072),
            "primary": YELLOW,
            "outline_colour": BLACK,
            "back_colour": BLACK,
            "bold": -1,
            "border_style": 1,   # outline + shadow
            "outline": max(round(h * 0.008), 3),
            "shadow": 2,
        }
    if design == "minimal":
        return {
            "fontsize": round(h * 0.048),
            "primary": WHITE,
            "outline_colour": BLACK,
            "back_colour": BLACK,
            "bold": 0,
            "border_style": 1,
            "outline": 1,
            "shadow": 3,  # soft drop shadow
        }
    # default: clean
    return {
        "fontsize": round(h * 0.058),
        "primary": WHITE,
        "outline_colour": BLACK,
        "back_colour": BLACK,
        "bold": -1,
        "border_style": 1,
        "outline": max(round(h * 0.006), 2),
        "shadow": 1,
    }


def style_line(name: str, design: str, height: int) -> str:
    f = style_fields(design, height)
    # Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour,
    # OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX,
    # ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL,
    # MarginR, MarginV, Encoding
    return (
        f"Style: {name},{FONT_NAME},{f['fontsize']},{f['primary']},{WHITE},"
        f"{f['outline_colour']},{f['back_colour']},{f['bold']},0,0,0,100,100,0,0,"
        f"{f['border_style']},{f['outline']},{f['shadow']},5,20,20,20,1"
    )

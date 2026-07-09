"""Central configuration for ReelSmith.

Everything is driven by environment variables so the app stays portable across
machines. Sensible defaults mean it runs out of the box after `pip install`.
"""
from __future__ import annotations

import os
from pathlib import Path

# Root data directory where per-project working files live.
DATA_DIR = Path(os.environ.get("REELSMITH_DATA", Path(__file__).resolve().parent.parent / "data"))
PROJECTS_DIR = DATA_DIR / "projects"

# Local Whisper model used for AI captions. "base" is a good speed/quality
# balance on CPU; bump to "small"/"medium" for better accuracy if you have the
# horsepower. Downloaded automatically on first use.
WHISPER_MODEL = os.environ.get("REELSMITH_WHISPER_MODEL", "base")
WHISPER_DEVICE = os.environ.get("REELSMITH_WHISPER_DEVICE", "cpu")
WHISPER_COMPUTE = os.environ.get("REELSMITH_WHISPER_COMPUTE", "int8")

# rembg model for AI masking / background removal.
REMBG_MODEL = os.environ.get("REELSMITH_REMBG_MODEL", "u2net")

# Font used for burned-in captions and text overlays. Must be installed on the
# system (fontconfig resolves it). On Linux install msttcorefonts for "Arial",
# or set this to a font you have, e.g. "DejaVu Sans".
FONT_NAME = os.environ.get("REELSMITH_FONT", "Arial")

# Claude integration is optional. If no key is present, Claude-powered features
# return a friendly error and everything else keeps working.
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")
CLAUDE_MODEL = os.environ.get("REELSMITH_CLAUDE_MODEL", "claude-opus-4-8")

# Binaries. Override if ffmpeg isn't on PATH.
FFMPEG = os.environ.get("REELSMITH_FFMPEG", "ffmpeg")
FFPROBE = os.environ.get("REELSMITH_FFPROBE", "ffprobe")


def ensure_dirs() -> None:
    PROJECTS_DIR.mkdir(parents=True, exist_ok=True)


def project_dir(project_id: str) -> Path:
    return PROJECTS_DIR / project_id

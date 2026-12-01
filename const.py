import json
import os
import shutil
import sys
from typing import Any

from PIL import Image, ImageDraw, ImageFont

from utils.platform_utils import find_vlc, get_cache_dir


def get_resource_path(relative_path: str) -> str:
    if getattr(sys, "frozen", False):
        base_path = getattr(sys, "_MEIPASS", os.path.dirname(__file__))
    else:
        base_path = os.path.dirname(__file__)
    return os.path.join(base_path, relative_path)


CONFIG_PATH = get_resource_path("config.json")

DEFAULT_VLC_PATH = find_vlc()

DEFAULT_CONFIG: dict[str, Any] = {
    "movie_folders": [],
    "show_folders": [],
    "media_player": DEFAULT_VLC_PATH or "vlc",
    "speed": 1.0,
}

if os.path.exists(CONFIG_PATH):
    with open(CONFIG_PATH) as f:
        CONFIG = json.load(f)
else:
    CONFIG = DEFAULT_CONFIG  # pyright: ignore[reportConstantRedefinition]

RETRY_AMOUNT = 5
RETRY_DELAY = 5.0

MOVIE_FOLDERS: list[str] = CONFIG.get("movie_folders", [])  # pyright: ignore[reportAssignmentType]
SHOW_FOLDERS: list[str] = CONFIG.get("show_folders", [])  # pyright: ignore[reportAssignmentType]
PLAY_SPEED: float = CONFIG.get("speed", 1.0)  # pyright: ignore[reportAssignmentType]

CACHE_DIR = get_cache_dir()
CACHE_VERSION = "0.2.2"


def _resolve_media_player(configured: Any) -> str:
    if isinstance(configured, str) and configured:
        if os.path.exists(configured) or shutil.which(configured):
            return configured
    return DEFAULT_VLC_PATH or "vlc"


MEDIA_PLAYER: str = _resolve_media_player(CONFIG.get("media_player", DEFAULT_VLC_PATH))  # pyright: ignore[reportAssignmentType]

VIDEO_EXTENTIONS = (
    ".avi",
    ".mov",
    ".mp4",
    ".wmv",
    ".flv",
    ".mkv",
    ".webm",
    ".mpg",
    ".mpeg",
    ".avchd",
    ".mts",
    ".3pg",
    ".ogv",
)
SUBTITLE_EXTENTIONS = (
    ".sub",
    ".srt",
    ".ssa",
    ".ass",
    ".jss",
    ".SAMI",
    ".txt",
    ".idx",
    ".usf",
    ".ogm",
    ".ogg",
)

UNKNOWN_POSTER = Image.new("RGB", (300, 440), color="black")
_unknown_poster_draw = ImageDraw.Draw(UNKNOWN_POSTER)
_unknown_poster_font = ImageFont.load_default(size=128)
_unknown_poster_text_bbox = _unknown_poster_draw.textbbox((0, 0), "?", font=_unknown_poster_font)
_unknown_poster_text_width = _unknown_poster_text_bbox[2] - _unknown_poster_text_bbox[0]
_unknown_poster_text_height = _unknown_poster_text_bbox[3] - _unknown_poster_text_bbox[1]
_unknown_poster_x = (300 - _unknown_poster_text_width) / 2
_unknown_poster_y = (440 - _unknown_poster_text_height) / 2
if "text_bbox" in locals():
    _unknown_poster_x -= _unknown_poster_text_bbox[0]
    _unknown_poster_y -= _unknown_poster_text_bbox[1]
_unknown_poster_draw.text((_unknown_poster_x, _unknown_poster_y), "?", fill="white", font=_unknown_poster_font)

ASSETS_FOLDER = get_resource_path("assets")
STYLES_FOLDER = get_resource_path("styles")

SETTINGS_ICON_PATH = os.path.join(ASSETS_FOLDER, "settings.svg")
UP_ARROW_PATH = os.path.join(ASSETS_FOLDER, "arrow-up.svg")
DOWN_ARROW_PATH = os.path.join(ASSETS_FOLDER, "arrow-down.svg")
SPIN_UP_ARROW_PATH = os.path.join(ASSETS_FOLDER, "spin-arrow-up.svg")
SPIN_DOWN_ARROW_PATH = os.path.join(ASSETS_FOLDER, "spin-arrow-down.svg")
REFRESH_ICON_PATH = os.path.join(ASSETS_FOLDER, "refresh.svg")
COPY_ICON_PATH = os.path.join(ASSETS_FOLDER, "copy.svg")
TRASH_ICON_PATH = os.path.join(ASSETS_FOLDER, "trash.svg")
FOLDER_ICON_PATH = os.path.join(ASSETS_FOLDER, "folder.svg")
ADD_FOLDER_ICON_PATH = os.path.join(ASSETS_FOLDER, "add-folder.svg")
STYLESHEET_PATH = os.path.join(STYLES_FOLDER, "style.qss")

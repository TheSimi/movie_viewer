import os
import shutil
import stat
import subprocess
import sys
from collections.abc import Callable
from typing import Any

from services.logger import logger

IS_WINDOWS = sys.platform.startswith("win")
IS_LINUX = sys.platform.startswith("linux")


def get_cache_dir() -> str:
    if IS_WINDOWS:
        base = os.getenv("LOCALAPPDATA")
        assert base
        return os.path.join(base, "movie_viewer", ".cache")

    base = os.path.join(os.path.expanduser("~"), ".cache")
    return os.path.join(base, "movie_viewer", ".cache")


def _clear_readonly_flag(path: str) -> None:
    """
    Windows keeps a read-only attribute that must be cleared before deletion.

    On Linux, however, chmod is not needed here, and using it would break shutil.rmtree.
    """
    if IS_LINUX:
        return
    if IS_WINDOWS:
        try:
            os.chmod(path, stat.S_IWUSR)
        except OSError:
            pass


def find_vlc() -> str | None:
    candidates: list[str]
    if IS_WINDOWS:
        candidates = [
            r"C:\Program Files\VideoLAN\VLC\vlc.exe",
            r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe",
        ]
    else:
        candidates = []
        which = shutil.which("vlc")
        if which:
            candidates.append(which)
        candidates.extend(["/usr/bin/vlc", "/usr/local/bin/vlc", "/snap/bin/vlc"])

    for path in candidates:
        if os.path.exists(path):
            return path
    return None


def is_path_vlc(media_player: str | None) -> bool:
    if not media_player:
        return False
    return "vlc" in os.path.basename(media_player.replace("\\", "/")).lower()


def has_extension(filename: str, extensions: tuple[str, ...]) -> bool:
    return any(filename.lower().endswith(extension.lower()) for extension in extensions)


def _xdg_open(path: str) -> None:
    if shutil.which("xdg-open"):
        subprocess.Popen(["xdg-open", path])
        return
    logger.warning(f"xdg-open was not found, cannot open {path}")


def open_path(path: str) -> None:
    if IS_WINDOWS:
        startfile: Callable[[str], Any] | None = getattr(os, "startfile", None)
        if startfile is not None:
            startfile(path)
            return
    _xdg_open(path)


def open_in_file_manager(path: str) -> None:
    if IS_WINDOWS:
        subprocess.Popen(f'explorer /select,"{path}"')
        return

    target = path if os.path.isdir(path) else os.path.dirname(path)
    _xdg_open(target)

"""Small helpers that hide the differences between Windows and Linux."""

import os
import shutil
import subprocess
import sys

IS_WINDOWS = sys.platform.startswith("win")
IS_LINUX = sys.platform.startswith("linux")


def get_cache_dir() -> str:
    """Return a writable per-user cache directory for the current platform."""
    if IS_WINDOWS:
        base = os.getenv("LOCALAPPDATA") or os.path.expanduser("~")
        return os.path.join(base, "movie_viewer", ".cache")

    base = os.getenv("XDG_CACHE_HOME") or os.path.join(os.path.expanduser("~"), ".cache")
    return os.path.join(base, "movie_viewer", ".cache")


def _vlc_candidates() -> list[str]:
    if IS_WINDOWS:
        return [
            r"C:\Program Files\VideoLAN\VLC\vlc.exe",
            r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe",
        ]

    candidates: list[str] = []
    which = shutil.which("vlc")
    if which:
        candidates.append(which)
    candidates.extend(["/usr/bin/vlc", "/usr/local/bin/vlc", "/snap/bin/vlc"])
    return candidates


def find_vlc() -> str | None:
    """Return the path of an installed VLC executable, if one can be found."""
    for path in _vlc_candidates():
        if os.path.exists(path):
            return path
    return None


def is_vlc(media_player: str | None) -> bool:
    if not media_player:
        return False
    return os.path.basename(media_player).lower() in ("vlc", "vlc.exe")


def has_extension(filename: str, extensions: tuple[str, ...]) -> bool:
    """Case-insensitive extension check (Linux file systems are case-sensitive)."""
    lowered = filename.lower()
    return any(lowered.endswith(extension.lower()) for extension in extensions)


def build_player_command(media_player: str, files: list[str], speed: float) -> list[str]:
    """Build a Popen argument list for the given media player and speed."""
    command = [media_player, *files]
    if is_vlc(media_player):
        command.extend([f"--rate={speed}", "--play-and-exit"])
    return command


def open_path(path: str) -> None:
    """Open a file or folder with the system default application."""
    if IS_WINDOWS:
        startfile = getattr(os, "startfile", None)
        if startfile is not None:
            startfile(path)
            return
    subprocess.Popen(["xdg-open", path])


def reveal_in_file_manager(path: str) -> None:
    """Show a file or folder in the system file manager."""
    if IS_WINDOWS:
        subprocess.Popen(f'explorer /select,"{path}"')
        return

    # Linux file managers have no portable "select this file" command, so open
    # the containing folder instead.
    target = path if os.path.isdir(path) else os.path.dirname(path)
    subprocess.Popen(["xdg-open", target or path])

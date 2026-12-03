from PyQt6.QtWidgets import QApplication

from utils.file_utils import is_path_vlc


def copy_text(text: str) -> None:
    clipboard = QApplication.clipboard()
    if clipboard:
        clipboard.setText(text)


def build_player_command(media_player: str, files: list[str], speed: float) -> list[str]:
    command = [media_player, *files]
    if is_path_vlc(media_player):
        command.extend([f"--rate={speed}", "--play-and-exit"])
    return command

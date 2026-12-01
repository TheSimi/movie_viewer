from utils.platform_utils import build_player_command, has_extension, is_vlc


def test_has_extension_is_case_insensitive():
    assert has_extension("Movie.MKV", (".mkv", ".mp4"))
    assert has_extension("Movie.mp4", (".mkv", ".mp4"))
    assert not has_extension("Movie.txt", (".mkv", ".mp4"))


def test_is_vlc():
    assert is_vlc("vlc")
    assert is_vlc(r"C:\Program Files\VideoLAN\VLC\vlc.exe")
    assert is_vlc("/usr/bin/vlc")
    assert not is_vlc("mpv")
    assert not is_vlc(None)


def test_build_player_command_for_vlc():
    command = build_player_command("/usr/bin/vlc", ["/movies/a.mkv"], 1.5)
    assert command == ["/usr/bin/vlc", "/movies/a.mkv", "--rate=1.5", "--play-and-exit"]


def test_build_player_command_for_other_players():
    command = build_player_command("mpv", ["/movies/a.mkv"], 1.5)
    assert command == ["mpv", "/movies/a.mkv"]

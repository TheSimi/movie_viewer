#!/usr/bin/env bash
set -euo pipefail

uv sync --no-dev --group pyinstaller

read -r -p "Delete the build and dist folders? [y/N] " delete_folders || delete_folders=""
case "$delete_folders" in
    [yY]|[yY][eE][sS])
        rm -rf build dist
        ;;
esac
uv run pyinstaller --onedir -n "movie_viewer" --noconsole --icon="assets/icon.png" --add-data "styles:styles" --add-data "assets:assets" main.py

cp config.json dist/movie_viewer/_internal/config.json 2>/dev/null || true

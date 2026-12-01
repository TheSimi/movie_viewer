#!/usr/bin/env bash
set -euo pipefail

pip install uv

uv sync --no-dev --group pyinstaller

echo "It is recommended that you manually delete the dist and build folders now"
rm -rf build dist
uv run pyinstaller --onedir -n "movie_viewer" --noconsole --icon="assets/icon.png" --add-data "styles:styles" --add-data "assets:assets" main.py

cp config.json dist/movie_viewer/_internal/config.json 2>/dev/null || true

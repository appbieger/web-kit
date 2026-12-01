#!/bin/bash
# Builds a static site with the shared legal texts into a temporary folder and serves it.
# Usage: preview.sh [SITE_DIR] [PORT]
set -euo pipefail
kit=$(cd "$(dirname "$0")/.." && pwd)
site=$(cd "${1:-.}" && pwd)
port=${2:-8000}
out=$(mktemp -d)
rsync -a --exclude '.*' --exclude 'README.md' --exclude 'CLAUDE.md' --exclude 'node_modules' "$site/" "$out/"
python3 "$kit/scripts/insert-legal.py" "$out" "$kit/legal"
echo "Preview: http://localhost:$port/"
cd "$out" && python3 -m http.server "$port"

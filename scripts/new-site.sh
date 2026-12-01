#!/bin/bash
# Creates a new product landing page from template/ and fills in the placeholders.
# Usage: scripts/new-site.sh --name NAME --app-repo OWNER/REPO --url URL \
#          --tagline-de TEXT --tagline-en TEXT --description-de TEXT --description-en TEXT \
#          [--accent HEX --accent-dark HEX] TARGET_DIR
set -euo pipefail
kit=$(cd "$(dirname "$0")/.." && pwd)
name="" app_repo="" url="" tagline_de="" tagline_en="" description_de="" description_en=""
accent="#0a6fd6" accent_dark="#4da3ff"
while [[ $# -gt 1 ]]; do
  case $1 in
    --name) name=$2; shift 2 ;;
    --app-repo) app_repo=$2; shift 2 ;;
    --url) url=$2; shift 2 ;;
    --tagline-de) tagline_de=$2; shift 2 ;;
    --tagline-en) tagline_en=$2; shift 2 ;;
    --description-de) description_de=$2; shift 2 ;;
    --description-en) description_en=$2; shift 2 ;;
    --accent) accent=$2; shift 2 ;;
    --accent-dark) accent_dark=$2; shift 2 ;;
    *) echo "Unknown option: $1" >&2; exit 1 ;;
  esac
done
target=${1:-}
if [[ -z $name || -z $app_repo || -z $url || -z $tagline_de || -z $tagline_en || -z $description_de || -z $description_en || -z $target ]]; then
  sed -n '2,5p' "$0" >&2; exit 1
fi
if [[ -e $target && -n $(ls -A "$target" | grep -v '^\.git$' || true) ]]; then
  echo "$target isn't empty." >&2; exit 1
fi
[[ $url == */ ]] || url="$url/"
host=${url#https://}; host=${host%/}

mkdir -p "$target"
cp -R "$kit/template/." "$target/"

export NAME="$name" REPO_URL="https://github.com/$app_repo" URL="$url" HOST="$host" \
  TAGLINE_DE="$tagline_de" TAGLINE_EN="$tagline_en" DESCRIPTION_DE="$description_de" \
  DESCRIPTION_EN="$description_en" ACCENT="$accent" ACCENT_DARK="$accent_dark" YEAR=$(date +%Y)
find "$target" -type f \( -name '*.html' -o -name '*.css' -o -name '*.md' -o -name '*.txt' -o -name '*.xml' \) -print0 |
  xargs -0 perl -pi -e 'for my $k (qw(NAME REPO_URL URL HOST TAGLINE_DE TAGLINE_EN DESCRIPTION_DE DESCRIPTION_EN ACCENT_DARK ACCENT YEAR)) { s/\{\{$k\}\}/$ENV{$k}/g }'

echo "Created $target. Still to fill in:"
grep -rn '{{TODO}}' "$target" | sed 's/^/  /' || true
cat <<NEXT

Next steps:
  1. Replace assets/icon.svg with the app icon and fill in the features.
  2. Preview: $kit/scripts/preview.sh $target
  3. In the repository settings, set Pages > Source to "GitHub Actions". For a custom domain, see STANDARDS.md, section Deployment.
  4. Point the app's fastlane marketing_url, support_url, and privacy_url to $url.
NEXT

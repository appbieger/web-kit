#!/usr/bin/env python3
"""Replace web-kit legal markers in built HTML with the shared texts from legal/.

A page marks the spot like this:

    <!-- web-kit:legal impressum.de -->
    <p>Placeholder shown in a local preview.</p>
    <!-- /web-kit:legal -->

Everything between the two comments is replaced with legal/impressum.de.html.
In the shared text, {{site}} becomes the content of <meta name="web-kit:site">.

Usage: insert-legal.py SITE_DIR LEGAL_DIR
"""
import pathlib
import re
import sys

MARKER = re.compile(
    r"<!-- web-kit:legal (?P<name>[\w.-]+) -->.*?<!-- /web-kit:legal -->", re.DOTALL
)
SITE_NAME = re.compile(r'<meta name="web-kit:site" content="([^"]+)"')


def main() -> int:
    site_dir, legal_dir = (pathlib.Path(arg) for arg in sys.argv[1:3])
    errors = 0
    for page in sorted(site_dir.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        if "web-kit:legal" not in html:
            continue
        name_match = SITE_NAME.search(html)
        site = name_match.group(1) if name_match else ""

        def replace(match: re.Match) -> str:
            nonlocal errors
            fragment = legal_dir / f"{match.group('name')}.html"
            if not fragment.exists():
                print(f"::error file={page}::Unknown legal text {match.group('name')}")
                errors += 1
                return match.group(0)
            return fragment.read_text(encoding="utf-8").replace("{{site}}", site).strip()

        page.write_text(MARKER.sub(replace, html), encoding="utf-8")
        print(f"Inserted legal texts into {page.relative_to(site_dir)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

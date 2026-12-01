#!/usr/bin/env python3
"""Replace web-kit legal markers in built HTML with the shared texts from legal/.

A page marks the spot like this:

    <!-- web-kit:legal impressum.de -->
    <p>Placeholder shown in a local preview.</p>
    <!-- /web-kit:legal -->

Everything between the two comments is replaced with legal/impressum.de.html.

The texts contain placeholders that come from legal/operators.json and from the page:
- {{site}}: content of <meta name="web-kit:site">
- {{name}}, {{street}}, {{city}}: the operator selected with <meta name="web-kit:operator">
  (default: the "default" entry in operators.json)
- {{tel_reversed}}, {{tel_display_reversed}}, {{email_user_reversed}},
  {{email_domain_reversed}}, {{email_spelled}}: contact details for contact-protect.js

Usage: insert-legal.py SITE_DIR LEGAL_DIR
"""
import html
import json
import pathlib
import re
import sys

MARKER = re.compile(
    r"<!-- web-kit:legal (?P<name>[\w.-]+) -->.*?<!-- /web-kit:legal -->", re.DOTALL
)


def meta(page: str, name: str) -> str | None:
    match = re.search(rf'<meta name="web-kit:{name}" content="([^"]+)"', page)
    return html.unescape(match.group(1)) if match else None


def values(config: dict, operator_key: str, site: str) -> dict:
    operator = config["operators"][operator_key]
    user, domain = operator["email"].split("@")
    return {
        "site": site,
        "name": html.escape(operator["name"]),
        "street": html.escape(config["address"]["street"]),
        "city": html.escape(config["address"]["city"]),
        "tel_reversed": config["phone"]["international"][::-1],
        "tel_display_reversed": config["phone"]["display"][::-1],
        "email_user_reversed": user[::-1],
        "email_domain_reversed": domain[::-1],
        "email_spelled": f"{user} (at) {domain.replace('.', ' (punkt) ')}",
    }


def main() -> int:
    site_dir, legal_dir = (pathlib.Path(arg) for arg in sys.argv[1:3])
    config = json.loads((legal_dir / "operators.json").read_text(encoding="utf-8"))
    errors = 0
    for page in sorted(site_dir.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        if "web-kit:legal" not in text:
            continue
        operator_key = meta(text, "operator") or config["default"]
        if operator_key not in config["operators"]:
            print(f"::error file={page}::Unknown operator {operator_key}")
            errors += 1
            continue
        fields = values(config, operator_key, meta(text, "site") or "")

        def replace(match: re.Match) -> str:
            nonlocal errors
            fragment = legal_dir / f"{match.group('name')}.html"
            if not fragment.exists():
                print(f"::error file={page}::Unknown legal text {match.group('name')}")
                errors += 1
                return match.group(0)
            content = fragment.read_text(encoding="utf-8")
            for key, value in fields.items():
                content = content.replace("{{" + key + "}}", value)
            leftover = re.findall(r"\{\{\w+\}\}", content)
            if leftover:
                print(f"::error file={page}::Unfilled placeholders {leftover}")
                errors += 1
            return content.strip()

        page.write_text(MARKER.sub(replace, text), encoding="utf-8")
        print(f"Inserted legal texts into {page.relative_to(site_dir)} ({operator_key})")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

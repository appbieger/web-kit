# web-kit

Shared standards, legal texts, and the GitHub Pages pipeline for appbieger websites. Sites reference this repository instead of copying files, so a fix here reaches every site.

## What's inside

| Path | Purpose |
| --- | --- |
| `STANDARDS.md` | The rules every site follows. Each site's `CLAUDE.md` links here. |
| `.github/workflows/pages.yml` | Reusable workflow: build (static, npm, or Jekyll), insert legal texts, validate, check links, Lighthouse, deploy. |
| `legal/` | Impressum, privacy policy, the controller block for own privacy policies, and `operators.json` with the operator profiles. |
| `scripts/new-site.sh` | Creates a product landing page from `template/`. |
| `scripts/preview.sh` | Serves a static site locally with the legal texts. |
| `scripts/insert-legal.py` | Replaces the legal markers in built HTML. |
| `template/` | Landing page in German and English, legal pages, styles, caller workflow, `CLAUDE.md`. |

## Start a new site

```sh
scripts/new-site.sh \
  --name "WellenBieger" \
  --app-repo appbieger/wellenbieger-app \
  --url https://appbieger.github.io/wellenbieger-web/ \
  --tagline-de "Dein Internet-Traffic, live in der Menüleiste" \
  --tagline-en "Your internet traffic, live in the menu bar" \
  --description-de "…" --description-en "…" \
  ../wellenbieger-web
```

Then set **Settings > Pages > Source** to **GitHub Actions** in the site repository.

## Use the workflow in an existing site

```yaml
on:
  push:
permissions:
  contents: read
  actions: read
  pages: write
  id-token: write
jobs:
  pages:
    uses: appbieger/web-kit/.github/workflows/pages.yml@v1
    with:
      type: jekyll              # static (default), npm, or jekyll
      source: site              # folder with the sources
      prepare-command: npm run images:add-dimensions   # optional, runs after npm ci
      check-lighthouse: false   # until the site meets the thresholds
```

To use the shared legal texts, put the markers into the site's `impressum.html` and `datenschutz.html`:

```html
<!-- web-kit:legal impressum.de -->
<p>Shown only in a local preview without web-kit.</p>
<!-- /web-kit:legal -->
```

## Versioning

Tag releases as `v1.0.0`, `v1.1.0`, and so on, and move the major tag `v1` to the newest compatible release. A breaking change gets `v2` and an ADR in `docs/adr/`.

## License

The code is MIT licensed. The legal texts in `legal/` are for appbieger sites only.

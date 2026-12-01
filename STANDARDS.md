# Website standards

The single source of truth for how appbieger builds and publishes websites on GitHub Pages. Every site repository links to this file from its `CLAUDE.md`. Change a rule here, not in a site.

Version: 1.0.0 (2026-12-01).

## Scope

- Applies to every appbieger website on GitHub Pages: product landing pages, company sites, and personal sites.
- New sites follow every rule from the start. Existing sites adopt the shared workflow and legal pages first and the rest when they're changed anyway.

## Technology

- New sites are plain HTML, one `styles.css`, and one `tokens.css` for colors, type, and spacing. No build step, no framework, no npm.
- JavaScript only where a page needs it, without libraries. The page works without JavaScript, except for revealing contact details.
- Existing sites may keep npm or Jekyll. The shared workflow builds all three.
- Fonts and images are served from the site itself. No CDN, no Google Fonts.

## Privacy

- No cookies, no analytics, no tracking pixels, and no embedded third-party content (videos, maps, social widgets).
- No contact forms. Contact goes through email, or through GitHub Issues for products.
- Email addresses and phone numbers appear only through `contact-protect.js`, never as plain text in the HTML.

## Legal pages

- Every site has `impressum.html` and `datenschutz.html`, linked from the footer of every page.
- Their content comes from `legal/` in this kit. The shared workflow inserts it at build time, so the operator's details exist in one place only.
- `legal/operators.json` holds the address, the phone number, and one profile per operator: `appbieger` for product and company sites (default) and `tomforde` for the personal site. A page selects its profile with `<meta name="web-kit:operator" content="tomforde">`.
- A site that needs its own privacy policy, for example because of an approved exception, still takes the controller's contact details from `legal/verantwortlicher.de.html`.
- English pages link to the German legal pages, labeled "Legal notice" and "Privacy policy".
- The texts in `legal/` are reviewed by the operator. Claude doesn't change their legal meaning without being asked.

## Language and writing

- Product pages exist in German (`/`) and English (`/en/`). Company and personal sites may be German only.
- Every page sets `lang`, links its other language with `hreflang`, and has a language switch in the header.
- Write in the active voice, address the reader directly, and follow the Google developer documentation style guide.
- After the first release, describe only released features. Before it, a page marked "In development" describes the scope of version 1 from the app's `docs/roadmap.md` and says that details may change. `IDEAS.md` never appears on a page.

## Quality

- Every page has a unique `<title>`, a meta description, a canonical URL, and Open Graph tags.
- Every site has `robots.txt` and `sitemap.xml`. Legal pages are `noindex`.
- Accessibility: semantic HTML, alt text on every meaningful image, visible focus, contrast of at least 4.5:1 (WCAG 2.1 AA), and a usable layout from 320 px width.
- Light and dark mode through `prefers-color-scheme`.
- Performance: no page over 500 KB on first load, images in WebP or optimized PNG with `width` and `height`.
- The shared workflow checks every push: valid HTML, no broken internal links, and Lighthouse scores of at least 90 for accessibility, best practices, and SEO. Lighthouse skips the indexability audit, because pages like the Impressum, the 404 page, or an empty blog are `noindex` on purpose. A failed check stops the deployment.

## Product landing pages

- Built from `template/` in this kit with `scripts/new-site.sh`.
- Sections in this order: header with name and language switch, hero with one sentence, the main action, and an illustration or screenshot, what the app does, requirements, open source and support, footer.
- The main action is the App Store link once the app is released, and the GitHub repository before that.
- Support is only through GitHub Issues and Discussions, as for the app itself.
- The App Store `marketing_url.txt`, `support_url.txt`, and `privacy_url.txt` of the app point to this site.

## Deployment

- GitHub Pages with the source set to **GitHub Actions**.
- The reusable workflow `pages.yml` builds, checks, and deploys on every push to `main`. Other branches are checked but not deployed.
- A custom domain is set under **Settings > Pages > Custom domain**, not in a `CNAME` file: deployments through GitHub Actions ignore that file. Verify the domain for the appbieger account first, then add DNS records (A and AAAA to the GitHub Pages addresses, `www` as CNAME to `appbieger.github.io`), then turn on **Enforce HTTPS**. Without a custom domain, the site lives at `https://appbieger.github.io/<repo>/`.

## Exceptions

- A site that deviates from a rule records it in an ADR in its own `docs/adr/` and links that ADR from its `CLAUDE.md`. The deviation needs the operator's approval.
- A rule that should change for every site changes here instead, with an ADR in this kit.

## Working rules

- Small steps. Commit after every working step, directly to `main`.
- Never commit credentials, tokens, or private data that isn't already meant for the legal pages.
- Ask before anything that costs money, such as a domain.
- Don't publish a new site or change DNS without approval.
- End every session with a short summary: what changed and where to look at it.

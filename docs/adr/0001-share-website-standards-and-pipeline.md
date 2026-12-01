# 0001. Share website standards and the Pages pipeline in one kit

- Status: Accepted
- Date: 2026-12-01

## Context

appbieger runs many sites on GitHub Pages, built with plain HTML, Tailwind with npm, and Jekyll, each with its own deployment workflow and its own copy of the Impressum and privacy policy. Changes to the operator's details or to the legal texts have to be made in every repository.

## Decision

- `web-kit` is a public repository with `STANDARDS.md`, a reusable workflow `pages.yml`, the shared legal texts in `legal/`, and a template for product landing pages.
- `pages.yml` builds static, npm, and Jekyll sites, inserts the legal texts, validates the HTML, checks internal links, runs Lighthouse, and deploys `main` to GitHub Pages.
- Pages mark the legal text with `<!-- web-kit:legal NAME -->` comments. The workflow replaces them at build time, so the texts live in one place.
- New sites use plain HTML and CSS without a build step. Existing sites keep their stack and adopt the workflow when they're next changed.
- The kit uses semantic versioning. Sites call `@v1`.
- A Claude skill (`website-standard`) points sessions to this repository.

## Consequences

- The operator's details and legal texts change in one commit for every site, on their next deployment.
- A local preview needs `scripts/preview.sh` to show the legal texts.
- A failed check blocks a deployment, including for older sites that adopt the workflow. They may need fixes first, or `check-lighthouse: false` for a while.

# Minimal Web Templates

[![Tests](https://github.com/kimtanong/minimal-web-templates/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/kimtanong/minimal-web-templates/actions/workflows/tests.yml)

Two original, lightweight static website starters. No proprietary assets, external fonts, JavaScript dependencies or build tools.

| Template | Use |
| --- | --- |
| [Fieldnotes](templates/fieldnotes/index.html) | A research or personal project portfolio |
| [Service Desk](templates/service-desk/index.html) | A small service business landing page |

## Download

[Download the versioned source from GitHub Releases](https://github.com/kimtanong/minimal-web-templates/releases). Extract the archive, then open either template's `index.html`. Keep its adjacent stylesheet in place. No installation or sign-in is required.

## Preview

Run from the root with Python 3:

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/templates/fieldnotes/ or http://127.0.0.1:8000/templates/service-desk/. Alternatively open the HTML files directly. Each template is self-contained with an adjacent stylesheet.

## Customize

Replace the sample name, contact address and content before publishing. Both designs use semantic landmarks, a keyboard skip link, visible focus states, responsive layouts and system fonts. No data collection or backend is included. Contact links use mailto, not a form service. Examples use fictional content and example.com addresses.

Run `python -m unittest -v` for basic document checks. Browser rendering and accessibility testing remain pending; these checks do not certify WCAG conformance.

## Contributing

Issues and focused pull requests welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

Maintainer: Kim Angelo Tanong (Kim Tanong) — https://kimangelotanong.pages.dev/

[MIT License](LICENSE).

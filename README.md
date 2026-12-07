<div align="center">

<img src="branding/boreale/png/banner.png" alt="Boréale" width="100%">

### Boréale — Homebrew for the long nights.

**Nintendo Switch · homebrew · apps**

[![Site](https://github.com/boreale-labs/boreale/actions/workflows/site.yml/badge.svg)](https://github.com/boreale-labs/boreale/actions/workflows/site.yml)
[![Brand](https://github.com/boreale-labs/boreale/actions/workflows/brand.yml/badge.svg)](https://github.com/boreale-labs/boreale/actions/workflows/brand.yml)
[![License: GPL v3](https://img.shields.io/badge/license-GPLv3-blue.svg)](LICENSE)

**[boreale.dev](https://boreale.dev/?utm_source=github&utm_medium=readme)** · **[PlayGuard](https://github.com/boreale-labs/PlayGuard)** · **[PlayShelf](https://github.com/boreale-labs/PlayShelf)** · **[Aurore](https://github.com/boreale-labs/Aurore)** · **[Documentation](site/README.md)**

</div>

---

Boréale is the home of a few open-source projects for the Nintendo Switch: **PlayGuard** (parental controls on the console), **PlayShelf** (your game library on the console, coming soon) and **Aurore** (the borealis fork both are built with). The name closes a line that was already in the code: borealis, then Aurore, then Boréale.

This repository holds:

- **[`branding/`](branding/README.md)**: every project's mark, icon, wordmarks, README banner and social preview from one set of templates, the colours, the type and the tone, as SVG and PNG.
- **[`site/`](site/README.md)**: the website at [boreale.dev](https://boreale.dev/?utm_source=github&utm_medium=readme), in the consoles' fifteen languages. The projects' sites are its sub-domains: [guard.boreale.dev](https://guard.boreale.dev/?utm_source=github&utm_medium=readme) (PlayGuard), [shelf.boreale.dev](https://shelf.boreale.dev/?utm_source=github&utm_medium=readme) (PlayShelf) and [aurore.boreale.dev](https://aurore.boreale.dev/?utm_source=github&utm_medium=readme) (Aurore).

## 🤝 Contributing

A change is a pull request against `main`, checked by CI. [`CONTRIBUTING.md`](CONTRIBUTING.md) lists the checks, how a text reaches the fifteen languages and how a mark is redrawn. Questions and bug reports go in the [issues](https://github.com/boreale-labs/boreale/issues).

## 🛠️ Build the site

```sh
git submodule update --init           # library/boreale-site, what Boréale's sites share
python3 tools/build_site.py build     # the pages, in build/
python3 tools/check_site.py build     # links, catalogs, Content-Security-Policy
python3 library/boreale-site/tools/site_layout.py build    # phones to desktop, and axe (Playwright for Python)
python3 -m http.server -d build 8000  # then http://localhost:8000/
```

Python 3 and nothing else. `node tools/export-branding.mjs` renders the PNGs again from the SVGs (Playwright).

## 🧭 How it's made

[![Human-led, AI-assisted](https://raw.githubusercontent.com/boreale-labs/boreale/main/branding/badge-ai.svg)](https://boreale.dev/how/?utm_source=github&utm_medium=readme)

Boréale is built by [JigSawFr](https://github.com/JigSawFr), a full-stack
engineer who has shipped production software for years, with AI coding
assistants as part of the toolbox.

- **I decide**: architecture, scope, what ships and what doesn't.
- **AI helps write**: first drafts of code and tests, docs, and the translations.
- **I review everything**: every change is read, tested and signed before it reaches
  `main`.

Nothing on the site calls an AI service. More on [boreale.dev](https://boreale.dev/how/?utm_source=github&utm_medium=readme).

## 📜 License and credits

The code and the pages: **GPLv3**, as PlayGuard, PlayShelf and Aurore (see [`LICENSE`](LICENSE)). The fonts (`library/boreale-site/assets/fonts/`, served with the site) are under the **SIL Open Font License** (their `OFL-*.txt`), except the language menu's flags (`twemoji-flags.woff2`, cut out of Twemoji's): **CC-BY 4.0** (`LICENSE-twemoji-flags.txt`). The marks and the names Boréale, PlayGuard, PlayShelf and Aurore identify these projects: use them to point to the projects, not for your own.

<sub>Not affiliated with or endorsed by Nintendo. Nintendo Switch is a trademark of Nintendo.</sub>

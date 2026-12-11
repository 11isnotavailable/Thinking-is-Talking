# Updating the project page

The site is a static GitHub Pages project. The published files live at the repository root; no JavaScript framework or build service is needed to serve them.

## Edit the text

`content/project-page.md` is the editorial source. Figure-placement comments are converted to actual figures by `scripts/build.py` and are not rendered on the website.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements-build.txt
.venv/bin/python scripts/build.py
python3 -m http.server 8000
```

The build updates both `index.html` and the repository `README.md`. Commit both generated files together with any source changes.

## Figures

`assets/figures/manifest.json` records the source figure and its SHA-256. SVGs preserve the original vector artwork and convert text to paths so labels do not depend on a visitor's installed fonts. PDFs are provided alongside the web assets.

The main compatibility view uses paper Figure 5 (Accuracy); its tabs also show Figures 10 and 11 (Message Gain and Information Recovery). All three retain the original values, axes, and colorbars.

## Publication

GitHub Pages serves the root of the `main` branch at:

https://11isnotavailable.github.io/Thinking-is-Talking/

Pushing a change to `main` updates the website. The repository contains only the project-page copy, public paper figures, and website source; experiment storage and credentials are kept outside this checkout.

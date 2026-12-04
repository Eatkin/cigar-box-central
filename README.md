# Cigar Box Central

A work-in-progress site collecting tricks, technique, and resources for cigar box juggling. It's a static site: Python + Jinja2 templates and YAML data files get built into plain HTML in `docs/`.

[Visit the site here on Github Pages!](https://eatkin.github.io/cigar-box-central/)

## Quickstart

This project uses [uv](https://docs.astral.sh/uv/) as its environment manager. If you have it installed:

```sh
uv sync        # install dependencies
uv run main.py # build the site into docs/
```

If you'd rather use plain Python/pip, the only dependencies are Jinja2 and PyYAML:

```sh
python -m venv .venv
source .venv/bin/activate
pip install jinja2 pyyaml
python main.py
```

## Previewing the site locally

`main.py` regenerates everything under `docs/`, the actual static site. To view it in a browser:

```sh
cd docs
uv run python -m http.server
```

(or just `python -m http.server` if you're not using uv), then open http://localhost:8000.

Re-run `uv run main.py` from the project root any time you change a template or a data file, then refresh the page.

## Project layout

- `templates/` — Jinja2 templates (page structure/markup)
- `data/patterns/*.yaml` — one file per trick; this is the actual content
- `data/videos/<slug>/` — video clips referenced from the pattern YAML
- `data/performances/*.yaml` — one file per performance, embedded from YouTube
- `static/` — CSS, JS, and vendored assets (video.js)
- `scripts/extract-snippet.sh` — cuts and crops a clip from a source video
- `docs/` — the generated site (don't hand-edit — it's overwritten on
  every build)

## Contributing

Cigar box juggling is relatively obscure, so I don't know everything and I cannot document everything.

If you have something to add, contributions are very welcome and encouraged, code or information - see [CONTRIBUTING.md](CONTRIBUTING.md). [TODO.md](TODO.md) lists the tricks still to be recorded, and [AGENTS.md](AGENTS.md) has guidelines if you're contributing with an LLM.

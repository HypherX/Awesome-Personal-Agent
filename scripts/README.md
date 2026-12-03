# Scripts

- `build_catalog.py` — merge `entries.py` with `data/arxiv_meta.json` into `data/catalog.yml`.
- `render_readme.py` — regenerate `README.md` from `data/catalog.yml`.
- `check_links.py` — GET-check every HTTP(S) URL in the catalog.
- `entries.py` — curated seed used by `build_catalog.py`.

Daily updates should normally edit `data/catalog.yml` directly, then render and check links.

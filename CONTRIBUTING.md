# Contributing

This repository is a **survey-grade** bibliography, not a general “awesome agents” dump. Please keep it that way. The catalog is meant to grow into a high-quality survey of personal agents, with a focus on personalization and proactivity (P&P).

## Before you add anything

Read the definition, non-goals, and inclusion rules in the [README](README.md) and in [TAXONOMY.md](TAXONOMY.md). The operational test:

> If you delete “which person this is for” and the task can still be solved the same way, the work is probably not a personal-agent paper.

When in doubt, add a short `notes` field and say why the item is borderline, or skip it.

## What to edit

- **Source of truth:** [`data/catalog.yml`](data/catalog.yml).
- Optional maintainer path: add a record to [`scripts/entries.py`](scripts/entries.py) and run `python scripts/build_catalog.py` (requires `data/arxiv_meta.json` for arXiv-backed entries).
- Then run:

```bash
python scripts/render_readme.py
python scripts/check_links.py
```

Do not hand-edit the generated catalog sections of `README.md`. You may propose wording changes to the definition or taxonomy; those live in `scripts/render_readme.py` and `TAXONOMY.md`.

## Entry schema

```yaml
- id: "2605.27141"          # arXiv id, or a slug for products/resources
  title: "..."
  year: 2026
  venue: "arXiv preprint"   # or the real venue if known
  type: paper               # survey | paper | benchmark | product | code | resource
  section: benchmarks       # one primary section (see below)
  tags: [benchmark, personalization, proactivity]
  summary: "One-line contribution, not a restated abstract."
  urls:
    paper: https://arxiv.org/abs/2605.27141
    code: https://...       # official repo only
    project: https://...
  authors: ["..."]          # optional
  arxiv: "2605.27141"       # if applicable
  added_date: "2026-12-03"
  source: arxiv             # arxiv | hf-daily | official | blog
  notes: "Optional curator note."
```

Primary `section` values: `surveys`, `products`, `benchmarks`, `memory`, `personalization`, `proactivity`, `context`, `delegation`, `safety`, `data-environment`, `resources`.

## Quality bar

- **Do not invent** papers, authors, venues, dates, numbers, or URLs.
- Open a primary source (arXiv abs/html, official blog, project page, or GitHub) before writing the one-line summary.
- Verify every `http(s)` URL with a real fetch. Drop or flag 404s. Prefer official project or code pages over third-party mirrors.
- One primary section per entry; use `#tags` for cross-cutting facets.
- Prefer seminal or clearly distinctive items over near-duplicates. If two papers propose very similar memory graphs, keep the earlier or clearly stronger one and mention the other only if it adds a new claim.
- Product entries must be written from official pages, and must record status changes (for example, ChatGPT Pulse being sunset).
- Numbers in summaries should come from the source you opened. If you did not open a results table, do not quote a score.

## Tagging

Use short, lowercase, hyphenated tags. Recurring tags include:

`survey`, `product`, `benchmark`, `personalization`, `proactivity`, `memory`, `delegation`, `authority`, `safety`, `privacy`, `time`, `context`, `harness`, `computer-use`, `open-source`, `canonical`, `evolving-preferences`, `forgetting`, `sycophancy`, `user-simulation`.

Do not invent a unique tag for every paper. If a tag would be used once and never again, it probably belongs in the summary instead.

## Daily updates

See the protocol in [TAXONOMY.md](TAXONOMY.md#5-daily-update-protocol). A day with no clearly in-scope work should add nothing. Holiday or delayed arXiv mailings are catch-up, not a reason to lower the bar.

## License

Contributions are dedicated to the public domain under [CC0 1.0](LICENSE).

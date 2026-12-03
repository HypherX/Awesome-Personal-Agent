#!/usr/bin/env python3
"""Render README.md from data/catalog.yml."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "catalog.yml"
README = ROOT / "README.md"

SECTION_ORDER = [
    ("surveys", "Surveys"),
    ("products", "Products and Systems"),
    ("benchmarks", "Benchmarks and Evaluation"),
    ("memory", "Memory"),
    ("personalization", "Personalization"),
    ("proactivity", "Proactivity"),
    ("context", "Context, World, and Time"),
    ("delegation", "Delegation and Authority"),
    ("safety", "Safety, Privacy, and Governance"),
    ("data-environment", "Data, Environments, and Simulation"),
    ("resources", "Resources"),
]

SECTION_BLURBS = {
    "surveys": "Surveys and position papers that define personal agents, personalization, or proactivity, or that this list is deliberately differentiated from.",
    "products": "Deployed or open-source systems that instantiate (or closely approach) a personal agent. Product claims are taken from official pages opened during curation; status can change, and unclear cases are marked as such.",
    "benchmarks": "First-class evaluation resources. End-to-end personal-assistant benches sit beside atomic tests of preference, proactivity, memory, authority, and safety. General web/SWE benches are omitted unless they have a clear personal-agent angle.",
    "memory": "How a long-lived assistant writes, updates, retrieves, forgets, and governs what it knows about a particular person—including parametric vs non-parametric memory and utility- vs fidelity-centric designs.",
    "personalization": "Methods for aligning behavior with a person's preferences, values, style, and constraints, including harness specialization and post-deployment learning.",
    "proactivity": "Whether, when, and how to take initiative: reminders, anticipation, information-seeking, and the evidence-vs-clock problem. Some papers study intervention on an *agent run* rather than a user-facing nudge; those are tagged and described as such.",
    "context": "Temporal, spatial, and world context: validity intervals, evidence provenance, and environments that keep changing after a memory is written.",
    "delegation": "What the agent may do with the user's authority, how incentives and permissions are actually consumed at runtime, and how conflicts between tool observations and user statements should be handled.",
    "safety": "Memory traps, sycophancy, stale or over-generalized preferences, poisoning, stealthy injection, contextual integrity, and user sovereignty.",
    "data-environment": "Simulators, environments, and data-generation work that is specifically useful for training or evaluating personal or proactive assistants.",
    "resources": "Related lists and companions. They overlap this repository but do not replace it: see TAXONOMY.md for the comparison.",
}

ANCHORS = {
    "surveys": "surveys",
    "products": "products-and-systems",
    "benchmarks": "benchmarks-and-evaluation",
    "memory": "memory",
    "personalization": "personalization",
    "proactivity": "proactivity",
    "context": "context-world-and-time",
    "delegation": "delegation-and-authority",
    "safety": "safety-privacy-and-governance",
    "data-environment": "data-environments-and-simulation",
    "resources": "resources",
}


def load_catalog(path: Path) -> dict:
    data = yaml.safe_load(path.read_text())
    if not isinstance(data, dict) or "entries" not in data:
        raise SystemExit(f"Unexpected catalog format: {path}")
    return data


def year_key(entry: dict) -> int:
    y = entry.get("year")
    try:
        return int(y)
    except (TypeError, ValueError):
        return 0


def sort_entries(entries: list[dict]) -> list[dict]:
    return sorted(entries, key=lambda e: (-year_key(e), e.get("title") or ""))


def badge(label: str, value: str, color: str) -> str:
    value = str(value).replace(" ", "%20").replace("-", "--")
    return f"![{label}](https://img.shields.io/badge/{label}-{value}-{color})"


def render_links(entry: dict) -> str:
    urls = entry.get("urls") or {}
    # stable order
    labels = [
        ("paper", "paper"),
        ("official", "official"),
        ("project", "project"),
        ("code", "code"),
        ("data", "data"),
        ("docs", "docs"),
        ("blog", "blog"),
        ("memory", "memory"),
        ("tasks", "tasks"),
        ("pulse", "pulse"),
        ("safety", "safety"),
        ("design", "design"),
        ("announce", "announce"),
        ("available", "available"),
        ("help", "help"),
        ("os3", "OS3"),
        ("release-notes", "release notes"),
        ("past-chats", "past chats"),
        ("task-memory", "task memory"),
        ("announcement", "announcement"),
    ]
    parts = []
    seen = set()
    for key, label in labels:
        url = urls.get(key)
        if url:
            parts.append(f"[[{label}]({url})]")
            seen.add(url)
    # any leftover urls
    for key, url in urls.items():
        if url and url not in seen:
            parts.append(f"[[{key}]({url})]")
    return " ".join(parts)


def render_tags(tags: list[str]) -> str:
    return " ".join(f"`#{t}`" for t in tags or [])


def render_entry(entry: dict) -> str:
    title = entry["title"]
    year = entry.get("year") or ""
    venue = entry.get("venue") or ""
    meta = ", ".join(x for x in [str(year) if year else "", venue] if x)
    head = f"- **{title}**"
    if meta:
        head += f" ({meta})"
    head += f" — {entry['summary'].rstrip()} {render_links(entry)}"
    tags = render_tags(entry.get("tags") or [])
    if tags:
        head += f"  {tags}"
    return head


def render_readme(catalog: dict) -> str:
    entries = catalog["entries"]
    by_section: dict[str, list[dict]] = defaultdict(list)
    for e in entries:
        by_section[e["section"]].append(e)
    counts = {k: len(v) for k, v in by_section.items()}
    total = len(entries)
    updated = catalog.get("last_updated") or date.today().isoformat()

    toc = []
    for key, title in SECTION_ORDER:
        n = counts.get(key, 0)
        toc.append(f"- [{title} ({n})](#{ANCHORS[key]})")
    toc.append("- [How this list is maintained](#how-this-list-is-maintained)")
    toc.append("- [Contributing](#contributing)")
    toc.append("- [License](#license)")

    sections = []
    for key, title in SECTION_ORDER:
        items = sort_entries(by_section.get(key, []))
        if not items:
            continue
        blurb = SECTION_BLURBS[key]
        body = "\n".join(render_entry(e) for e in items)
        sections.append(f"## {title}\n\n*{blurb}*\n\n{body}\n\n")

    type_counts = Counter(e.get("type") for e in entries)
    type_bits = ", ".join(f"{k} {v}" for k, v in sorted(type_counts.items()) if k)

    md = f"""# Awesome Personal Agent

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) {badge("entries", str(total), "blue")} {badge("License", "CC0_1.0", "lightgrey")} {badge("Updated", updated, "green")}

A curated, survey-grade list of **personal agents** — long-lived AI assistants grounded in a *particular person's* life, preferences, memory, and authority — with an emphasis on **personalization and proactivity (P&P)**.

> **中文简介。** 本仓库是面向高质量综述的 Personal Agent（个人智能体）精选目录：先给出可操作的定义与分类，再收录经过核对的论文、基准与产品。关注以特定自然人为中心的长生命周期助手，尤其是个性化与主动性，并覆盖记忆、授权、时空上下文与安全治理。它不是通用 tool-use / 编程 agent / RAG 的链接合集。分类依据与收录标准见 [TAXONOMY.md](TAXONOMY.md)；结构化条目在 [`data/catalog.yml`](data/catalog.yml)，本 README 由 [`scripts/render_readme.py`](scripts/render_readme.py) 生成。

Maintained as a backbone for a survey on personalization and proactivity for LLM agents. Last updated **{updated} (Asia/Shanghai)**. {total} curated entries ({type_bits}). Every included HTTP(S) link was fetched during curation; 404s were dropped or flagged.

## What a personal agent is

> A **personal agent (PA)** is a long-lived AI system whose primary principal is a **particular person**. It is grounded in that person's life: it maintains a persistent model of their preferences, history, context, and values; it can act with bounded authority in that person's accounts, devices, and environment; and it can both respond to requests and take initiative when evidence warrants it — while remaining accountable to that person.

中文表述：

> **个人智能体（Personal Agent, PA）** 是以特定自然人为委托主体的长生命周期人工智能系统。它扎根于该用户的生活：持续维护其偏好、历史、情境与价值观的模型；可在其账户、设备与环境中以受约束的权限代为行动；既能响应用户请求，也能在有证据时主动介入，并对该用户负责。

Personalization and proactivity are the two *behavioral* axes that most clearly separate a PA from a generic task-solving agent, but they rest on three supporting pieces: **persistent personal memory**, a **personal execution substrate** (tools, connectors, devices, sandbox — the harness), and an **authority / accountability** relation to that person. This is a stricter notion than “an LLM that can use tools,” and a broader one than “a chatbot with a persona.”

The definition is consistent with, and sharper than, several sources:

- Yuanchun Li et al., [*Personal LLM Agents*](https://arxiv.org/abs/2401.05459) (2024), define personal LLM agents as agents *deeply integrated with personal data, personal devices, and personal services*, with both responsive and proactive skills.
- Xiaopeng Li et al., [*A Survey of Personalization: From RAG to Agent*](https://arxiv.org/abs/2504.10147) (2025), treat a personalized LLM agent as a system that incorporates user context, memory, and tools for goal-directed, user-aligned work — a useful personalization lens, but broader than person-grounded life assistants (it also covers role-play and generic planning agents).
- Lu et al., [*Proactive Agent*](https://arxiv.org/abs/2410.12361), and Oh et al., [*Foundations of Proactive Agents*](https://arxiv.org/abs/2609.37267), treat proactivity as anticipatory behavior that addresses user needs *without an explicit request*, subject to benefit, interruption cost, and trust.
- Deployed products make the same cluster of commitments concrete: [Meta Muse](https://ai.meta.com/muse/) is officially “a personal AI agent” that works in the background, remembers what matters, and asks permission before consequential actions, running in a [Muse Secure VM with a Sentinel](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse); [ChatGPT](https://help.openai.com/en/articles/8590148-memory-in-chatgpt) ships memory and (after Pulse) [scheduled / monitoring tasks](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt); [OpenClaw](https://openclaw.ai/) is a self-hosted assistant with persistent memory and messaging-app reach; [Apple Siri AI](https://www.apple.com/newsroom/2026/09/siri-ai-a-profoundly-more-capable-and-personal-assistant-is-here/) is presented as a more capable personal assistant grounded in on-device personal context.

**Non-goals — what this list is *not*:**

| Contrast | Personal agent | Out of scope here (unless a paper clearly addresses P&P, personal memory, personal eval, or a PA product/harness) |
| --- | --- | --- |
| General task-solving LLM agents | Grounded in one person's life and authority | Ephemeral SWE, web, or tool agents with no user-specific state |
| Enterprise / workflow agents | The principal is a person, not a process or firm | Org-wide ops, shared business workflows, IT automation |
| Companion / role-play chatbots | May be warm, but must still hold the user's memory and (often) authority | Fixed-persona role-play or social chat without a real user-state and action loop |
| Classic rule-based virtual assistants | Open-ended agency plus long-horizon memory and evolving preferences | Intent–slot assistants (classic Siri / Alexa / Google Assistant pipelines) with shallow personalization |

A useful test, reused from the taxonomy: **if you delete “which person this is for” and the task can still be solved the same way, the work is probably not a personal-agent paper.**

## Taxonomy

The taxonomy is deliberately *orthogonal* and has three layers: **problem**, **mechanism**, and **evaluation**. That is the structure a survey can expand, not a pile of overlapping topic tags. A short rationale and a comparison to existing surveys and awesome lists are in [TAXONOMY.md](TAXONOMY.md).

```mermaid
flowchart TB
  Person["A particular person"] --> Problem
  subgraph Problem["Problem space"]
    P1["Personalization<br/>preferences, values, constraints"]
    P2["Proactivity<br/>whether / when / how to act"]
    P3["Delegation and authority<br/>what may be done on their behalf"]
    P4["Temporal and world context<br/>time, place, freshness, evidence"]
  end
  subgraph Mechanism["Mechanisms"]
    M1["Memory<br/>write / update / retrieve / forget"]
    M2["Personalization methods<br/>retrieve, adapt, RL, harness"]
    M3["Proactivity control<br/>evidence vs clock, depth, idle compute"]
    M4["Harness and environment<br/>tools, devices, sandbox, connectors"]
    M5["Safety, privacy, governance"]
  end
  subgraph Evaluation["Evaluation"]
    E1["End-to-end personal assistants"]
    E2["Atomic: preference, proactivity,<br/>memory, authority, safety"]
  end
  Problem --> Mechanism
  Mechanism --> Evaluation
```

**How to read an entry.** Each item has one *primary* section (the contribution we would discuss first in a survey chapter) and cross-cutting `#tags`. The one-line blurb is a contribution statement, not a restated abstract. Prefer the official paper, project, or product page over mirrors.

## Contents

{chr(10).join(toc)}

{"".join(sections)}
## How this list is maintained

- The source of truth is [`data/catalog.yml`](data/catalog.yml). Edit the catalog, then run `python scripts/render_readme.py`.
- Inclusion and exclusion rules, a recommended survey outline, and a daily-update protocol (arXiv new listings, Hugging Face Daily Papers, lab blogs) live in [TAXONOMY.md](TAXONOMY.md) and [CONTRIBUTING.md](CONTRIBUTING.md).
- Do not invent papers, numbers, venues, or URLs. If a link 404s, drop or flag it.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). High-signal, verifiable entries are preferred over a large noisy list.

## License

[CC0 1.0 Universal](LICENSE). This is a curated bibliography and taxonomy, not a substitute for reading the papers or official product documentation.
"""
    return md


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=CATALOG)
    parser.add_argument("--out", type=Path, default=README)
    args = parser.parse_args()
    catalog = load_catalog(args.catalog)
    text = render_readme(catalog)
    args.out.write_text(text)
    print(f"Wrote {args.out} ({len(catalog['entries'])} entries, {len(text)} chars)")


if __name__ == "__main__":
    main()

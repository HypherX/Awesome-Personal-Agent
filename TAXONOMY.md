# Taxonomy, scope, and survey outline

This note is the scholarly backbone of the list. The README is the public catalog; this file records *why* the definition and taxonomy look the way they do, what is in or out, how this list differs from related surveys, and how a later survey paper can be organized. It also specifies a daily-update protocol so the catalog can grow without becoming a link dump.

Last updated: 2026-12-08 (Asia/Shanghai).

## 1. Definition

**English.** A *personal agent* (PA) is a long-lived AI system whose primary principal is a particular person. It is grounded in that person's life: it maintains a persistent model of their preferences, history, context, and values; it can act with bounded authority in that person's accounts, devices, and environment; and it can both respond to requests and take initiative when evidence warrants it — while remaining accountable to that person.

**中文。** 个人智能体（Personal Agent, PA）是以特定自然人为委托主体的长生命周期人工智能系统。它扎根于该用户的生活：持续维护其偏好、历史、情境与价值观的模型；可在其账户、设备与环境中以受约束的权限代为行动；既能响应用户请求，也能在有证据时主动介入，并对该用户负责。

### 1.1 Why this formulation

An earlier shorthand used in some notes — “Personal Agent = Personalization × Proactivity,” with memory as substrate and harness as carrier — is a useful *slogan*, but it is not a complete definition. Personalization and proactivity are the two behavioral axes that most clearly separate a PA from a generic task agent. They are not sufficient on their own:

- A recommender can be personalized without being an agent, and without holding the user's authority.
- A proactive coding assistant can take initiative without being grounded in a particular person's life.
- A companion chatbot can remember a persona without acting in the user's accounts.

The definition therefore has four jointly necessary commitments:

1. **A particular person as principal.** The system is for *this* user, not a role, a firm, or a one-shot task.
2. **Persistent grounding** in that person's preferences, history, context, and values (memory is the usual mechanism, but the commitment is to state, not to a particular store).
3. **Bounded authority to act** in that person's world (accounts, devices, services), with accountability and approval where actions are consequential.
4. **Initiative as well as response** — the agent may act or speak when evidence warrants it, not only when asked.

This is consistent with Yuanchun Li et al.'s 2024 definition of personal LLM agents as systems deeply integrated with personal data, devices, and services, including both responsive and proactive skills ([arXiv:2401.05459](https://arxiv.org/abs/2401.05459)). It is stricter than Xiaopeng Li et al.'s 2025 “personalized LLM agent,” which also covers role-play and generic planning agents ([arXiv:2504.10147](https://arxiv.org/abs/2504.10147)). It absorbs the proactive-assistance tradition (Lu et al., [arXiv:2410.12361](https://arxiv.org/abs/2410.12361); Oh et al., [arXiv:2609.37267](https://arxiv.org/abs/2609.37267)) without reducing a PA to proactivity alone.

### 1.2 Product evidence, with caveats

The definition is intentionally readable against deployed systems, not only papers. Official pages opened during this draft:

| System | What official sources actually say | How it fits | Caveat |
| --- | --- | --- | --- |
| **Meta Muse** | “Personal AI agent”; works in the background; remembers what matters; connectors; asks permission before consequential actions; isolated **Muse Secure VM** plus a **Sentinel** for egress. Announced 8 Sep 2026. Official US post dated 3 Dec 2026: **Muse Charm**, Meta's first device built just for Muse, went on sale through Muse earlier that week and is available at Meta Lab stores ($299; first run limited; ages 18+; US). Charm is a way to talk to and hand work off to the same Muse that remembers what matters, including when away from a phone, computer, or AI glasses. Official Brazil post dated 3 Dec 2026: Muse is available in Brazil as of that day, in Portuguese, on iOS, Android, and muse.ai, and via WhatsApp, with more than 20 local partner connectors. Official EU post dated 7 Dec 2026 (“Meet Muse: Your Personal AI Agent, Now in the EU”): Muse is available in the EU as of that day, to anyone aged 18 and over, on iOS, Android, and muse.ai, and is coming to Meta's AI glasses in the months ahead. It is free to use for most of what people need, with optional subscription plans for more usage. In the EU, Muse launches with popular global connectors alongside local connector partners across markets. People can chat with the same Muse in the app or on WhatsApp. Muse asks before taking actions like sending an email or making a purchase, and it can't see passwords or card details. | Closest industrial match: memory + proactivity + authority + isolation. | Secure VM, Sentinel egress control, and approval before consequential actions are official design claims, not a measured capability result. The 3 Dec 2026 Charm sale (US), the Brazil availability post, and the 7 Dec 2026 EU availability post are official notes for those places; they are not a worldwide-availability claim. |
| **Grok Bot (xAI)** | Product pages frame **AI teammates** with a persistent cloud computer, initiative, memory, and approval gates; “one machine per person.” Docs also describe personal-assistant workflows (calendar, mail, reservations). | Strong PA *ingredients* (persistent machine, memory, initiative, authority). | Official framing is teammate / team as well as personal use. Included with that qualification. |
| **ChatGPT** | Memory with user controls; Pulse (25 Sep 2025 preview) did daily proactive research from memory, history, and optional Gmail/Calendar; **Pulse sunset announced 17 Jun 2026**, with proactive updates moved into **Scheduled Tasks**. As of **2 Dec 2026**, the official proactive assistant in ChatGPT is **Dots** ([OpenAI post](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt)): proactive personal assistants that can keep working between conversations. Memory and Scheduled Tasks remain as documented on official help pages. | Memory plus proactivity. The current official proactive assistant is Dots; Memory and Scheduled Tasks remain documented. | Pulse is historical; cite the retirement when discussing it. Dots is distinct from Memory and from Scheduled Tasks (the latter replaced Pulse). |
| **Claude Cowork** | Computer use on the user's machine (apps, files), with per-app permission. | Personal *computer-use* harness, not a full life agent. | Official materials emphasize “put Claude to work on your computer,” not always-on life assistance. |
| **Apple Siri AI** | June and September 2026 newsroom posts: a more capable personal assistant using Apple Intelligence and personal context (messages, email, photos), acting across apps. | On-device personal context plus cross-app action. | Independent third-party evaluations were not reviewed here. |
| **Microsoft Copilot Autopilot** | “Trusted personal teammate”: persistent cloud agent with conversation / personal / workspace memory that users can review. | Persistent personal (work) agent with memory. | Work-assistant framing; not a general life OS. |
| **Google Gemini Apps** | Official help: Memory (past chats and remembered details) and Tasks (workflows with task memory). | Personalization + task persistence. | Unofficial chronologies mention a “Spark” always-on VM agent; that name was **not** independently confirmed on a Google blog in this draft. |
| **OpenClaw** | Open-source, self-hosted personal assistant; messaging-app reach; memory and credentials stay on the user's hardware. | Clear PA product in the self-hosted sense. | Ecosystem is moving quickly; pin a commit or release when citing behavior. |
| **Pi (Inflection)** | “Personal AI” for conversation, planning, reminders, with memory controls. | Mature personal-AI product. | Companion/coach more than a tool-using life agent. |
| **rabbit r1 / OS3** | Officially a pocket personal assistant; OS3 is described as an agentic OS with memory, skills, and connected computers. | Hardware personal-assistant line. | Read claims from official pages; third-party reviews are not used as facts here. |

## 2. Taxonomy (why it is survey-grade)

A survey taxonomy should be **orthogonal**, **complete enough for a paper outline**, and **stable under daily updates**. Tag soup (“memory + agent + LLM”) fails all three. The taxonomy here has three layers:

### Layer A — Problem space (what a PA must get right)

These are phenomena, not modules.

1. **Personalization.** Do the right thing *for this person*: preferences, values, style, constraints; including when a stored preference should *not* apply, and how preferences evolve.
2. **Proactivity.** Whether, when, and how to take initiative: ask, remind, prepare, or act without an explicit request; evidence versus clock; interruption cost and trust.
3. **Delegation and authority.** What may be done on the user's behalf; approvals; conflicts between the user's words and what tools report.
4. **Temporal and world context.** Time, place, validity, provenance; environments that keep changing after a memory is written.

### Layer B — Mechanisms (how)

1. **Memory systems.** Write / update / retrieve / forget; parametric vs non-parametric; beliefs vs raw traces; utility vs fidelity; conflict and staleness.
2. **Personalization methods.** Retrieval, prompting, adapters, agentic RL, harness specialization, value profiles, post-deployment / sleep-time learning.
3. **Proactivity control.** Triggers (event, evidence, schedule), intervention depth, idle- or sleep-time compute, clarification vs world-checking.
4. **Harness and environment.** Tools, connectors, devices, sandboxes, computer use, personal app suites — *only when they serve a personal agent*, not generic SWE infrastructure.
5. **Safety, privacy, and governance.** Memory traps, sycophancy, preference over-generalization, poisoning, injection, contextual integrity, user sovereignty (access, correction, deletion).

### Layer C — Evaluation

1. End-to-end personal-assistant / daily-trace / living-world benches (VitaBench 2.0, JARVIS-Bench, VibeLifeBench, …).
2. Atomic tests: preference following and drift, proactivity and ask-now-use-later, memory (recall, update, forget, stale, decision-critical, multimodal), authority and safety.

Each catalog entry has **one primary section** (the chapter it would appear in first) and **cross-cutting tags**. That is standard survey bookkeeping: a memory method that also reduces sycophancy is filed under Memory and tagged `#safety`.

### 2.1 Comparison to existing surveys and lists

| Work | Scope | How this repository differs |
| --- | --- | --- |
| Yuanchun Li et al., *Personal LLM Agents* (2024) | Systems survey: capability, on-device efficiency, security. Foundational definition. | We keep the definition and then cover the 2025–2026 explosion in P&P methods, memory, delegation, and evaluation, plus products that did not exist in early 2024. |
| Xiaopeng Li et al., *A Survey of Personalization: From RAG to Agent* (2025) and [Awesome-Personalized-RAG-Agent](https://github.com/Applied-Machine-Learning-Lab/Awesome-Personalized-RAG-Agent) | Personalization from RAG to agents. | Necessary but not sufficient: little proactivity, little delegation/authority, little product analysis. We cite it as the personalization survey, not as a PA survey. |
| Deng et al., *A Survey on Proactive Dialogue Systems* (IJCAI 2023) | Pre-tool-agent proactive dialogue. | Historical foundation. We do not try to replace it; we only carry forward ideas that still matter for tool-using personal assistants. |
| Oh et al., *Foundations of Proactive Agents* (2026) | Principles, layers, Proactivity-Gym. | A proactivity foundation paper, not a full PA survey. We adopt 3T (task / time / trust) as part of the proactivity chapter, not as the whole taxonomy. |
| [awesome-muse](https://github.com/cszach/awesome-muse) | Guides and tools for **Meta Muse** as a product. | Product-ecosystem list. We cite Muse as a primary industrial case, but the taxonomy is research-wide. |
| [Awesome Proactive AI](https://github.com/LowEntropyAI/awesome-proactive-ai) | Broad proactive-AI literature and human factors. | Broader than person-grounded agents. We overlap on proactivity and diverge on memory, personalization, authority, and personal eval. |
| Generic “awesome LLM agents” lists | Tool use, SWE, multi-agent, web agents. | Explicitly out of scope unless the work is about a particular user, personal memory, proactivity in a personal setting, or a PA product/harness. |

A GitHub search also surfaced `HypherX/Awesome-Personal-Agent` as a possible earlier P×P list; that repository returned **404** during link checking (2026-12-03) and is therefore not treated as a live related list.

## 3. Inclusion and exclusion

### Include

- Methods, systems, or evaluations whose *correctness or usefulness depends on a particular person's* preferences, history, devices, accounts, or authority.
- Work on **proactivity** (initiative, timing, ask-now-use-later, evidence vs clock, idle/sleep-time compute) in a personal-assistant or closely analogous setting.
- Memory systems, update/forget policies, and memory evaluations that are used for *user state* (not only document QA or needle-in-haystack).
- Delegation, approval, incentive, and authority papers that concern acting on a person's behalf.
- Safety, privacy, and governance work that is specifically about persistent personal state (memory traps, sycophancy under personalization, stale memory, preference over-generalization, user sovereignty).
- Benchmarks and official product or system pages that help a survey describe what a PA is in practice.
- A small number of **canonical earlier works** that define a line (LoCoMo, LongMemEval, MemGPT, LaMP, the 2024 Personal LLM Agents survey, the 2023 proactive-dialogue survey, early HCI on proactive voice assistants).

### Exclude, or file only as a borderline note

- Generic tool-use, SWE, web-navigation, or multi-agent papers with no user-specific state.
- Enterprise workflow agents whose principal is an organization or a process (a technique paper may still be included if the contribution clearly transfers and the setting is labeled, e.g. DISCERN).
- Platform-centric recommender systems and CTR ranking, unless the paper is about a *personal agent mediating* recommendation — and even then, only sparingly.
- Fixed-persona role-play or social chitchat without a real user-state and action loop.
- Long-context or RAG work that is not about a particular user.
- Domain-only tutors, clinical or financial specialists, or embodied robots, unless the contribution is a transferable PA mechanism or eval (most such papers were left out of this draft).
- Unverified titles, invented venues, or 404 links.

**Operational test:** if deleting “which person this is for” leaves the task unchanged, the paper is usually out.

**Borderline policy:** include with an explicit note in the catalog `notes` field and a cautious one-line summary (examples in this draft: Grok Bot's teammate framing; DISCERN's enterprise setting; Ask2Decide's general planning domains; NightWatch as CUA perception; “Knowing When to Intervene” as intervention on an *agent run*, not a user-facing reminder; Gemini “Spark” unconfirmed).

## 4. Recommended survey-paper outline

A realistic survey built from this repository (working title: *Personal Agents: Personalization, Proactivity, Memory, and Authority*):

1. **Introduction.** Why PAs are not just “agents,” 2025–2026 product inflection, scope and non-goals.
2. **Definition and taxonomy.** The definition above; problem / mechanism / evaluation layers; relationship to prior surveys.
3. **A brief history.** Classic virtual assistants and proactive HCI; personalized dialogue; MemGPT and personal LLM agents (2024); the 2025–2026 P&P and memory wave; industrial personal agents.
4. **Problem I — Personalization.** Preference extraction, utilization (including when *not* to use a preference), drift vs poisoning, values, harness specialization, post-deployment learning.
5. **Problem II — Proactivity.** Initiative, timing, evidence vs clock, ask-now-use-later, idle/sleep-time compute, trust and interruption cost.
6. **Problem III — Delegation and authority.** What people will delegate; runtime permissions and incentive contracts; tool-observation vs user speech.
7. **Problem IV — Time and world context.** Validity, provenance, evolving environments, session rekindling, recall vs recheck.
8. **Mechanisms — Memory.** Write/update/retrieve/forget; parametric vs non-parametric; beliefs; utility; conflict governance; harness optimization.
9. **Mechanisms — Safety, privacy, governance.** Memory traps, sycophancy, over-brief preferences, injection, contextual integrity, sovereignty.
10. **Evaluation.** A map of benches along the taxonomy (end-to-end vs atomic); known metric pitfalls (judge/prompt sensitivity; stale-retrieval metrics that rank policies backwards; benches that reward the clock rather than evidence).
11. **Systems and products.** A comparative reading of Muse, Grok Bot, ChatGPT memory/tasks, Claude Cowork, Siri AI, Copilot Autopilot, Gemini, OpenClaw, and self-hosted lines — always labeled as official-doc description, not a bake-off.
12. **Open problems.** Preference over-generalization; decision-critical memory; authority under uncertainty; evaluation in living worlds; post-deployment learning without catastrophic drift; user sovereignty in practice.
13. **Conclusion.**

## 5. Daily-update protocol

The intended cadence is **every afternoon 15:00–16:00 Asia/Shanghai**. That is several hours after the usual arXiv announcement (20:00 ET the previous evening, 09:00 Asia/Shanghai), which also gives delayed or holiday mailings time to appear.

### What to scan

1. **arXiv new / recent** in `cs.AI`, `cs.CL`, `cs.HC`, and `cs.LG` (and cross-lists). Prefer `/list/cs.AI/new` and category RSS or the official API, then open `abs` or `html` pages for uncertain fits. Query terms that actually match this taxonomy: personal agent, personalized agent, proactive agent, personal assistant, long-term memory agent, evolving / implicit preference, always-on agent, delegation, memory trap, stale memory.
2. **Hugging Face Daily Papers** ([huggingface.co/papers](https://huggingface.co/papers)) for the same terms, then verify on arXiv rather than trusting cards alone.
3. **Official lab and product blogs**, only as product/system updates: OpenAI, Anthropic, Meta / Muse, xAI / Grok, Google Gemini, Apple Intelligence, Microsoft Copilot, OpenClaw releases, Letta / Mem0 if relevant.
4. **Venue lists** when a paper is later accepted (update the `venue` field; do not invent acceptances).

### How to add an entry

1. Confirm the work passes the inclusion test. If borderline, add a `notes` field rather than stretching the summary.
2. Open a primary source (arXiv abs/html, official blog, or project page). Write a **one-line contribution**, not a restated abstract. Do not invent numbers.
3. Add a record to `data/catalog.yml` (or to `scripts/entries.py` and rerun `python scripts/build_catalog.py`). Required fields: `id`, `title`, `year`, `type`, `section`, `tags`, `summary`, `urls`, `added_date`, `source`.
4. Prefer official code/project URLs. Run `python scripts/check_links.py` (or equivalent curl HEAD/GET). Drop or flag 404s.
5. Render with `python scripts/render_readme.py`. Do not hand-edit README sections that the script owns.
6. Keep the list high-signal. A day with nothing clearly in scope should add nothing.

Holiday and delayed arXiv mailings should be treated as catch-up, not as a reason to lower the bar.

## 6. Judgment calls in the 2026-12-03 draft

These are recorded so later maintainers can reverse them if the literature shifts:

- **Grok Bot** is included as a product with an explicit teammate caveat.
- **Pi** and **rabbit** are included as personal-AI products, with companion and hardware caveats.
- **DISCERN**, **MemCredit**, **WikiTrace**, and **CarryOn** come from enterprise, web-agent, or general long-horizon settings; they are included because the memory problem they pose is the same one personal assistants have, and the summaries say so.
- **Ask2Decide** and **Knowing When to Intervene** are not life-assistant benches; they are included for decision-relevant questioning and *agent-run* intervention timing.
- **Speak When You See It** and **NightWatch** are CUA / procedural-assistance papers, included because they crystallize evidence-versus-clock and continuous perception.
- **UniClawBench** is a related proactive bench, tagged as not always person-grounded.
- **PersonalAgentEval** is included from its official site; no arXiv paper under that name was found.
- **Gemini Spark** (as a named always-on VM agent) is mentioned only as unconfirmed relative to official Gemini help pages on Memory and Tasks.
- Additional names that appear in third-party chronologies (Poke, Lindy, LifeOS, Alexa+, Sierra Personal Agent Protocol, etc.) were **not** independently verified from official pages in this draft and are not in the catalog.
- Domain benches such as MedMemoryBench, FinPerMA, and LifeAgentBench were left out to keep the list from becoming a union of every vertical “personalized” benchmark.
- Recommender-system agent benches and personalized tutoring papers were left out for the same reason.


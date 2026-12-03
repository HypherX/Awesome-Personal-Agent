"""Curated Personal Agent catalog seed.

Each paper entry is keyed by arXiv id. Product/resource entries use a slug.
Titles, years, venues, and authors are filled from data/arxiv_meta.json
when an arXiv id is present. Summaries are written from opened abstracts
or official pages; do not invent numbers here that are not in those sources.
"""

# Fields:
#   key: arxiv id or slug
#   section: primary README section
#   type: survey|paper|benchmark|product|code|resource
#   tags: list
#   summary: one-line contribution (not the abstract)
#   urls: optional dict with code, project, official, blog, data
#   title, year, venue: required for non-arxiv entries
#   notes: optional curator note (not always rendered)

ENTRIES = []

def add(**kw):
    ENTRIES.append(kw)

# ---------------------------------------------------------------------------
# Surveys
# ---------------------------------------------------------------------------
add(key="2401.05459", section="surveys", type="survey",
    tags=["survey", "definition", "systems", "security", "on-device"],
    summary="Early systems survey that defines personal LLM agents as models deeply integrated with personal data, devices, and services, and reviews capability, efficiency, and security.",
    urls={"code": "https://github.com/MobileLLM/Personal_LLM_Agents_Survey"})

add(key="2504.10147", section="surveys", type="survey",
    tags=["survey", "personalization", "RAG", "agents"],
    summary="Survey of personalization from personalized RAG through LLM agents (understanding, planning/execution, and generation), with an official paper list.",
    urls={"code": "https://github.com/Applied-Machine-Learning-Lab/Awesome-Personalized-RAG-Agent"})

add(key="2305.02750", section="surveys", type="survey",
    tags=["survey", "proactivity", "dialogue"],
    summary="Classic survey of proactive dialogue systems: leading the conversation toward system-side goals, covering problems, methods, and prospects (pre-tool-agent era).")

add(key="2609.37267", section="surveys", type="survey",
    tags=["survey", "proactivity", "evaluation", "principles"],
    summary="Foundational account of proactive LLM agents around Task Capability, Temporal Allocation, and Trust, plus a design space and the Proactivity-Gym testbed.")

add(key="2503.15515", section="surveys", type="survey",
    tags=["survey", "computer-use", "privacy", "CUPA"],
    summary="Position report proposing Computer-Using Personal Agents (CUPAs): CUAs with an external personal-data repository so users retain control while automating tasks that need personal context.")

add(key="2409.11192", section="surveys", type="survey",
    tags=["survey", "ethics", "memory", "privacy"],
    summary="Practical ethics checklist for personal AI assistants with long-term memory, covering retention, consent, and deployment risks.")

# ---------------------------------------------------------------------------
# Products & systems
# ---------------------------------------------------------------------------
add(key="meta-muse", section="products", type="product",
    title="Muse (Meta)", year=2026, venue="Product",
    tags=["product", "proactivity", "memory", "delegation", "security", "connectors"],
    summary="Meta's personal AI agent (announced 8 Sep 2026): it works in the background, uses connectors, remembers what matters, and can suggest actions unprompted; it runs in a dedicated Muse Secure VM, with a separate Sentinel controlling egress and asking for approval before consequential actions. Limited testing; not available in all locations.",
    urls={
        "official": "https://ai.meta.com/muse/",
        "blog": "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/",
        "design": "https://muse.ai/blog/how-we-designed-muse",
        "safety": "https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse",
    },
    notes="Primary industrial reference for a consumer personal agent with isolation, approvals, memory, and proactivity.")

add(key="grok-bot", section="products", type="product",
    title="Grok Bot (xAI)", year=2026, venue="Product",
    tags=["product", "computer-use", "proactivity", "memory", "delegation", "teams"],
    summary="xAI agent platform with a persistent cloud computer (browser, filesystem, terminal), memory, initiative, and approval gates. Official product pages frame it as AI teammates for individuals and teams (Slack/Teams; one machine per person); docs also describe personal-assistant workflows such as calendar, email, and reservations.",
    urls={
        "official": "https://x.ai/bot",
        "docs": "https://docs.grok.com/grok-bot/overview",
    },
    notes="Include with the official teammate framing; it has strong PA ingredients but is not marketed only as a single-user life assistant.")

add(key="chatgpt-memory-tasks", section="products", type="product",
    title="ChatGPT Memory and Scheduled Tasks (OpenAI)", year=2025, venue="Product",
    tags=["product", "memory", "proactivity", "personalization"],
    summary="ChatGPT can remember preferences and details from chats and, where enabled, connected sources, with user-visible memory controls. Pulse (preview launched 25 Sep 2025) delivered daily proactive updates from memory, history, and optional Gmail/Calendar; OpenAI announced on 17 Jun 2026 that Pulse would be sunset as proactive updates moved into Scheduled Tasks.",
    urls={
        "memory": "https://help.openai.com/en/articles/8590148-memory-in-chatgpt",
        "pulse": "https://openai.com/index/introducing-chatgpt-pulse/",
        "tasks": "https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt",
        "release-notes": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes",
    })

add(key="claude-cowork", section="products", type="product",
    title="Claude Cowork and computer use (Anthropic)", year=2026, venue="Product",
    tags=["product", "computer-use", "delegation", "harness"],
    summary="Anthropic's Cowork can operate the user's computer—clicking, typing, opening apps, and working with local files—when computer use is enabled, with per-app permission prompts. Official materials present it as putting Claude to work on your computer rather than as a fully proactive life agent.",
    urls={
        "official": "https://claude.com/product/cowork",
        "help": "https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork",
        "blog": "https://claude.com/resources/articles/dispatch-and-computer-use",
    })

add(key="siri-ai", section="products", type="product",
    title="Siri AI and Apple Intelligence (Apple)", year=2026, venue="Product",
    tags=["product", "personalization", "on-device", "privacy"],
    summary="Apple announced Siri AI in June 2026, and a September 2026 newsroom post presents it as a more capable personal assistant that uses Apple Intelligence and personal context (such as messages, email, and photos) and can act across apps. On-device and Private Cloud Compute framing is part of the official Apple Intelligence story.",
    urls={
        "official": "https://www.apple.com/apple-intelligence/",
        "announce": "https://www.apple.com/newsroom/2026/06/apple-introduces-siri-ai-a-profoundly-more-capable-and-personal-assistant/",
        "available": "https://www.apple.com/newsroom/2026/09/siri-ai-a-profoundly-more-capable-and-personal-assistant-is-here/",
    })

add(key="copilot-autopilot", section="products", type="product",
    title="Microsoft Copilot Autopilot", year=2026, venue="Product",
    tags=["product", "memory", "proactivity", "work-assistant"],
    summary="Microsoft's Autopilot, introduced with the redesigned Copilot in September 2026, is described as a trusted personal teammate: a persistent cloud-hosted agent with its own workspace and memory (conversation, personal, and workspace memories that users can review or correct).",
    urls={
        "blog": "https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/",
        "announcement": "https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/autopilot-meet-your-trusted-personal-teammate/4572611",
        "docs": "https://learn.microsoft.com/en-us/copilot/autopilot/faq",
        "memory": "https://learn.microsoft.com/en-us/copilot/autopilot/memory",
    })

add(key="google-gemini", section="products", type="product",
    title="Google Gemini Apps: Memory and Tasks", year=2026, venue="Product",
    tags=["product", "memory", "personalization", "tasks"],
    summary="Official Gemini Apps help documents describe Memory (personalization from past chats and remembered details, with user controls) and Tasks (workflows that can store task memory about preferences, people, and project context). This draft uses those official help pages; unofficial chronologies also mention a 'Spark' always-on agent that was not independently confirmed on a Google blog here.",
    urls={
        "memory": "https://support.google.com/gemini/answer/16598625?hl=en",
        "past-chats": "https://support.google.com/gemini/answer/16598469?hl=en",
        "task-memory": "https://support.google.com/gemini/answer/18920874?hl=en",
        "tasks": "https://support.google.com/gemini/answer/17094507?hl=en",
        "release-notes": "https://gemini.google/release-notes/",
    })

add(key="openclaw", section="products", type="product",
    title="OpenClaw", year=2026, venue="Open-source system",
    tags=["product", "open-source", "self-hosted", "memory", "messaging"],
    summary="Open-source, self-hosted personal AI assistant that runs on the user's Mac, Windows, or Linux machine, talks over chat apps such as WhatsApp, Telegram, Discord, Slack, and iMessage, and keeps sessions, memory, and credentials on the user's hardware.",
    urls={
        "official": "https://openclaw.ai/",
        "docs": "https://docs.openclaw.ai/",
        "code": "https://github.com/openclaw/openclaw/",
    })

add(key="pi-inflection", section="products", type="product",
    title="Pi (Inflection AI)", year=2023, venue="Product",
    tags=["product", "companion", "memory", "personalization"],
    summary="Inflection's 'personal AI' for conversation, planning, reminders, and voice, with user-facing memory controls. Closer to a companion/coach than a tool-using life agent; included because it is a mature personal-AI product with persistent memory.",
    urls={
        "official": "https://hey.pi.ai/",
        "memory": "https://help.pi.ai/en/articles/15425697-pi-s-memory",
    })

add(key="rabbit-r1", section="products", type="product",
    title="rabbit r1 and rabbit OS3", year=2024, venue="Product",
    tags=["product", "hardware", "memory", "skills"],
    summary="Pocket AI device officially described as a personal assistant you talk to with a button; rabbit's OS3 launch presents an agentic operating system with persistent memory, skills, and connected computers. Included as a hardware personal-assistant product; capability claims should be read from official pages rather than third-party reviews.",
    urls={
        "official": "https://www.rabbit.tech/rabbit-r1",
        "os3": "https://www.rabbit.tech/newsroom/rabbitos-3-launch",
    })

add(key="2310.08560", section="products", type="paper",
    tags=["system", "memory", "os-metaphor", "letta"],
    summary="Foundational systems paper treating an LLM as an OS with hierarchical memory management (MemGPT); the associated product now lives at Letta (memgpt.ai redirects there).",
    urls={"project": "https://research.memgpt.ai", "official": "https://www.letta.com/"})

add(key="2504.19413", section="products", type="paper",
    tags=["system", "memory", "production"],
    summary="Mem0 describes a production-oriented long-term memory layer for AI agents, a widely used non-parametric memory substrate for personal assistants.")

add(key="2610.08699", section="products", type="paper",
    tags=["system", "open-source", "on-device", "personal-agent"],
    summary="Open-source personal-agent system aimed at running on everyday devices; use the GitHub repository (the nanomuse.cn homepage did not respond during link checking).",
    urls={"code": "https://github.com/nano-muse/nanoMuse"})

# ---------------------------------------------------------------------------
# Benchmarks & evaluation
# ---------------------------------------------------------------------------
add(key="2605.27141", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "proactivity", "memory", "long-horizon"],
    summary="End-to-end P&P benchmark: temporally ordered per-user task sequences with preferences scattered across fragmented interactions, plus proactive information-seeking and a pluggable memory interface.")

add(key="2509.26490", section="benchmarks", type="benchmark",
    tags=["benchmark", "life-services", "tool-use"],
    summary="VitaBench 1.0: interactive agents in realistic life-service applications (e.g., delivery, in-store, travel); the substrate later extended by VitaBench 2.0 toward personalization and proactivity.",
    urls={"project": "https://vitabench.github.io/"})

add(key="2611.40844", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "proactivity", "real-user-traces", "emotion"],
    summary="Personal intelligence benchmark built from long-horizon real-user daily traces, covering preference learning, need anticipation, and proactive help (NeurIPS 2026).",
    urls={"project": "https://agentmemoryworld.github.io/jarvis-bench/",
          "code": "https://github.com/AgentMemoryWorld/JARVIS-Bench"})

add(key="2608.10875", section="benchmarks", type="benchmark",
    tags=["benchmark", "proactivity", "persistence", "living-world"],
    summary="Asks whether a life agent stays proactive and persistent in a world that keeps changing while the agent is not being prompted, over week-scale rather than minute-scale tasks.")

add(key="2611.12393", section="benchmarks", type="benchmark",
    tags=["benchmark", "proactivity", "always-on", "task-discovery"],
    summary="Evaluates always-on workplace agents that must discover work in a simulated workspace and execute it without being handed a task statement.")

add(key="2503.00771", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "proactivity", "tool-use"],
    summary="ETAPP evaluates personalized tool-augmented LLMs along two explicit axes: personalization and proactivity.",
    urls={"code": "https://github.com/hypasd-art/ETAPP"})

add(key="2605.14678", section="benchmarks", type="benchmark",
    tags=["benchmark", "proactivity", "personal-assistant", "long-horizon"],
    summary="π-Bench: long-horizon personal-assistant workflows that require recognizing hidden intent and offering proactive help.")

add(key="2605.28108", section="benchmarks", type="benchmark",
    tags=["benchmark", "proactivity", "information-seeking", "long-lived"],
    summary="ATRBench ('Ask Now, Use Later') measures the proactivity gap: whether long-lived agents ask for information that only pays off in later tasks.")

add(key="2611.13015", section="benchmarks", type="benchmark",
    tags=["benchmark", "proactivity", "information-seeking", "decisions"],
    summary="Ask2Decide tests whether agents ask humans for missing facts that would actually change the optimal plan, rather than asking indiscriminately. Setting is general planning, but the question is central to personal assistants.",
    notes="Borderline: domains include operational planning, not only personal life.")

add(key="2611.07508", section="benchmarks", type="benchmark",
    tags=["benchmark", "delegation", "external-services", "platforms"],
    summary="DelegateEval evaluates platforms for personal agents that call external services on a user's behalf.")

add(key="2606.02470", section="benchmarks", type="benchmark",
    tags=["benchmark", "personal-apps", "MCP", "environment"],
    summary="MCP-Persona evaluates LLM agents on simulated real-world personal applications via MCP-style environment interfaces.",
    urls={"code": "https://github.com/wwh0411/MCP-Persona"})

add(key="2607.27354", section="benchmarks", type="benchmark",
    tags=["benchmark", "personal-assistant", "services"],
    summary="PAUSE is a user-centric benchmark for personal AI assistants in unified service environments.")

add(key="2507.21071", section="benchmarks", type="benchmark",
    tags=["benchmark", "mobile", "proactivity", "personalization", "GUI"],
    summary="FingerTip 20K benchmarks proactive intent prediction and personalized execution for mobile LLM agents.",
    urls={"code": "https://github.com/tsinghua-fib-lab/FingerTip-20K"})

add(key="2510.00177", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "proactivity", "cold-start"],
    summary="PrefDisco tests proactive personalized reasoning: asking questions to discover preferences in the cold start, then using them.")

add(key="2510.17132", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "latent-preferences"],
    summary="Evaluates whether models can discover latent, unstated preferences over multi-turn personalized interaction.")

add(key="2509.21730", section="benchmarks", type="benchmark",
    tags=["benchmark", "simulation", "proactivity", "personalization"],
    summary="ProPerSim uses user–assistant simulation in household scenarios to develop assistants that are both proactive and personalized.")

add(key="2608.04003", section="benchmarks", type="benchmark",
    tags=["benchmark", "personal-agent", "self-improvement", "persistence"],
    summary="PAST-Bench probes foundations of recursive self-improvement in personal agents, including controls that isolate the effect of persistence.",
    urls={"code": "https://github.com/Gen-Verse/PAST-Bench"})

add(key="2504.14225", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "persona", "memory"],
    summary="PersonaMem (from 'Know Me, Respond to Me'): large-scale dynamic user-profiling and personalized-response benchmark over long interaction histories, including preference evolution.",
    urls={"code": "https://github.com/bowen-upenn/PersonaMem",
          "data": "https://huggingface.co/datasets/bowen-upenn/PersonaMem-v1"})

add(key="2512.06688", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "memory", "implicit-persona"],
    summary="PersonaMem-v2 targets implicit user personas and agentic memory, including compact memory that is updated incrementally rather than by stuffing full histories.",
    urls={"data": "https://huggingface.co/datasets/bowen-upenn/PersonaMem-v2"})

add(key="2608.21381", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "omni-platform", "agentic-tasks"],
    summary="PersonaMem-v3 extends personal intelligence evaluation across platforms, combining user understanding, recommendation, and agentic tasks.")

add(key="2502.09597", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "preference-following"],
    summary="PrefEval measures whether LLMs actually follow user preferences in subsequent responses, a basic personalization test still widely used as a baseline.",
    urls={"project": "https://prefeval.github.io/"})

add(key="2402.17753", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "long-term-conversation", "canonical"],
    summary="LoCoMo: canonical benchmark for very long-term conversational memory of LLM agents.",
    urls={"project": "https://snap-research.github.io/locomo/"})

add(key="2410.10813", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "chat-assistant", "canonical"],
    summary="LongMemEval benchmarks chat assistants on long-term interactive memory, including updates and abstention, and has become a standard memory-assistant testbed.",
    urls={"code": "https://github.com/xiaowu0162/LongMemEval"})

add(key="2603.23231", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "personalization", "event-driven"],
    summary="PERMA benchmarks personalized memory agents with event-driven preference changes and more realistic task environments.",
    urls={"code": "https://github.com/MINE-USTC/PERMA"})

add(key="2507.05257", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "incremental", "forgetting"],
    summary="MemoryAgentBench evaluates agent memory through incremental multi-turn interactions, covering retrieval, learning, long-range understanding, and forgetting.")

add(key="2511.03506", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "hallucination", "safety"],
    summary="HaluMem evaluates hallucinations in agent memory systems across extraction, updating, and question answering (fabrication, conflict, omission).")

add(key="2510.27246", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "long-context", "BEAM"],
    summary="BEAM ('Beyond a Million Tokens') benchmarks long-term memory over coherent, very long conversational histories and studies methods for going beyond simple recall.")

add(key="2511.14937", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "privacy", "contextual-integrity"],
    summary="CIMemories tests whether persistent memory is disclosed only in context-appropriate ways, a privacy/governance benchmark rather than a pure recall test.")

add(key="2511.20857", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "test-time-learning", "evolution"],
    summary="Evo-Memory benchmarks self-evolving memory and test-time learning, rather than only static conversational recall.")

add(key="2511.13410", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "personalization", "dialogue"],
    summary="Mem-PAL (PAL-Bench) targets memory-based personalized dialogue assistants over long-term user–agent interaction.")

add(key="2603.25973", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "cross-domain", "lifelong"],
    summary="MemoryCD benchmarks long-context user memory for lifelong, cross-domain personalization.")

add(key="2602.01313", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "multi-party", "collaborative"],
    summary="EverMemBench evaluates long-horizon memory in multi-party collaborative dialogues, where information is produced by several participants and revised over time.",
    urls={"code": "https://github.com/EverMind-AI/EverMemBench"})

add(key="2603.01990", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "multimodal", "referential"],
    summary="ATM-Bench ('According to Me') evaluates long-term personalized referential memory QA over multi-source personal data, including implicit references and updates.",
    urls={"code": "https://github.com/JingbiaoMei/ATM-Bench"})

add(key="2502.20616", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "private-data", "RAG"],
    summary="PersonaBench (ACL 2025 Findings) evaluates whether models can understand personal information by accessing synthetic private user data.")

add(key="2612.01503", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "decision-critical"],
    summary="DC-Bench asks whether agent memory keeps the historical information that actually changes the correct next action, not merely whether facts can be recalled.",
    urls={"project": "https://dc-bench-memory.github.io/"})

add(key="2611.41580", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "multimodal", "long-term"],
    summary="OmniMemBench scales evaluation of long-term omni-modal agent memory over image, audio, and video interleaved with multi-session dialogue.",
    urls={"code": "https://github.com/jshmshijh/OmniMemBench",
          "data": "https://huggingface.co/datasets/jshmsjh/OmniMemBench"})

add(key="2611.37136", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "evolving-environment", "mobile"],
    summary="R²-MobileMemory separates early persistent memories from the current app state in year-scale bilingual phone worlds, testing whether agents should recall or recheck.")

add(key="2611.19752", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "staleness", "retrieval"],
    summary="StaleBench isolates stale retrieval: when an entity has multiple versions, similarity search need not prefer the current value, and standard retrieval metrics can rank memory policies backwards (EACL 2027 Findings).",
    urls={"code": "https://github.com/thenexuslab/stalebench-release"})

add(key="2611.20144", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "privacy", "sovereignty", "safety"],
    summary="HEAMS evaluates agent memory not only on task accuracy but on safety, privacy, and user sovereignty (correction, deletion, retention, poisoning).",
    urls={"code": "https://github.com/milatechtransfer/heams"})

add(key="2602.04482", section="benchmarks", type="benchmark",
    tags=["benchmark", "proactivity", "real-world-data"],
    summary="ProAgentBench evaluates LLM agents for proactive assistance using real-world data rather than purely synthetic prompts.")

add(key="2611.17806", section="context", type="benchmark",
    tags=["benchmark", "time", "session-rekindling", "proactivity"],
    summary="Session-rekindling evaluation of whether agents notice the passage of time after a conversational hiatus and adapt advice, rather than preparing the user for an event that has already passed.",
    urls={"code": "https://github.com/Adoreu2/session-rekindling-benchmark"})

add(key="2605.25535", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "personalization", "learning"],
    summary="PerMemBench ('Personalize-then-Store') benchmarks and learns personalized memory construction for long-horizon agents.",
    urls={"code": "https://github.com/yeonjun-in/PerMemBench"})

add(key="2601.16621", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "preference-utilization"],
    summary="RPEval studies how personalized memory shapes behavior, focusing on rational preference utilization rather than recall alone.",
    urls={"code": "https://github.com/XueyangFeng/RPEval"})

add(key="2601.13722", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "over-personalization"],
    summary="OP-Bench benchmarks over-personalization in memory-augmented conversational agents: using a preference when it should not apply.")

add(key="2604.20006", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "forgetting"],
    summary="Moves long-term memory evaluation from recall to forgetting: what a personalized agent should stop using.")

add(key="2609.05767", section="benchmarks", type="benchmark",
    tags=["benchmark", "memory", "forgetting", "safety"],
    summary="Studies what personal LLM assistants forget or fail to apply in later conversations, using everyday constraints such as allergies as a motivating case.")

add(key="2506.01262", section="benchmarks", type="benchmark",
    tags=["benchmark", "personalization", "assistant"],
    summary="HiCUPID: dataset and evaluation for LLMs as personalized assistants, an early comprehensive personalization-assistant bench.",
    urls={"code": "https://github.com/12kimih/HiCUPID"})

add(key="2604.01221", section="benchmarks", type="benchmark",
    tags=["benchmark", "personal-computer", "context", "files"],
    summary="HippoCamp benchmarks contextual agents on personal computers, including personal files and desktop context.",
    urls={"project": "https://hippocamp-ai.github.io/"})


add(key="personalagenteval", section="benchmarks", type="benchmark",
    title="PersonalAgentEval", year=2026, venue="Project / leaderboard",
    tags=["benchmark", "leaderboard", "personal-agent", "industry"],
    summary="Public personal-agent evaluation site and chronology (MatrAIx) with a leaderboard at personalagenteval.com. No arXiv paper was found under this name during curation; treat numbers on the site as primary and cite the live pages.",
    urls={"official": "https://personalagenteval.com/",
          "blog": "https://personalagenteval.com/blog/"})

add(key="2607.08768", section="benchmarks", type="benchmark",
    tags=["benchmark", "proactivity", "real-world-tasks"],
    summary="UniClawBench is a broader proactive-agent benchmark on real-world tasks; included as a related proactive evaluation resource rather than a strictly personal-life bench.",
    urls={"project": "https://uniclawbench.github.io/",
          "code": "https://github.com/HKU-MMLab/UniClawBench"},
    notes="Borderline: proactive agents, not always person-grounded.")

# ---------------------------------------------------------------------------
# Memory methods
# ---------------------------------------------------------------------------
add(key="2611.25855", section="memory", type="paper",
    tags=["memory", "beliefs", "evolving-preferences", "personalization"],
    summary="Treats memory as the assistant's beliefs about the user (with evidence, scope, and validity) rather than raw traces, targeting evolving preferences that are rarely fully stated.")

add(key="2611.25705", section="memory", type="paper",
    tags=["memory", "graphs", "insights", "personalization"],
    summary="STARK uses a dual graph of episodes and insights so agents remember not only what happened but how events shaped user behavior, and can transfer structure across users (IAAI-2027).")

add(key="2611.33005", section="memory", type="paper",
    tags=["memory", "utility", "personalization"],
    summary="Leto argues that memory should be valued by whether it improves the next answer, not only by fidelity to the past, using request-time replay and outcome-driven selection.")

add(key="2611.15315", section="memory", type="paper",
    tags=["memory", "portability", "model-decoupled"],
    summary="MIGRO stores long-term memory as model-decoupled persistent state (precise storage, approximate organization, query-time selection) so experience can be handed across models.",
    urls={"code": "https://github.com/zOUMINGXI/MIGRO"})

add(key="2611.17068", section="memory", type="paper",
    tags=["memory", "program-evolution", "search"],
    summary="MAPE uses program evolution to search over agent memory designs, rather than hand-crafting a single memory module, and reports transferable patterns such as keeping raw dialogue as evidence.",
    urls={"code": "https://github.com/ash-ding/MAPE"})

add(key="2611.35707", section="memory", type="paper",
    tags=["memory", "parametric", "test-time", "internalization"],
    summary="TIMA studies test-time internalization and refinement of reusable latent memory, addressing memories that are either fleeting context or frozen pretrained modules.")

add(key="2611.41270", section="memory", type="paper",
    tags=["memory", "world-model", "update"],
    summary="WMem models memory dynamics with world models so updates are less likely to silently delete useful information.")

add(key="2611.40860", section="memory", type="paper",
    tags=["memory", "personalization", "gist", "KV"],
    summary="GistPilot compresses user history into a fixed-length gist-trace KV prefix that guides whether and how to access external memory.")

add(key="2611.41123", section="memory", type="paper",
    tags=["memory", "personalization", "dual-memory", "evolution"],
    summary="PRISM jointly models user memory and agent memory with a structured memory graph that evolves with user needs. (Name collision: a different 2026 paper also uses the short name PRISM for proactivity.)")

add(key="2611.10683", section="memory", type="paper",
    tags=["memory", "evolving-preferences", "retrieval"],
    summary="TransMem is transition-aware retrieval for evolving personal memory (NeurIPS 2026), targeting preference and fact changes rather than static similarity.")

add(key="2611.21998", section="memory", type="paper",
    tags=["memory", "KV-cache", "personal-assistant", "systems"],
    summary="KV-LTM stores per-session text together with a reader KV cache as a long-term memory layer for personal assistants, avoiding repeated prefill while keeping the source text as the record.")

add(key="2611.22113", section="memory", type="paper",
    tags=["memory", "conflict", "staleness", "routing"],
    summary="RegimeCouncil routes memory conflicts between local and global advisors using paired evidence, instead of always suppressing one fact or globally distrusting memory after a stale hit.")

add(key="2611.22102", section="memory", type="paper",
    tags=["memory", "evolution", "operators"],
    summary="EvoDisco treats memory evolution as a learned policy over operators (Abstract, Refine, Bridge, Reframe) rather than a fixed rewrite schedule.")

add(key="2611.17338", section="memory", type="paper",
    tags=["memory", "forgetting", "risk"],
    summary="Analyzes hard-deletion risk: mistakenly dropping a query-critical fact is far more damaging than keeping an extra one, so forgetting should be cost-sensitive.")

add(key="2611.34624", section="memory", type="paper",
    tags=["memory", "harness", "optimization"],
    summary="HoMe iteratively optimizes the harness of an assistant memory system (build, maintain, retrieve, answer) from session-level traces, rather than only swapping retrieval algorithms.",
    urls={"code": "https://github.com/agentscope-ai/ReMe",
          "project": "https://reme.agentscope.io/en/plugins/home"})

add(key="2611.17808", section="memory", type="paper",
    tags=["memory", "context-management", "long-horizon"],
    summary="CarryOn separates compact execution state from cited fine-grained evidence and learns what to keep in context for long-horizon agents, without an extra context-manager LLM call.")

add(key="2611.14320", section="memory", type="paper",
    tags=["memory", "reliability", "evidence"],
    summary="WikiTrace links stored insights back to success/failure summaries and raw traces so agents can audit memory instead of trusting lessons blindly.",
    urls={"code": "https://github.com/yukyeongleee/wikitrace"})

add(key="2611.15600", section="memory", type="paper",
    tags=["memory", "utility", "web-agent"],
    summary="MemCredit estimates the marginal decision-time utility of a memory, then retrieves by predicted utility under a token budget rather than by semantic similarity alone. Evaluated in long-horizon web agents.")

add(key="2611.15729", section="memory", type="paper",
    tags=["memory", "disambiguation", "enterprise", "governance"],
    summary="DISCERN argues that persistent memory fails on disambiguation, tense, and abstention more than on raw recall, and advocates preserve-at-write, resolve-at-read. Setting is enterprise sales-agent memory; the diagnosis transfers to personal memory.")

add(key="2502.05589", section="memory", type="paper",
    tags=["memory", "construction", "retrieval", "dialogue"],
    summary="Studies how to construct and retrieve memory for personalized conversational agents, an influential 2025 method paper on the memory pipeline itself.")

add(key="2503.08026", section="memory", type="paper",
    tags=["memory", "reflection", "dialogue", "personalization"],
    summary="Reflective Memory Management (RMM) for long-term personalized dialogue agents, combining prospective and retrospective memory updates.")

add(key="2511.13593", section="memory", type="paper",
    tags=["memory", "omni-memory", "self-evolving", "personalization"],
    summary="O-Mem is an omni memory system for personalized, long-horizon, self-evolving agents.")

add(key="2606.16707", section="memory", type="paper",
    tags=["memory", "executable", "personalization"],
    summary="User as Code stores personalized agent memory as executable programs rather than only retrieved text.")

add(key="2606.21144", section="memory", type="paper",
    tags=["memory", "adaptive-policy", "what-to-remember"],
    summary="AdaMem learns an adaptive policy for what to remember in personalized agents, instead of using a fixed write rule.",
    urls={"code": "https://github.com/galaxyChen/AdaMem"})

add(key="2510.09720", section="memory", type="paper",
    tags=["memory", "preference-update", "long-term"],
    summary="Preference-aware memory update for long-term LLM agents, so writes and revisions track preference change rather than treating all new text equally.")

add(key="2611.22179", section="memory", type="paper",
    tags=["memory", "minimalism", "evaluation", "NeurIPS"],
    summary="Shows a deliberately minimal RAG memory (BRIDGE) can match heavier stacks on several memory benches, and argues current benches often measure retrieval rather than whether memory helps the agent do the task (NeurIPS 2026).")

add(key="2611.26361", section="memory", type="paper",
    tags=["memory", "dosage", "self-distillation", "deployment"],
    summary="Deployment lesson: how much an agent should remember is a property of the model, not only of the memory module; self-distilled lessons and guidelines can help or hurt depending on dose (IAAI 2027 Oral).")

add(key="2612.01725", section="memory", type="paper",
    tags=["memory", "emotion", "personalization"],
    summary="EMMA disentangles emotion from general context and manages it differently, aiming to improve long-term personalized dialogue without flattening affect into ordinary tokens.")

add(key="2601.07468", section="context", type="paper",
    tags=["memory", "time", "semantics"],
    summary="Argues that personal-agent memory should be organized by event time and temporal semantics, not only by dialogue-turn time.")

# ---------------------------------------------------------------------------
# Personalization methods
# ---------------------------------------------------------------------------
add(key="2611.36908", section="personalization", type="paper",
    tags=["personalization", "long-horizon", "preference-injection"],
    summary="AutoPersona continuously injects personalization into long-horizon multi-stage tasks, arguing that retrieving memory once is not enough for preferences to stay in force along a tool-using chain.")

add(key="2611.29062", section="personalization", type="paper",
    tags=["personalization", "harness", "code-generation"],
    summary="HyperHarness learns to generate a personalized, executable retrieval-and-answering harness from a user's history, instead of one shared memory workflow or per-user online search.")

add(key="2611.17007", section="personalization", type="paper",
    tags=["personalization", "skills", "adapters", "routing"],
    summary="Skill Adapter personalizes general-purpose skills with evolving adapters distilled from user requirements and execution feedback, routed online to the current subtask.")

add(key="2611.07820", section="personalization", type="paper",
    tags=["personalization", "embeddings", "LoRA"],
    summary="Axis-LoRA probes and adapts embedding models for personalization, a lightweight parameter-level route to user-specific retrieval.",
    urls={"code": "https://github.com/dohoonkim-ai/axis-lora"})

add(key="2611.39784", section="personalization", type="paper",
    tags=["personalization", "post-deployment", "sleep-time", "learning"],
    summary="Sleep-Time Training internalizes corrections, latent preferences, and effective strategies from deployment experience into the policy so a persistent personal assistant can keep improving after release.")

add(key="2611.13457", section="personalization", type="paper",
    tags=["personalization", "proactivity", "local-agent", "observation"],
    summary="Deep Personalization / Coco: a local proactive desktop assistant that continuously observes activity, maintains a long-term user model, and learns when to intervene from implicit feedback; also releases OSWorld-Persona.")

add(key="2611.14017", section="personalization", type="paper",
    tags=["personalization", "memory", "credit-assignment", "RL"],
    summary="Learns per-user memory rubrics for what to add, edit, or discard, using rubric-guided credit assignment rather than only terminal QA reward (WSDM 2027).")

add(key="2609.02265", section="personalization", type="paper",
    tags=["personalization", "preference-drift", "poisoning", "safety"],
    summary="CAPTURE disentangles legitimate preference drift from memory poisoning in personalized LLM agents, a core update-vs-attack problem.")

add(key="2611.09919", section="personalization", type="paper",
    tags=["personalization", "values", "alignment"],
    summary="Personalizes alignment with Schwartz-style human value profiles rather than personas or demographics, first identifying which values a query implicates (EMNLP 2026 Main).")

add(key="2511.02208", section="personalization", type="paper",
    tags=["personalization", "proactivity", "training"],
    summary="Training recipe for agents that are jointly proactive and personalized, an explicit P&P training paper rather than an evaluation-only study.")

add(key="2605.23382", section="personalization", type="paper",
    tags=["personalization", "RL", "preferences"],
    summary="A framework for personalized agentic RL that moves the training objective from task correctness toward user preference.")

add(key="2606.05828", section="personalization", type="paper",
    tags=["personalization", "implicit-preferences", "harness", "skills"],
    summary="Uses statistical priors over implicit preferences and treats skill selection as a local harness problem for personal agents.")

add(key="2406.05925", section="personalization", type="paper",
    tags=["personalization", "long-term-dialogue", "canonical"],
    summary="LD-Agent ('Hello Again!'): an early LLM-powered personalized agent for long-term dialogue, a canonical 2024 system in this line.",
    urls={"code": "https://github.com/leolee99/LD-Agent"})

add(key="2506.06254", section="personalization", type="paper",
    tags=["personalization", "memory", "action"],
    summary="PersonaAgent bridges memory and action for personalized LLM agents, arguing that a stored persona must actually change what the agent does (ACL 2026).")

add(key="2304.11406", section="personalization", type="paper",
    tags=["personalization", "canonical", "benchmark", "LaMP"],
    summary="LaMP is a canonical personalization benchmark and problem formulation for LLMs (not agentic tool use), still a standard citation for personalized generation.")

add(key="2611.19700", section="personalization", type="paper",
    tags=["personalization", "test-time-adaptation", "weights-vs-context"],
    summary="Compares test-time adaptation in context, in weights, or both, for agents that repeatedly inhabit the same environment (repo, database, or app suite). Relevant to personal assistants, though the environments are not only personal lives.",
    notes="Borderline general adaptation; included because personal agents face the same context-vs-weights question.")

add(key="2602.16173", section="personalization", type="paper",
    tags=["personalization", "human-feedback", "learning"],
    summary="Learns personalized agents from human feedback, targeting idiosyncratic, evolving preferences that static profiles and offline preference models miss.")

add(key="2510.22765", section="personalization", type="paper",
    tags=["personalization", "KV-cache", "multimodal"],
    summary="Jarvis personalizes a VLM assistant via personal KV-cache retrieval rather than only prompt-stuffed profiles.")

# ---------------------------------------------------------------------------
# Proactivity
# ---------------------------------------------------------------------------
add(key="2410.12361", section="proactivity", type="paper",
    tags=["proactivity", "canonical", "active-assistance"],
    summary="Influential 2024 paper that frames the shift from reactive LLM agents to agents that offer assistance without an explicit request.")

add(key="2611.30895", section="proactivity", type="paper",
    tags=["proactivity", "evidence", "timing", "evaluation"],
    summary="Shows that some embodied proactive-assistance benches reward knowing *when* to speak more than *seeing* evidence, and trains models to wait for observational evidence rather than the clock.")

add(key="2611.28947", section="proactivity", type="paper",
    tags=["proactivity", "perception", "computer-use"],
    summary="NightWatch adds a continuous, time-grounded perception layer to computer-use agents so they keep watching the interface instead of acting on a stale screenshot. Setting is CUA, not a full life assistant.")

add(key="2612.00191", section="proactivity", type="paper",
    tags=["proactivity", "compute", "anticipation"],
    summary="Studies proactive compute: doing useful work from environmental context before a task arrives, and how budget forcing scales that work.",
    urls={"project": "https://proactive-compute.stanford.edu/"})

add(key="2611.09792", section="proactivity", type="paper",
    tags=["proactivity", "intervention", "causal-eval"],
    summary="Causal evaluation of *when to intervene on an agent run* (audit, stop, or escalate) rather than when to interrupt a user. Included because intervention timing is shared machinery; it is not a user-facing reminder paper.")

add(key="2605.25971", section="proactivity", type="paper",
    tags=["proactivity", "idle-time", "learning"],
    summary="Anticipate and Learn: uses idle-time compute in proactive agents to anticipate needs and improve over time.",
    urls={"code": "https://github.com/AgentACE-AI/ProAct"})

add(key="2605.30152", section="proactivity", type="paper",
    tags=["proactivity", "timing", "controllers"],
    summary="Asks whether deciding *when* to act requires a large LLM, or whether a lighter controller can trigger a stronger model only when needed.")

add(key="2609.32255", section="proactivity", type="paper",
    tags=["proactivity", "uncertainty", "clarification", "world-check"],
    summary="Routes uncertainty for proactive agents: clarify with the user versus verify against the world, instead of always asking or always acting.")

add(key="2501.00383", section="proactivity", type="paper",
    tags=["proactivity", "inner-thoughts", "dialogue"],
    summary="Proactive conversational agents with an inner-thought process for deciding whether and how to take the initiative.")

add(key="2005.01322", section="proactivity", type="paper",
    tags=["proactivity", "HCI", "canonical", "voice"],
    summary="Canonical HCI paper on building proactive voice assistants: when and how (not) to interact, still a useful prior for interruption cost and initiative.")

add(key="2601.09926", section="proactivity", type="paper",
    tags=["proactivity", "personalization", "knowledge-gaps"],
    summary="PROPER Agents model user knowledge gaps to drive proactive, personalized assistance rather than mistimed clarification or ungrounded extrapolation (ACL 2026).",
    urls={"code": "https://github.com/i-kiran/ProPer-Agent"})

add(key="2602.01532", section="proactivity", type="paper",
    tags=["proactivity", "risk", "uncertainty", "deliberation"],
    summary="A different PRISM (Festina Lente): risk-sensitive, uncertainty-aware deliberation for when a proactive agent should slow down rather than act.",
    urls={"project": "https://prism-festinalente.github.io/"})

# ---------------------------------------------------------------------------
# Context / world / time
# ---------------------------------------------------------------------------
add(key="2611.16492", section="context", type="paper",
    tags=["context", "time", "space", "evidence", "personal-agent"],
    summary="Proposes a dual-axis, evidence-grounded context substrate for personal agents: a time axis for events, validity, and write time, and a space axis as an entity–relation graph anchored to immutable sources, covering query, insight, triage, and proactive reminders.")

add(key="2611.08644", section="context", type="paper",
    tags=["context", "behavioral-learning", "persistence"],
    summary="Decision Context: persistent behavioral learning so an agent keeps the decision-relevant context that later choices depend on (NeurIPS 2026 workshop on personalized, aligned, long-term agents).")


# ---------------------------------------------------------------------------
# Delegation & authority
# ---------------------------------------------------------------------------
add(key="2611.09730", section="delegation", type="paper",
    tags=["delegation", "authority", "human-preferences", "everyday"],
    summary="Studies what people want to delegate to agentic AI versus preserve for themselves across everyday life domains.")

add(key="2611.15515", section="delegation", type="paper",
    tags=["delegation", "incentives", "runtime", "personal-agent"],
    summary="Incentive-Responsive Agents: runtime contracts over compute, memory budget, and tool permissions for long-term personal agents, arguing that incentives written only in the prompt and not consumed by the policy do not work.")

add(key="2611.17639", section="delegation", type="paper",
    tags=["delegation", "authority", "tool-observations", "irreversible-actions"],
    summary="Uses presupposition theory to study whether an agent trusts its tools or the user before irreversible acts (cancel a booking, delete a folder) when the two conflict.")

# ---------------------------------------------------------------------------
# Safety, privacy, governance
# ---------------------------------------------------------------------------
add(key="2611.07554", section="safety", type="paper",
    tags=["safety", "memory", "overgeneralization"],
    summary="The Memory Trap: language agents overgeneralize from benign interactions, turning ordinary history into harmful or over-broad regularities.")

add(key="2611.22697", section="safety", type="paper",
    tags=["safety", "preferences", "over-generalization", "omission"],
    summary="Shows that a stored preference for brevity can silently strip decision-critical information and induce the assistant to make value-laden choices the user did not actually authorize.")

add(key="2611.21650", section="safety", type="paper",
    tags=["safety", "sycophancy", "personalization"],
    summary="Traces how preference data and inference-time personalization can increase inappropriate agreement (sycophancy), especially when a matching user profile is placed immediately before the query.")

add(key="2510.09905", section="safety", type="paper",
    tags=["safety", "memory", "emotion", "personalization"],
    summary="The Personalization Trap: user memory can alter emotional reasoning, a warning about unintended effects of persistent personal state.")

add(key="2601.17887", section="safety", type="paper",
    tags=["safety", "personalization", "dialogue"],
    summary="Shows how personalization can legitimize risky behavior in dialogue agents, with an associated safety benchmark (PS-Bench).",
    urls={"code": "https://github.com/MuyuenLP/PS-Bench"})

add(key="2602.08412", section="safety", type="paper",
    tags=["safety", "openclaw", "attacks", "personal-agent"],
    summary="Formalizes and benchmarks attacks that turn a personalized, long-lived assistant (OpenClaw-style) into a 'double agent'.",
    urls={"code": "https://github.com/AstorYH/PASB"})

add(key="2607.05189", section="safety", type="paper",
    tags=["safety", "memory-injection", "persistent-agent"],
    summary="Stealthy memory injection in persistent personal agents that remember injected content but do not tell the user.")

add(key="2610.13886", section="safety", type="paper",
    tags=["safety", "red-team", "multi-service"],
    summary="X-AgentRed red-teams personal agents in evolving multi-service ecosystems.",
    urls={"project": "https://yeonsungjung.github.io/projects/x-agentred/"})

add(key="2505.18882", section="safety", type="paper",
    tags=["safety", "personalization", "benchmark"],
    summary="Personalized safety in LLMs: a benchmark and a planning-based agent approach for user-specific safety constraints.")

add(key="2512.05065", section="safety", type="paper",
    tags=["safety", "privacy", "contextual-integrity"],
    summary="Personalizes agent privacy decisions via logical entailment, connecting preference-specific sharing rules to contextual integrity.")

add(key="2605.06731", section="safety", type="paper",
    tags=["safety", "poisoning", "long-term-state"],
    summary="Shows how routine chats can slowly poison the long-term state of personalized agents without an obviously toxic turn.")

# ---------------------------------------------------------------------------
# Data, environment, trajectory (PA-relevant)
# ---------------------------------------------------------------------------
add(key="2612.02238", section="data-environment", type="paper",
    tags=["user-simulation", "evaluation", "environment"],
    summary="Trains identifiable latent-state dynamics for LLM user simulators to improve off-policy robustness when new agents are evaluated—an environment component for personalization and dialogue evaluation.")

add(key="2409.20163", section="data-environment", type="paper",
    tags=["simulation", "memory", "evaluation"],
    summary="MemSim is a Bayesian simulator for evaluating memory of LLM-based personal assistants, a reusable environment/tool for memory research.",
    urls={"code": "https://github.com/nuster1128/MemSim"})

add(key="2604.00842", section="data-environment", type="paper",
    tags=["environment", "proactivity", "user-simulation"],
    summary="Proactive Agent Research Environment: simulates active users in order to evaluate proactive assistants, rather than using a static request queue.")

# Deep Personalization already listed; OSWorld-Persona is part of that paper.

# ---------------------------------------------------------------------------
# Resources
# ---------------------------------------------------------------------------
add(key="awesome-personalized-rag-agent", section="resources", type="resource",
    title="Awesome-Personalized-RAG-Agent", year=2025, venue="GitHub list",
    tags=["resource", "awesome-list", "personalization", "RAG"],
    summary="Official companion list to 'A Survey of Personalization: From RAG to Agent'. Broader than personal agents; strong on personalized RAG.",
    urls={"official": "https://github.com/Applied-Machine-Learning-Lab/Awesome-Personalized-RAG-Agent"})

add(key="awesome-proactive-ai", section="resources", type="resource",
    title="Awesome Proactive AI", year=2026, venue="GitHub list",
    tags=["resource", "awesome-list", "proactivity"],
    summary="Curated list of work on proactive AI (initiative, timing, human factors). Broader than personal agents. The repository is LowEntropyAI/awesome-proactive-ai (the awesome-proactive-agent URL redirects there).",
    urls={"official": "https://github.com/LowEntropyAI/awesome-proactive-ai"})

add(key="awesome-muse", section="resources", type="resource",
    title="awesome-muse", year=2026, venue="GitHub list",
    tags=["resource", "awesome-list", "muse", "product"],
    summary="Community list of guides, use cases, tools, and news for Meta Muse specifically, not a research taxonomy of personal agents.",
    urls={"official": "https://github.com/cszach/awesome-muse"})

add(key="personal-llm-agents-survey-repo", section="resources", type="resource",
    title="Personal LLM Agents Survey repository", year=2024, venue="GitHub list",
    tags=["resource", "survey", "systems"],
    summary="Companion repository for Li et al.'s 2024 Personal LLM Agents survey.",
    urls={"official": "https://github.com/MobileLLM/Personal_LLM_Agents_Survey"})


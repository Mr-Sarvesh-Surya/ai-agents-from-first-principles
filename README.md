
# AI Agents From Scratch — Learning Project

Aim
---
This repository is a compact, hands-on learning project that implements a simple AI agent from scratch without relying on large frameworks. It's designed for study and experimentation: to understand core components (agent loop, memory, planning, state) by implementing them in plain Python.

Quick summary
---
- **Purpose:** Learn how to build a minimal, modular AI agent from first principles.
- **Audience:** Learners who want to understand agent internals, not production-ready code.
- **Approach:** Small, readable modules; no heavy frameworks — just Python and lightweight dependencies.

Quick start
---
1. Create and activate your Python environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt  # if present
```

2. Run the example agent (adjust path if needed):

```powershell
python -m agent.agent
```

Project layout (short, scannable)
---
Below is a concise table describing the main files and folders and what they do.

| File / Folder | Purpose (short) |
|---|---|
| pyproject.toml | Project metadata and optional dependencies. |
| README.md | This file — concise project overview and quick start. |
| test_llm.py | Minimal tests / experiments for the LLM wrapper. |
| agent/agent.py | Main agent loop and orchestration. Entry point for runs. |
| agent/memory.py | Memory component — stores and retrieves agent memories. |
| agent/planner.py | Planning module — creates plans / steps from goals. |
| agent/state.py | Agent state representation and state utilities. |
| documentation/ | Project documentation, design notes, and guides. |
| main/ | Optional example runners or integration code. |
| models/ | Placeholder for model artifacts or saved checkpoints. |
| notebooks/notes.md | Notes and explanations used while developing. |
| notebooks/experiments/ai_agents_from_scratch.ipynb | Interactive experiments, demos and explorations. |
| shared/llm.py | Lightweight LLM wrapper used by the agent (abstracts API). |
| shared/prompts.py | Prompt templates and prompt utilities. |
| shared/tools.py | Tooling utilities the agent can call (tool wrappers). |
| shared/utils.py | Small utilities (helpers, formatting, logging helpers). |

Design notes (short)
---
- The codebase separates responsibilities: `agent` contains core agent logic; `shared` contains reusable helpers and the LLM wrapper. Notebooks and `documentation` capture experimentation and design rationale.
- Keep modules small and readable — the aim is clarity and learning, not full production feature set.

Contributing & next steps
---
- Use the notebooks to experiment and extend components (memory, planner, tools).
- Add tests that assert behaviour in `test_llm.py` when you change the LLM wrapper.
- If you want, I can add a `requirements.txt`, example run script, or a short developer guide.

Contact / Attribution
---
This repo is educational. Use it to learn, adapt, and build — attribution appreciated if reused in tutorials.


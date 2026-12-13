# 🧠 12-Week AI Training Plan — AI Product Manager track

Goal: go from "uses AI tools" to **"designs, ships and evaluates AI products"**, with something real committed to GitHub every day.

Pace: ~45–60 min on weekdays, a longer build session on weekends. Each day = one entry in [`daily-log/`](daily-log/).

**Start date:** 13 Dec 2026

---

## Phase 1 — Foundations (Weeks 1–3)

| Week | Theme | Learn | Build / commit |
|---|---|---|---|
| 1 | How LLMs work | Tokens, context windows, temperature, pre-training vs fine-tuning, why models hallucinate | Explainer note "LLMs for PMs" in your own words |
| 2 | Prompt engineering | System prompts, few-shot examples, structured (JSON) output, chain-of-thought, prompt templates | `prompt-library` repo: 10 tested prompts for PM work (PRD draft, user-story writer, release notes) |
| 3 | Calling an LLM API | Claude API in Python, messages, streaming, cost & latency basics | Script that turns a messy meeting transcript into action items |

## Phase 2 — Building AI features (Weeks 4–7)

| Week | Theme | Learn | Build / commit |
|---|---|---|---|
| 4 | Embeddings & RAG | Embeddings, vector search, chunking, retrieval quality | "Ask my docs" bot over payments / UPI / SEBI notes |
| 5 | Tool use & agents | Function calling, MCP, agent loops, when *not* to use an agent | Agent that looks up a card BIN / payment status via mock APIs |
| 6 | Multi-agent workflows | Hand-offs, role agents, human-in-the-loop approval | Publish the BA → Dev → QA agent team as a repo with a demo |
| 7 | Guardrails & safety | Prompt injection, PII handling, refusal design, truth rules | Add guardrails + a "red team" test list to the job-search agent suite and publish it |

## Phase 3 — AI Product Management (Weeks 8–10)

| Week | Theme | Learn | Build / commit |
|---|---|---|---|
| 8 | Evaluation | Golden datasets, LLM-as-judge, accuracy vs helpfulness, regression tests for prompts | Eval harness: 30 test cases scoring the RAG bot |
| 9 | AI product strategy | Build vs buy, cost per query, latency budgets, model selection, AI UX patterns | AI PRD template + one full PRD (e.g. AI dispute-resolution assistant for card payments) |
| 10 | Metrics & launch | AI north-star metrics, feedback loops, A/B tests for AI features, responsible-AI review | Metrics dashboard spec + launch checklist for the PRD |

## Phase 4 — Capstone (Weeks 11–12)

| Week | Theme | Build / commit |
|---|---|---|
| 11 | Capstone build | **AI Payments Ops Copilot**: RAG over payment-rail docs + tools for transaction lookup + evals. Combines fintech domain with AI |
| 12 | Ship & show | README with architecture diagram, demo GIF, eval results, a LinkedIn post and a 2-minute walkthrough for interviews |

---

## Daily rhythm

1. **Learn** (20–30 min): one concept from the week's theme.
2. **Do** (20–30 min): write code, a prompt, a note or a test.
3. **Log** (5 min): copy [`daily-log/TEMPLATE.md`](daily-log/TEMPLATE.md) to `daily-log/YYYY-MM/YYYY-MM-DD.md`, fill it in and commit:
   ```bash
   git add daily-log && git commit -m "log: YYYY-MM-DD <topic>" && git push
   ```

The README's log section updates itself every day from these files.

## Resources

- Anthropic docs: prompt engineering, tool use, and the Claude API guides (docs.anthropic.com)
- *AI Engineering* by Chip Huyen: product-minded view of building with foundation models
- DeepLearning.AI short courses: prompt engineering, RAG, agents, evaluation
- Andrej Karpathy, "Intro to Large Language Models" (YouTube)

## Rules

- **Real work only.** One honest entry per day, even if small. Skipped days stay skipped.
- Every week ends with something pushed that a recruiter can open.

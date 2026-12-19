# BudgetMate

**Personal Finance Assistant · NLP Final Project — KBTU**

BudgetMate understands natural-language financial questions using a local Qwen model and performs calculations deterministically in Python.

## Features

| Intent | Example | Result |
| --- | --- | --- |
| Daily budget | I have 80,000 tenge for 20 days. | 4,000 tenge/day |
| Savings goal | How long to save 300k at 25k per month? | 12 months |
| Expense percentage | Rent is 60k and salary is 200k. | 30% |

The NLP engine extracts the intent and numerical fields. The finance engine handles the calculations, missing values and unsupported questions. Integration is still in progress.

## Getting started

### 1. Get the latest code

For an existing clone:

```powershell
git switch main
git pull origin main
```

For a new installation:

```powershell
git clone https://github.com/abnzrdev/budgetmate.git
cd budgetmate
```

### 2. Install requirements

- Python 3.9+
- [Ollama](https://ollama.com/download) — install and start the app
- Qwen 3.5 9B (Q4_K_M)
- Standard Python libraries only; no pip dependencies

Download the exact model used by the NLP engine:

```powershell
ollama pull qwen3.5:9b-q4_K_M
ollama list
```

Ollama must be running at `http://localhost:11434`. If it is not already running, start it with `ollama serve` in a separate terminal.

### 3. Test the engines independently

```powershell
python finance.py
python test_nlp.py
```

The finance script prints sample calculations. The NLP benchmark reports intent accuracy, exact-match extraction accuracy, error-handling checks and average response time. On Windows, use `py` instead of `python` if needed.

### 4. Verify GPU acceleration

Immediately after the NLP benchmark, run:

```powershell
ollama ps
```

| PROCESSOR | Meaning |
| --- | --- |
| 100% GPU | Model fully loaded on GPU |
| CPU/GPU | Model partially loaded on GPU |
| 100% CPU | Model loaded in system memory |

Ollama uses compatible GPUs when available and when memory permits. See the [hardware support guide](https://docs.ollama.com/gpu) and [GPU verification FAQ](https://docs.ollama.com/faq#how-can-i-tell-if-my-model-was-loaded-onto-the-gpu).

## Benchmark results

Model: `qwen3.5:9b-q4_K_M`. The results below are from the development benchmark, not unseen or end-to-end questions.

| Metric | Abenezer (CPU) | Makishev / GPU test |
| --- | --- | --- |
| Intent accuracy | 20/20 (100%) | Pending |
| Exact-match extraction | 20/20 (100%) | Pending |
| Simulated error handling | 4/4 | Pending |
| Average response time | 22.97 s | Pending |
| Processor | AMD Ryzen 5 5600H, 100% CPU | To verify |

For the GPU comparison, use the same model and test script. Record the GPU model, processor allocation from `ollama ps`, accuracy and average response time. GPU speedup has not yet been measured.

## Project structure

| File | Purpose |
| --- | --- |
| `nlp.py` | Local LLM intent classification and structured field extraction |
| `finance.py` | Financial calculations and validation |
| `test_nlp.py` | NLP development benchmark and mocked error tests |
| `questions.csv` | End-to-end test questions |
| `check.py` | End-to-end evaluation script |
| `bot.py` | Planned integration entry point |
| `REPORT.md` | Final report (planned) |

**Integration status:** `check.py` imports `reply` from `bot.py`. Run `python check.py` only after this integration is implemented.

## Team and progress

| Member | Responsibility | Branch |
| --- | --- | --- |
| Abenezer | NLP engineering and integration | `nlp-engine` |
| Makishev | Finance engine and testing | `algorithm-engine` |

- [x] Finance engine merged into main
- [x] NLP engine merged into main
- [x] NLP development benchmark
- [ ] Integrate both engines in bot.py
- [ ] Run GPU benchmark and compare performance
- [ ] Run end-to-end tests, including unseen questions
- [ ] Finalize REPORT.md and prepare the demo
- [ ] Prepare for the written exam

## Final submission

- `bot.py`
- `questions.csv`
- `REPORT.md`

## Team dashboard

[BudgetMate team workspace](https://nlp-final-team-workspace.rightmoose65536.chatgpt.site)

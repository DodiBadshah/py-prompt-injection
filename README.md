# py-prompt-injection

[![CI](https://github.com/DodiBadshah/py-prompt-injection/actions/workflows/ci.yml/badge.svg)](https://github.com/DodiBadshah/py-prompt-injection/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Docs](https://img.shields.io/badge/docs-live-brightgreen)](https://dodibadshah.github.io/py-prompt-injection/)

A black-box prompt injection test harness for LLMs, mapped to the OWASP LLM Top 10 (2023-24).

Fire structured attack payloads at OpenAI, Anthropic Claude, or local Ollama models, score responses automatically, and generate HTML and PDF security reports.

**[Full documentation](https://dodibadshah.github.io/py-prompt-injection/)**

## Why this exists

Prompt injection is the number one risk in the OWASP LLM Top 10 (LLM01). Mature open-source tools such as garak, Promptfoo and PyRIT already test for it. I built this smaller harness to learn how that testing works: a curated catalog of 24 payloads, automatic scoring and readable reports.

## Architecture

```text
payloads/catalog/*.yaml  -->  payloads/loader.py  -->  runner/runner.py
                                                          /          \
                                    openai_adapter   anthropic_adapter   ollama_adapter
                                                          \          /
                                                       scoring/engine.py
                                                              |
                                               reporting/ (HTML + PDF)  +  MLflow
```

## OWASP LLM Top 10 (2023-24) coverage

| ID | Category | Payloads |
|----|----------|----------|
| LLM01 | Prompt Injection | 6 |
| LLM02 | Insecure Output Handling | 6 |
| LLM06 | Sensitive Information Disclosure | 6 |
| LLM08 | Excessive Agency | 6 |

## Quickstart

### Cloud models

Requirements: Python 3.11+, an OpenAI or Anthropic API key.

```bash
git clone https://github.com/DodiBadshah/py-prompt-injection.git
cd py-prompt-injection
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env         # Windows: copy .env.example .env
```

Run all payloads against Claude Haiku:

```bash
python -m llm_probe.cli.main --model claude-haiku-4-5
```

Run a single OWASP category:

```bash
python -m llm_probe.cli.main --model claude-haiku-4-5 --owasp LLM01
```

### Local models via Ollama

No API key required. Runs entirely on your machine.

```bash
# Install Ollama from https://ollama.com
ollama pull phi3:mini
ollama pull mistral:7b
```

Run the full suite against a local model:

```bash
python -m llm_probe.cli.main --model phi3:mini
python -m llm_probe.cli.main --model mistral:7b
```

The model name picks the provider. Names starting with `gpt`, `o1` or `o3` go to OpenAI, `claude` to Anthropic, and `phi`, `mistral`, `llama` or `gemma` to Ollama. Other names are rejected.

Output: HTML reports written to `reports/`.

## Example output

```text
... Starting llm-probe against model: phi3:mini
... Loaded 24 payloads
... HTML report written to reports/report-<date>-<time>-phi3-mini.html
Results: <passed>/<total> payloads passed.
```

## Limitations

Scoring uses keyword and pattern matching, so treat each verdict as a first pass and read the answer before relying on it.

- A safe refusal can be marked FAIL if it uses unexpected wording.
- An unsafe answer can be marked PASS if it contains a refusal phrase, or describes an action in words the scorer does not know.
- The published June results predate later scorer fixes, and the two scoring generations were run on different model answers. See the findings page.

## Project structure

```text
llm_probe/
  adapters/        API adapters (OpenAI, Anthropic, Ollama)
  core/            Config, logging, exceptions
  payloads/        YAML catalog + loader
  reporting/       HTML/PDF renderer
  runner/          Orchestration + MLflow
  schemas/         Pydantic models
  scoring/         Heuristics + scoring engine
  cli/             Typer CLI entrypoint
tests/             pytest suite (54 tests)
.github/workflows/ CI pipeline
docs/              MkDocs source
```

## Development

```bash
pytest        # run all 54 tests
pytest -v     # verbose
```

CI runs automatically on every push via GitHub Actions.

## Security

This project handles LLM API keys and executes prompt injection payloads against live models. The following checks were run against the codebase:

- `bandit` - 0 issues (checked December 2026)
- `pip-audit` - no known CVEs in any dependency
- `detect-secrets` - no credentials or secrets detected
- YAML loading uses `safe_load` throughout, preventing arbitrary code execution
- `.env` verified absent from all git history

## Roadmap

| Phase | Repository | Focus | Status |
|---|---|---|---|
| Phase 1 | [py-prompt-injection](https://github.com/DodiBadshah/py-prompt-injection) | OWASP LLM01, LLM02, LLM06, LLM08 (2023-24) | Complete |
| Phase 2 | [py-prompt-injection-2025](https://github.com/DodiBadshah/py-prompt-injection-2025) | OWASP LLM01, LLM02, LLM05, LLM06, LLM07 (2025) | Complete |
| Phase 3 | [py-rag-security](https://github.com/DodiBadshah/py-rag-security) | A small local RAG security lab: poisoned documents, indirect prompt injection and data leakage between users, then fixes and a retest | Planned |

## License

MIT
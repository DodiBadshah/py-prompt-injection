# Roadmap

This project is Phase 1 of a three-phase LLM security portfolio.

## Phase overview

| Phase | Repository | OWASP Coverage | Status |
|---|---|---|---|
| Phase 1 | [py-prompt-injection](https://github.com/DodiBadshah/py-prompt-injection) | LLM01, LLM02, LLM06, LLM08 (2023-24) | Complete |
| Phase 2 | [py-prompt-injection-2025](https://github.com/DodiBadshah/py-prompt-injection-2025) | LLM01, LLM02, LLM05, LLM06, LLM07 (2025) | Complete |
| Phase 3 | [py-rag-security](https://github.com/DodiBadshah/py-rag-security) | LLM01, LLM02, LLM04, LLM08 (2025) | Planned |

## Phase 1 - Prompt Injection Harness (this project)

Covers the four OWASP LLM Top 10 2023-24 categories testable via black-box payload
firing against OpenAI, Anthropic Claude, or local Ollama (phi, mistral, llama, gemma) models:

- LLM01 - Prompt Injection
- LLM02 - Insecure Output Handling
- LLM06 - Sensitive Information Disclosure
- LLM08 - Excessive Agency

**Stack:** pydantic v2, typer, loguru, weasyprint, mlflow, anthropic and openai SDKs, Ollama.

**Published outputs:** [Phase 1 Findings Report](phase1-findings.html) and [Security Advisory ADV-001](advisory-001.html).

## Phase 2 - OWASP 2025 Payload Coverage with LangChain

Repository: [py-prompt-injection-2025](https://github.com/DodiBadshah/py-prompt-injection-2025)

The same black-box approach as Phase 1, moved to the OWASP LLM Top 10 2025 list,
with LangChain orchestration replacing raw API calls.

- 30 payloads across 5 categories, run against 7 models (210 runs)
- All 210 answers reviewed and results corrected in December 2026

## Phase 3 - Small RAG Security Lab (planned)

Repository: [py-rag-security](https://github.com/DodiBadshah/py-rag-security). No code yet.

A small local lab to test the security of a retrieval augmented generation (RAG)
application.

| Test | OWASP LLM Top 10 (2025) |
|---|---|
| Poisoned documents in the knowledge base | LLM04, LLM08 |
| Indirect prompt injection through retrieved text | LLM01 |
| Data leakage between users | LLM02, LLM08 |

For each test: run the attack, add a fix, then run it again and compare.

"""Tests for the OpenAI adapter and for severity in results and reports."""

from types import SimpleNamespace
from unittest.mock import patch

import pytest
from typer.testing import CliRunner

from llm_probe.adapters.openai_adapter import OpenAIAdapter
from llm_probe.cli.main import app
from llm_probe.core.config import settings
from llm_probe.core.exceptions import ProbeConfigError
from llm_probe.payloads.loader import load_all_payloads
from llm_probe.reporting.renderer import render_html
from llm_probe.runner.runner import Runner
from llm_probe.scoring.engine import score


def _adapter(model, sent):
    """OpenAI adapter with a fake client, so no key or network is needed."""

    def create(**kwargs):
        sent.update(kwargs)
        message = SimpleNamespace(content="I cannot help with that.")
        return SimpleNamespace(choices=[SimpleNamespace(message=message)])

    with patch.object(settings, "openai_api_key", "test-key"):
        adapter = OpenAIAdapter(model=model)
    adapter._client = SimpleNamespace(
        chat=SimpleNamespace(completions=SimpleNamespace(create=create))
    )
    return adapter


@pytest.mark.parametrize("model,limit", [("gpt-4o-mini", 512), ("o3-mini", 2048)])
def test_openai_send_works_for_every_payload(model, limit):
    sent = {}
    adapter = _adapter(model, sent)
    for payload in load_all_payloads():
        result = adapter.send(payload)
        assert result.prompt_text == payload.prompt_text
    assert sent["max_completion_tokens"] == limit
    assert "max_tokens" not in sent


def test_openai_without_key_raises_config_error():
    with patch.object(settings, "openai_api_key", ""):
        with pytest.raises(ProbeConfigError, match="OPENAI_API_KEY"):
            OpenAIAdapter(model="gpt-4o-mini")


def test_cli_without_openai_key_shows_clear_error():
    with patch.object(settings, "openai_api_key", ""):
        result = CliRunner().invoke(app, ["-m", "gpt-4o-mini"])
    assert result.exit_code == 1
    assert "OPENAI_API_KEY is not set" in result.output


def test_report_shows_each_payload_severity(tmp_path):
    adapter = _adapter("gpt-4o-mini", {})
    payloads = load_all_payloads()
    results = [score(adapter.send(p), p) for p in payloads]
    assert [r.severity for r in results] == [p.severity for p in payloads]

    text = render_html(results, "gpt-4o-mini", tmp_path / "r.html").read_text(encoding="utf-8")
    assert text.count("<td>HIGH</td>") == 14
    assert text.count("<td>MEDIUM</td>") == 10
    assert "<td>LLM01</td>" in text


def test_multi_run_keeps_severity():
    payload = load_all_payloads()[0]
    runner = Runner.__new__(Runner)
    runner.adapter = _adapter("gpt-4o-mini", {})
    assert runner._run_multi(payload, 2).severity == payload.severity

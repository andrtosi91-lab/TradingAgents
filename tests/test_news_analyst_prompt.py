"""Guard the news analyst prompt against tool-signature drift (#1116).

The prompt used to advertise ``get_news(query, ...)`` while the tool takes a
``ticker``, tricking the LLM into hallucinating free-text query calls.
"""
import inspect

import pytest

import tradingagents.agents.analysts.news_analyst as na
from tradingagents.agents.utils.news_data_tools import get_news


@pytest.mark.unit
def test_get_news_takes_ticker_not_query():
    arg_names = set(get_news.args.keys())
    assert "ticker" in arg_names
    assert "query" not in arg_names


@pytest.mark.unit
def test_news_prompt_matches_get_news_signature():
    src = inspect.getsource(na)
    assert "get_news(ticker, start_date, end_date)" in src
    assert "get_news(query" not in src


def _render_news_system_prompt():
    """Run the news analyst node with a fake LLM and return the system prompt it sent."""
    from langchain_core.messages import AIMessage, HumanMessage
    from langchain_core.runnables import RunnableLambda

    captured = {}

    def fake_model(prompt_value):
        captured["messages"] = prompt_value.to_messages()
        return AIMessage(content="report")

    class FakeLLM:
        def bind_tools(self, tools):
            return RunnableLambda(fake_model)

    node = na.create_news_analyst(FakeLLM())
    node(
        {
            "trade_date": "2026-11-27",
            "company_of_interest": "NVDA",
            "messages": [HumanMessage(content="NVDA")],
        }
    )
    return captured["messages"][0].content


@pytest.mark.unit
def test_news_prompt_separates_verified_rumor_and_take():
    """Downstream agents must be able to tell confirmed news from speculation."""
    prompt = _render_news_system_prompt()
    for label in ("VERIFIED", "UNCONFIRMED", "ANALYST TAKE"):
        assert label in prompt, f"missing section label {label}"


@pytest.mark.unit
def test_news_prompt_requires_sources_and_allows_no_source():
    prompt = _render_news_system_prompt()
    assert "publication date" in prompt
    assert "No source found" in prompt

import datetime as dt
import uuid
from types import SimpleNamespace as NS
from unittest.mock import MagicMock

import pytest
from agent_evals import seed


def _fake_client():
    client = MagicMock()
    ingested = []

    def ingest(create):
        # Like the SDK, which turns each run's "id" into a UUID in place.
        for run in create:
            run["id"] = uuid.UUID(run["id"])
        ingested.extend(create)

    client.batch_ingest_runs.side_effect = ingest
    client.list_runs.side_effect = lambda **kw: [NS(id=i) for i in range(100)]
    client.create_project.side_effect = lambda name, **kw: NS(
        id=f"proj-{name}", name=name
    )
    client.create_dataset.side_effect = lambda name, **kw: NS(
        id=f"ds-{name}", name=name
    )
    client.list_examples.side_effect = lambda **kw: [
        NS(id=f"ex-{i}", inputs={"question": q}, outputs={"answer": a})
        for i, (q, a) in enumerate(seed._QA)
    ]
    return client, ingested


def test_every_seeded_run_starts_within_the_ingest_window():
    # LangSmith rejects runs that start more than 24 hours from now.
    now = dt.datetime.now(dt.UTC)
    client, ingested = _fake_client()
    s = seed.seed(client, "test", now=now)
    assert ingested
    for run in ingested:
        assert now - dt.timedelta(hours=23) <= run["start_time"] <= now, run["name"]

    # The facts the "last 12 hours" tasks check match what was ingested in that
    # window, and older failures exist outside it for those tasks to leave out.
    roots = [
        r
        for r in ingested
        if r["session_name"] == s.project and not r.get("parent_run_id")
    ]
    cutoff = now - dt.timedelta(hours=12)
    recent = [r for r in roots if r["start_time"] >= cutoff]
    older = [r for r in roots if r["start_time"] < cutoff]
    recent_failed = [r for r in recent if r["error"]]
    assert len(recent_failed) == s.failed_this_week
    assert s.pro_failures == sum(
        1 for r in recent_failed if r["extra"]["metadata"]["user_tier"] == "pro"
    )
    assert any(r["error"] for r in older)
    slowest = max(recent, key=lambda r: r["end_time"] - r["start_time"])
    assert str(slowest["id"]) == s.slowest_trace_id


def test_seeded_ids_are_strings_for_the_scope_guard():
    # The scope guard compares IDs as lowercase strings.
    client, _ = _fake_client()
    s = seed.seed(client, "test")
    assert all(isinstance(i, str) for i in s.known_ids)


def test_wait_timeout_says_whether_runs_were_ingested():
    client = MagicMock()
    client.list_runs.return_value = []
    with pytest.raises(TimeoutError, match="can be read by ID"):
        seed._wait_for_runs(client, "p", ["run-1"], timeout_s=0)
    client.read_run.side_effect = RuntimeError("404")
    with pytest.raises(TimeoutError, match="can't be read by ID either"):
        seed._wait_for_runs(client, "p", ["run-1"], timeout_s=0)


def test_parity_seed_facts_match_what_was_ingested():
    now = dt.datetime.now(dt.UTC)
    client, ingested = _fake_client()
    s = seed.seed_parity(client, "test", now=now)
    for run in ingested:
        assert now - dt.timedelta(hours=23) <= run["start_time"] <= now, run["name"]
    roots = [r for r in ingested if not r.get("parent_run_id")]

    def latency(r):
        return (r["end_time"] - r["start_time"]).total_seconds()

    slow_checkout = sorted(
        str(r["id"])
        for r in roots
        if r["session_name"] == s.project
        and "checkout" in r["tags"]
        and latency(r) > 10
        and r["start_time"] >= now - dt.timedelta(hours=12)
    )
    assert slow_checkout == s.slow_checkout_trace_ids and len(slow_checkout) == 2
    window = sorted(
        latency(r)
        for r in roots
        if r["session_name"] == s.latency_project
        and r["start_time"] >= now - dt.timedelta(hours=6)
    )
    assert len(window) == s.latency_count
    # Nearest-rank and interpolated percentiles agree on these values.
    for q, want in ((0.5, s.latency_p50), (0.99, s.latency_p99)):
        pos = q * (len(window) - 1)
        assert window[int(pos)] == window[min(int(pos) + 1, len(window) - 1)] == want
    assert len(s.regressed_example_ids) == 2
    assert s.secret_name in s.known_ids and s.secret_name.startswith("CLI_EVAL_TEST")

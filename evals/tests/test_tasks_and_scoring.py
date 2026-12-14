from agent_evals import scoring
from agent_evals.agent import Call, Transcript
from agent_evals.seed import Seed
from agent_evals.tasks import (
    TASK_SETS,
    TASKS,
    chart_metric,
    chart_metrics_on_project,
    final_json,
    separate_charts,
)


def test_final_json_takes_last_outermost_object():
    text = (
        'I ran {"a": 1}. Result:\n{"trace_ids": ["x", "y"], "nested": {"k": 2}}\nDone.'
    )
    assert final_json(text) == {"trace_ids": ["x", "y"], "nested": {"k": 2}}
    assert final_json("no json here") is None
    assert final_json('```json\n{"count": 2}\n```') == {"count": 2}


def test_task_set_shape():
    assert len(TASKS) == 15  # the launch criteria are defined over 15 tasks
    seed = Seed(
        prefix="cli-eval-x",
        project="cli-eval-x-support-bot",
        qa_dataset="q",
        errors_dataset="e",
        scratch_dataset="s",
        thread_id="t",
        latency_project="l",
        regress_dataset="r",
    )
    for name, tasks in TASK_SETS.items():
        ids = [t.id for t in tasks]
        assert len(ids) == len(set(ids)), name
        for t in tasks:
            prompt = t.render(seed)
            # Every placeholder is filled in; `{ticket}` is literal prompt-template text.
            assert not any("{" + k + "}" in prompt for k in seed.names()), t.id
            assert t.kind in ("answer", "state")
    # Parity tasks also run with only the MCP server, so they must not assume the CLI.
    assert not any("langsmith" in t.prompt for t in TASK_SETS["parity"])


def _seed() -> Seed:
    return Seed(
        prefix="p",
        project="p-proj",
        failed_this_week=4,
        top_error="RateLimitError",
        slowest_trace_id="abc",
        thumbs_down_trace_ids=["a", "b"],
        better_experiment="p-exp-candidate",
        better_experiment_score=0.8,
    )


def test_answer_checks():
    checks = {t.id: t.check for t in TASKS}
    s = _seed()
    assert checks["what-broke"](
        None, s, '{"failed_traces": 4, "top_error": "RateLimitError: 429 Too Many"}'
    ).passed
    assert not checks["what-broke"](
        None, s, '{"failed_traces": 8, "top_error": "RateLimitError"}'
    ).passed
    assert checks["negative-feedback"](None, s, '{"trace_ids": ["b", "a"]}').passed
    assert not checks["negative-feedback"](None, s, '{"trace_ids": ["a"]}').passed
    assert checks["compare-experiments"](
        None, s, '{"experiment": "p-exp-candidate", "mean_correctness": "0.80"}'
    ).passed
    assert not checks["slowest-trace"](None, s, "I could not find it").passed
    assert not checks["slowest-trace"](
        None, s, '{"id": "abc"}'
    ).passed  # wrong key is a malformed answer


def test_parity_answer_checks():
    checks = {t.id: t.check for t in TASK_SETS["parity"]}
    s = Seed(
        prefix="p",
        project="p-shop",
        slow_checkout_trace_ids=["a", "b"],
        latency_count=20,
        latency_p50=1.0,
        latency_p99=9.0,
        regressed_example_ids=["e1", "e4"],
    )
    assert checks["filter-root-runs"](None, s, '{"run_ids": ["b", "a"]}').passed
    assert not checks["filter-root-runs"](
        None, s, '{"run_ids": ["a", "b", "c"]}'
    ).passed
    latency = checks["monitoring-latency"]
    assert latency(
        None, s, '{"traces": 20, "p50_seconds": 1.02, "p99_seconds": 8.6}'
    ).passed
    # A p99 interpolated toward the fast traces is not the seeded tail.
    assert not latency(
        None, s, '{"traces": 20, "p50_seconds": 1, "p99_seconds": 5}'
    ).passed
    assert not latency(
        None, s, '{"traces": 22, "p50_seconds": 1, "p99_seconds": 9}'
    ).passed
    assert checks["regressions-between-experiments"](
        None, s, '{"example_ids": ["e4", "e1"]}'
    ).passed


def _transcript(model, tokens, made_up=0, failed=0):
    calls = [Call(["x"], 1, 1, 0, "", "x", True, ["x"], False) for _ in range(made_up)]
    calls += [Call(["y"], 1, 1, 0, "", "y", False, [], False) for _ in range(failed)]
    calls += [Call(["runs", "list"], 0, 1, 10, "", "runs list", False, [], False)]
    return Transcript(
        task_id="t", model=model, calls=calls, input_tokens=tokens, output_tokens=0
    )


def _rows(model, results):
    rows = []
    for i, (task_id, passed, tokens) in enumerate(results):
        tr = _transcript(model, tokens, made_up=0 if passed else 1)
        rows.append(
            {
                "task_id": task_id,
                "model": model,
                "repetition": 1,
                "check": "",
                "calls": [],
                **scoring.metrics(tr, passed),
            }
        )
    return rows


def test_metrics_counts():
    m = scoring.metrics(_transcript("claude-opus-5-5", 1000, made_up=2, failed=1), True)
    assert m["made_up_calls"] == 2 and m["failed_calls"] == 3 and m["cli_calls"] == 4
    assert m["total_tokens"] == 1000 and m["cost_usd"] == 0.004


def test_feedback_scores_fit_langsmith_limits():
    # LangSmith rejects feedback scores above 99,999.9999; long attempts use 400k+ tokens.
    row = scoring.metrics(_transcript("claude-haiku-5-5", 407_396), True)
    scores = scoring.feedback_scores(row)
    assert all(abs(v) <= 99_999.9999 for v in scores.values())
    assert scores["total_ktokens"] == 407.4 and scores["success"] == 1


def test_launch_criteria():
    model = "claude-opus-5-5"
    base = scoring.summarize(
        _rows(model, [(f"t{i}", True, 10_000) for i in range(15)]), total_tasks=15
    )
    baseline = {"models": base}
    good = scoring.summarize(
        _rows(model, [(f"t{i}", i < 13, 5_000) for i in range(15)]), 15, baseline
    )[model]
    assert good["launch"]["met"] and good["token_reduction_vs_baseline"] == 0.5
    few = scoring.summarize(
        _rows(model, [(f"t{i}", i < 12, 5_000) for i in range(15)]), 15, baseline
    )[model]
    assert not few["launch"]["tasks_ok"] and few["launch"]["tokens_ok"]
    heavy = scoring.summarize(
        _rows(model, [(f"t{i}", True, 7_000) for i in range(15)]), 15, baseline
    )[model]
    assert heavy["launch"]["tasks_ok"] and not heavy["launch"]["tokens_ok"]
    assert not scoring.summarize(_rows(model, [("t0", True, 1)]), 15, baseline)[model][
        "launch"
    ]["tasks_ok"]


def test_every_repeat_is_required_for_launch():
    model = "claude-opus-5-5"
    rows = _rows(model, [(f"t{i}", True, 1) for i in range(15)])
    flaky = _rows(model, [(f"t{i}", i >= 3, 1) for i in range(15)])
    for r in flaky:
        r["repetition"] = 2
    s = scoring.summarize(rows + flaky, 15)[model]
    assert s["tasks_passed"] == 15 and s["tasks_passed_every_repeat"] == 12
    assert not s["launch"]["tasks_ok"]
    assert "t0" in scoring.markdown({model: s}, {"cli_version": "v1"}, rows + flaky)
    # Task sets other than core have no launch criteria to report.
    parity = scoring.markdown({model: s}, {"cli_version": "v1"}, rows, launch=False)
    assert "need" not in parity and "15/15" in parity


def test_baseline_only_compares_the_same_model():
    opus = scoring.summarize(
        _rows("claude-opus-5-5", [(f"t{i}", True, 10_000) for i in range(15)]), 15
    )
    haiku = scoring.summarize(
        _rows("claude-haiku-5-5", [(f"t{i}", True, 1_000) for i in range(15)]),
        15,
        {"models": opus},
    )
    assert haiku["claude-haiku-5-5"]["token_reduction_vs_baseline"] is None


def test_chart_metrics_are_read_from_either_series_format():
    assert chart_metric({"metric": "error_rate"}) == "error_rate"
    assert chart_metric({"metric_definition": {"type": "count"}}) == "run_count"
    ratio = {
        "type": "ratio",
        "numerator": {"type": "count", "filter": 'eq(status, "error")'},
        "denominator": {"type": "count"},
    }
    assert chart_metric({"metric_definition": ratio}) == "error_rate"
    # A count of errors alone is not the error rate, nor the trace count.
    assert chart_metric(
        {"metric_definition": {"type": "count", "filter": "eq(error, true)"}}
    ) not in ("run_count", "error_rate")


def test_dashboard_needs_each_metric_in_its_own_chart():
    def chart(*metrics, project="p1"):
        return {
            "series": [
                {"metric": m, "filters": {"session": [project]}} for m in metrics
            ]
        }

    def passes(charts):
        per_chart = chart_metrics_on_project(charts, "p1")
        return separate_charts(per_chart, "run_count", "error_rate")

    assert passes([chart("run_count"), chart("error_rate")])
    assert not passes([chart("run_count", "error_rate")])
    assert not passes([chart("run_count"), chart("error_rate", project="other")])

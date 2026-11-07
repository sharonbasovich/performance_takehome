"""Replay the public Task 1 example without a server, model, GPU, or network."""

import argparse
import json
from pathlib import Path

from benchmarks.metrics import fluidity, token_intervals

HERE = Path(__file__).resolve().parent


def measure(run: dict, workload: dict) -> dict:
    """Interpret the small, single-request trace format described in README.md."""
    result = {"run_id": run["run_id"]}
    events = run["events"]
    sent_ms = run["sent_ms"]
    times = [run["launch_ms"], run["ready_ms"], sent_ms]
    times.extend(event["at_ms"] for event in events)
    times.append(run["capture_end_ms"])
    if any(type(t) is not int or t < 0 for t in times) or times != sorted(times):
        return {**result, "status": "invalid", "reason": "invalid_clock"}

    finish = [event for event in events if event["kind"] == "finish"]
    done = [event for event in events if event["kind"] == "done"]
    if not done:
        return {**result, "status": "invalid", "reason": "incomplete_stream"}
    if (
        len(done) != 1
        or events[-1] is not done[0]
        or len(finish) != 1
        or events[-2] is not finish[0]
        or finish[0]["reason"] != "stop"
    ):
        return {**result, "status": "invalid", "reason": "invalid_completion"}

    chunks = [event for event in events if event["kind"] == "chunk"]
    answer_chunks = [chunk for chunk in chunks if chunk["channel"] == "answer"]
    answer = "".join(chunk["text"] for chunk in answer_chunks)
    expected = workload["prompts"][run["prompt_id"]]["expected_answer"]
    if answer.strip() != expected:
        return {**result, "status": "invalid", "reason": "incorrect_answer"}

    visible = next(chunk["at_ms"] for chunk in answer_chunks if chunk["text"].strip())
    result["first_visible_answer_ms"] = visible - sent_ms
    result["startup_ms"] = done[0]["at_ms"] - run["launch_ms"] if run["cold"] else None
    token_times_ms = [event["at_ms"] for event in events if event["kind"] == "token"]
    if not token_times_ms:
        return {**result, "status": "inconclusive", "reason": "missing_token_times"}

    intervals = token_intervals([(t - sent_ms) / 1000 for t in token_times_ms])
    slots = fluidity(
        intervals,
        workload["example_prefill_deadline_ms"] / 1000,
        workload["example_decode_deadline_ms"] / 1000,
    )
    return {
        **result,
        "status": "valid",
        "ttft_ms": token_times_ms[0] - sent_ms,
        "accepted_slots": slots.accepted_slots,
        "missed_slots": slots.missed_slots,
    }


def load_json(name: str) -> dict | list:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check the public expected results")
    args = parser.parse_args()

    workload = load_json("workload.json")
    traces = load_json("traces.json")
    if workload["schema_version"] != 1 or traces["schema_version"] != 1:
        parser.error("expected Task 1 preview schema version 1")
    reports = [measure(run, workload) for run in traces["runs"]]
    print(json.dumps(reports, indent=2))
    if args.check and reports != load_json("expected.json"):
        parser.exit(1, "Public replay did not match expected.json\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

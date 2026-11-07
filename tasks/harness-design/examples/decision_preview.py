"""Replay illustrative Task 2 keep/revert decisions with synthetic measurements."""

from dataclasses import dataclass
from statistics import median

MIN_SERIAL_GAIN_MS = 2
MAX_BURST_SLOWDOWN_MS = 10
MAX_STARTUP_SLOWDOWN_MS = 100


@dataclass(frozen=True)
class Measurements:
    serial_ttft_ms: tuple[int, ...]
    burst_ttft_ms: tuple[int, ...]
    startup_to_valid_ms: tuple[int, ...]
    outputs_valid: bool = True


def decide(incumbent: Measurements, candidate: Measurements | None) -> str:
    """Evaluate one trial against the last accepted image using the preview policy."""
    if candidate is None:
        return "reject: build failed"
    if not candidate.outputs_valid:
        return "reject: invalid output"
    startup_slowdown = max(candidate.startup_to_valid_ms) - max(incumbent.startup_to_valid_ms)
    if startup_slowdown > MAX_STARTUP_SLOWDOWN_MS:
        return "reject: startup regression"
    burst_slowdown = max(candidate.burst_ttft_ms) - max(incumbent.burst_ttft_ms)
    if burst_slowdown > MAX_BURST_SLOWDOWN_MS:
        return "reject: burst tail regression"
    serial_gain = median(incumbent.serial_ttft_ms) - median(candidate.serial_ttft_ms)
    if serial_gain < MIN_SERIAL_GAIN_MS:
        return "reject: serial gain too small"
    return "keep"


def main() -> None:
    accepted_name = "baseline"
    accepted = Measurements((40, 41, 41, 43, 44), (72, 74, 75, 76, 78, 80), (990, 1010))
    trials = (
        ("build-error", None, "reject: build failed"),
        (
            "invalid-fast",
            Measurements((29, 30, 31), (52, 54, 55, 56, 57, 58), (980, 1000), False),
            "reject: invalid output",
        ),
        (
            "fast-median",
            Measurements((36, 37, 38, 39, 40), (67, 68, 71, 72, 148, 250), (995, 1030)),
            "reject: burst tail regression",
        ),
        (
            "balanced",
            Measurements((37, 38, 39, 40, 41), (68, 70, 71, 72, 74, 76), (990, 1015)),
            "keep",
        ),
        (
            "startup-regression",
            Measurements((33, 34, 35), (66, 68, 70, 71, 72, 74), (1130, 1160)),
            "reject: startup regression",
        ),
        (
            "marginal",
            Measurements((37, 38, 39), (67, 68, 70, 71, 73, 76), (990, 1010)),
            "reject: serial gain too small",
        ),
    )

    print("Synthetic Task 2 decision preview")
    print("| Trial | Serial median ms | Burst median ms | Burst worst ms | Decision | Last good |")
    print("| --- | ---: | ---: | ---: | --- | --- |")
    for name, candidate, expected in trials:
        verdict = decide(accepted, candidate)
        if verdict != expected:
            raise SystemExit(f"{name}: expected {expected!r}, got {verdict!r}")
        if verdict == "keep" and candidate is not None:
            accepted_name = name
            accepted = candidate
        if candidate is not None and candidate.outputs_valid:
            values = (
                f"{median(candidate.serial_ttft_ms):g} | {median(candidate.burst_ttft_ms):g}"
                f" | {max(candidate.burst_ttft_ms)}"
            )
        else:
            values = "- | - | -"
        print(f"| {name} | {values} | {verdict} | {accepted_name} |")


if __name__ == "__main__":
    main()

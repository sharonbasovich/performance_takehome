# Task 1 public replay preview

From the repository root, run the public check with Python 3.11 or newer:

```bash
python -B -m tasks.benchmark-design.preview.replay --check
```

The command uses the checked-in synthetic events and the shared metric primitives.
It needs no dependencies, GPU, model, or network. It prints the measurements and
exits nonzero if they differ from the public expected results. This is an interface
example, not the candidate evaluator or a capture from LLMD.

| File | Role |
| --- | --- |
| [`workload.json`](workload.json) | One toy prompt, its answer check, and example playback deadlines |
| [`traces.json`](traces.json) | Synthetic recorder events keyed by opaque run IDs |
| [`expected.json`](expected.json) | Public expectations for the smoke check, separate from the evaluator's inputs |

The traces cover a correct response with leading whitespace, a decode stall, a wrong
answer, a truncated stream, and a completed answer with unresolved token timing. The
example returns per-request observations. Candidates choose workloads, sample sizes,
comparison thresholds, and uncertainty methods for their own suite.

## Timing and lifecycle

The preview uses a single request per run and integer milliseconds from a monotonic
clock. It records launch, readiness, request send, ordered response events, and end
of observation. A `chunk` carries text in the answer or reasoning channel. A `token`
is a distinct event with a verified receive time in the future live contract. The
synthetic examples supply these events directly. A successful stream has a normal
`finish` followed by `done`; stopping observation is recorded separately and does
not complete a stream.

- **TTFT** is request send to the first verified generated token in the declared
  population. This example includes both reasoning and answer tokens, including
  whitespace tokens. Empty chunks, role markers, and heartbeats never start that
  timer. Release the exact channel policy with the live recorder and keep it fixed
  across the comparison.
- **First visible answer** is a separate diagnostic. The example measures request
  send to the first answer chunk with non-whitespace text. A real observer should
  document any additional rendering conventions. The first sample's TTFT is 40 ms
  and its first non-whitespace answer arrives at 70 ms.
- **Decode timing** comes from independently established token times, not chunk
  counts or interpolation within a chunk. Apply the same playback deadlines to
  baseline and variant. A completed response without token timing cannot earn a
  passing token-timing result. The preview calls this `inconclusive` and still
  reports observable first visible answer and valid cold completion.
- **Cold startup** starts at the recorder's launch of a new server under the
  declared cold conditions. It ends at the first correct, completed generation
  from that launch. Record readiness and failed probe attempts separately. An
  incorrect or truncated response never satisfies the startup criterion. The toy
  answer check ignores leading/trailing whitespace; a release must pin the
  appropriate validity policy for its real workload.

In a live run, the recorder owns timestamps, launch identity, cache/warmup state,
request identity, completion events, and raw evidence. It must retain planned and
offered requests, including failures, plus client lag or timing uncertainty. Publish
how multiple requests and repeated cold attempts are represented before candidates
write evaluators. These toy traces use a single clock and do not certify the live
recorder, token adapter, or MI355X setup.

## Independent grading

Use the public examples to check the interface. A separate organizer-owned fixture
set should vary faults, severities, workloads, and healthy noise. Run candidates'
evaluators from a clean release checkout against evidence that carries no fault
label. Keep the expected outcomes with the grader. Compare missed regressions and
false alarms, and recognize inconclusive comparisons where sample size or noise
does not support a decision. A small smoke example by itself establishes none of
those rates.

Before release, the organizer still needs to freeze and exercise the actual plan
and event schemas, launch commands, pinned image/model/token adapter, independent
fixtures, and on-device checks. Dry-run setup from a candidate account and confirm
that the full run can include setup and cleanup within the original three-hour cap.

# Take-home improvements

The proposal comes from attempting all four tasks against the public draft.
The strongest parts of the take-home asked candidates to make decisions with
imperfect evidence. The hardest setup problems were access and interface gaps:
renting and preparing the GPU, replacing a missing recorder and independent
fixtures, working from a binary without source access, and arranging a private
puzzle handoff and comparable solver run.

These changes make the starting conditions and evidence easier to reproduce.
The public examples let an organizer rehearse all four task interfaces on a
CPU. They use synthetic inputs and can be run before a candidate starts.

| Change | Why it helps |
| --- | --- |
| [Candidate handoff](CANDIDATE_HANDOFF.md) with an invitation template and preflight | Have an organizer confirm the scored task, actual access, allowed AI use, accounting, deadlines and submission route in one place. The draft proposed GPU and API allowances, but our attempt had to arrange its own access. Rehearsing from a candidate account catches this before anyone spends their time budget. |
| Short decision summary with linked evidence | Our detailed reports made some important outcomes hard to find. The handoff asks for the decision, decisive comparison, limits and reproduction entry point up front. Keep the raw evidence available for reviewers who want to check it. |
| [Task 1 public replay](../tasks/benchmark-design/preview/README.md) and recorder contract | Whitespace and incomplete responses showed why the timing boundary and the definition of a completed cold start need to be fixed. The preview separates a verified first token from the first visible answer and uses separate public expectations. Independently authored fault and healthy-noise cases can then test discrimination without giving away grading labels. |
| [Task 2 preflight](../tasks/harness-design/READINESS.md) and [decision preview](../tasks/harness-design/examples/README.md) | Settle source/build access or configuration scope before the clock starts. Rehearse stock Pi and reviewer image access. The CPU example rejects a candidate that improves typical latency while its slowest burst request goes from 80 ms to 250 ms. It also shows rejection of build and output failures while keeping the last good image. An experiment table makes it possible to see what the agent proposed, what the harness accepted and what informed the next round. |
| [Task 3 quote and payment example](../tasks/compute-quant/examples/README.md) and evidence rules | Sparse quotes are a useful part of the exercise. The new example shows how unit conversion and payment dates can reverse a comparison. The follow-up asks what evidence is left when a quote disappears. The brief now distinguishes supplied assumptions, candidate choices and allowed outside material, and asks candidates to explain what would change their decision. |
| [Task 4 packaging rehearsal](../tasks/puzzle-design/rehearsal/README.md) and receipt guidance | A toy puzzle lets an organizer rehearse the private upload and verifier format without sharing a candidate's solution. The local check packages the exact sample files, reports their digests, and tests equivalent answers, malformed input and the answer size boundary. The protocol makes the organizer receipt and outage rules part of the preflight. |

The examples deliberately leave the substantive problems with the candidate.
For Task 1, the stronger test is unfamiliar faults and healthy noise. For Task 2,
it is repeated agent decisions under a fixed budget, including recovery and
well-justified rejections. For Task 3, change the evidence or contract terms and
check whether the reasoning still holds. For Task 4, separately assess the
reasoning, fair verification, and the outcome of one pinned Astra run.

## Run the public examples

From the repository root with Python 3.11 or newer:

```sh
python -B -m tasks.benchmark-design.preview.replay --check
python -B tasks/harness-design/examples/decision_preview.py
python -B tasks/compute-quant/examples/quote_timing.py
python -B tasks/puzzle-design/rehearsal/rehearse.py
```

## Organizer work before opening the assignments

| Task | What still needs organizer access or a release decision |
| --- | --- |
| 1 | Issue the MI355X lease, stage the pinned image and model, freeze the live recorder and token event contract, and rehearse a full run including export and cleanup within three hours. Maintain independent cases and their expected outcomes on the grading side. |
| 2 | Issue the GPU and metered coding-model access. Validate the pinned Pi distribution and launch command, confirm licensed source/build scope or release a configuration track, and rehearse pull and serving with reviewer permissions. Freeze the private workload and run it on the actual candidate image to establish performance. The decision preview uses synthetic measurements. |
| 3 | Freeze the synthetic case or an appropriately licensed market-data pack, the reference contract and the grading criteria. Run the reproduction pilot and choose private changed-input cases. The example runs locally, and the task requires no GPU. |
| 4 | Provide the private upload and authoritative timestamps, pin the Astra model/settings and budgets, isolate its inputs, and exercise the verifier sandbox and outage policy. The local example gives the organizer a known bundle to rehearse with. Official timing and resistance results require the organizer's run. |

Use the [handoff checklist](CANDIDATE_HANDOFF.md) to record each live check from
the candidate's or reviewer's permissions. The [release status](RELEASE_STATUS.md)
remains the reference for opening a cohort.

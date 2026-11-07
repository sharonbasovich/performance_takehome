# Public packaging rehearsal

Run this with Python 3.11+ before attempting timed authoring. The toy puzzle and
its worked answer are deliberately public.

```sh
python -B tasks/puzzle-design/rehearsal/rehearse.py
python -B tasks/puzzle-design/rehearsal/rehearse.py --bundle rehearsal.zip
```

The first command prints a local receipt with the bundle and statement digests
and the verifier outcomes. The second also creates a sample ZIP for testing an
upload path when the organizer provides one. It requires a new output filename.
The example checks the draft 16 KiB statement and 32 KiB answer limits. It
applies the 256 KiB bundle cap to both the ZIP and its expanded members for
this rehearsal. The organizer should publish the transport and exact byte
accounting used for the cohort.

An organizer can use the ZIP to rehearse receiving a bundle, recording a
server-side receipt, and confirming its digest with the candidate. For solver
delivery, use only the standalone [statement](puzzle.md). For verification, run
the checker with each answer on stdin. The sample checks actual constraints
and accepts equivalent answers.

The receipt covers local packaging and the sample verifier. Authoritative clocks,
an access-controlled upload, the verifier sandbox, and the pinned Astra run
require a rehearsal on the organizer's infrastructure.

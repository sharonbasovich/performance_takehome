# Candidate handoff

Fill this in for the chosen task and give it to the candidate with the invitation.
Before issuing an invitation, have someone start from the stated commit using
the same permissions and resources the candidate will receive. Ask them to
complete the preflight and a test submission. Record where and when each check
passed. See [release status](RELEASE_STATUS.md) for the requirements to invite
candidates.

| Confirm with the candidate | Organizer fills in |
| --- | --- |
| Scored task and expectations for optional work | Task name, required deliverables, how extra work is treated |
| Starter and rubric | Commit SHA, `takehome-start` tag, task brief and rubric |
| Effort, deadline, and contact | Expected active effort, deadline with time zone, person to contact |
| What counts toward the time limit | When the clock starts, how preparation and cleanup count, and how outages are handled |
| Compute and AI tools | Issued lease and credits, allowed agents and tools, how usage is metered, and how to stop before the cap |
| Working starting point | Access instructions, exact preflight commands, and what a pass looks like |
| Submission | Public PR instructions, artifact access checks, private channel where required, and receipt process |
| Evaluation | What will be checked from submitted evidence and what the organizer will run independently |

Keep credentials out of the invitation template and repository. Use the
organizer's access channel for secrets. Confirm readiness before starting a
timed run. Once started, candidate work follows the frozen task limits,
including Task 1's setup and cleanup and Task 4's packaging deadline.

## Preflight by task

| Task | Check on candidate permissions |
| --- | --- |
| 1. Benchmark design | Start the pinned server on the assigned MI355X, capture a valid cold start, replay the public CPU examples, and dry-run evidence export and cleanup. Give candidates the fixed recorder and trace contract. |
| 2. Harness design | Launch stock Pi with the allowed model and tools, build and start the baseline, pull a test image from the reviewer account, and confirm the resource limits. State which source and build access is issued. |
| 3. Compute Quant | Open the frozen quote pack, reproduce the worked example, and confirm the intended contract terms and outside data policy. |
| 4. Puzzle design | Send the public rehearsal bundle through the private channel, verify the receipt against the uploaded bytes, and rehearse solver input isolation and grading with the pinned profile. |

## Candidate submission summary

For Tasks 1–3, put these items first in the PR. Put raw traces, transcripts,
logs, and rerun commands in linked artifacts. Review everything that will be
public for credentials, personal data, and confidential material.

- Main decision or result and the metric or input that drove it.
- Strongest comparison, including a meaningful failure or tradeoff if observed.
- Limits on the conclusion, resources used, and one entry point for reproduction.
- Where relevant, identify what the agent proposed, what the harness decided,
  and any decisions the candidate made separately.

For Task 4, the public PR contains the statement, answer format, and frozen
commit. Use the private channel for the solution and evidence as described in
the [privacy instructions](../CONTRIBUTING.md#submission-privacy).

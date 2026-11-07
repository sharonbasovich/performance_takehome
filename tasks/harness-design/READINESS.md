# Task 2 release preflight

This checklist is for the organizer's dry run from a clean candidate account. Publish the
cohort's approved scope, commands, resource limits and access instructions once the checks
pass. The [draft release status](../../docs/RELEASE_STATUS.md) still applies.

| Check | Evidence to record before issuing an assignment |
| --- | --- |
| Optimization scope | State whether the pinned binary is the starting point for configuration/packaging changes or the cohort also has licensed LLMD source/build access. In the latter case, build once from that access and confirm distribution rights. |
| Stock Pi | Launch the organizer-pinned Pi 1.0.0 distribution with the released Node/dependency lock, a fresh `PI_CODING_AGENT_DIR` and the task-scoped metered coding model. Confirm the effective `read`, `bash`, `edit`, `write` tools and run a harmless file-read probe. Check that no personal resources were inherited. Record version, distribution digest, model/settings, effective tools and probe outcome. |
| Candidate account | Confirm the actual GPU lease and API cap, balance visibility, shutdown deadline, support contact, and how infrastructure outages affect the clock. Run the same smoke check with candidate-equivalent permissions. |
| Serving baseline | Stage the target snapshot and pinned baseline image on the assigned MI355X. Start the baseline with the published launch command and confirm a completed response. Use the organizer's known-answer probe to confirm valid output under the released isolation settings. |
| Registry and review | Pull a known image by digest with reviewer-equivalent access, confirm `linux/amd64` and the reported digest, then launch it on the assigned host using the published constraints. Verify the model mount is read-only, serving egress is disabled, valid inference completes, and shutdown succeeds. |

See the [stock Pi profile](../../agent-harness/README.md) for the intended isolation flags
and the [image contract](../../docs/IMAGE_CONTRACT.md) for the serving ABI. The actual Pi
bundle, model credentials, GPU and launch settings come from the organizer. Treat a failed
preflight as a setup issue before asking a candidate to spend their assignment budget.

On the authorized host, follow the [target setup](../../README.md#inference-setup--tasks-1-and-2-only)
or use the organizer's staged baseline launch command. Once it is running on the released
loopback URL, save the existing protocol smoke report:

```sh
uv run --frozen python -m benchmarks.smoke \
  --base-url http://127.0.0.1:8000 --out results/task2-baseline-smoke.json
```

This proves a stream completed. Check semantic correctness with the released probe before
using the baseline for measurements. Record launch, shutdown and lease cleanup separately.

For the registry check, set `IMAGE_REF` to the released immutable reference of the known
image. Use the same pull and inspection steps on the final candidate image during review:

```sh
docker pull --platform linux/amd64 "$IMAGE_REF"
docker image inspect --format '{{.Os}}/{{.Architecture}} {{json .RepoDigests}}' "$IMAGE_REF"
```

Check the output against the platform and manifest digest before starting the image. Use the
organizer's constrained launcher for the runtime check. A successful pull does not check
runtime behavior, and a successful smoke test does not grade performance.

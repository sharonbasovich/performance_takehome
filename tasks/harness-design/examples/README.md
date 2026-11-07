# CPU decision preview

Run from the repository root with Python 3.11 or later:

```sh
python -B tasks/harness-design/examples/decision_preview.py
```

The script uses synthetic measurements and no external dependencies, GPU, Docker, API,
or model. It illustrates a policy declared before any trial:

| Check | Illustrative criterion |
| --- | --- |
| Correctness | Every response must be complete and pass the output checks. |
| Startup | The slowest observed start to a valid completed answer may increase by at most 100 ms. |
| Burst latency | The slowest request in the six-request burst may wait at most 10 ms longer for its first token. |
| Serial latency | The median time to first token must improve by at least 2 ms. |

One fast candidate fails the burst check. Its median burst latency improves from 75.5 ms
to 71.5 ms, while its slowest request rises from 80 ms to 250 ms. The example also shows
a failed build, an invalid response and a keep. After the keep, the next attempts
test the startup limit and show why a gain over the original baseline may fail to
improve on the last accepted image. The script checks the expected
sequence and prints an attempt table like the one requested in [candidate notes](../NOTES.md).

The policy and small sample sizes are for illustration. Choose and justify your own
criteria, workloads, repetitions and uncertainty handling before measuring. This preview
does not run the stock Pi agent, build or serve an image, or reveal the official workload
or scoring thresholds. A live submission should show where an earlier decision affected
the agent's next proposal, including any bounded recovery from a failed attempt.

# Practice: quote timing and evidence sensitivity

These fictional inputs are separate from the supplied Compute Quant case. They
demonstrate a unit conversion and a buyer's present-value comparison for one month.

As of February 1, 2031 at 00:00 UTC, a buyer needs two identical accelerators in
region P1, dedicated and nonpreemptible with a 99.9% SLA, continuously until March 1
at 00:00 UTC. Both offers have the same service terms, no cancellation, and no
additional fees in this exercise. Use a supplied 1% effective buyer discount rate
over the delivery month.

| Offer | Price | Payment |
| --- | --- | --- |
| Firm matching ask Q1 | $5,376 per two-accelerator node for the month | March 1, in arrears |
| Proposed deal | $3.98 per accelerator-hour of reserved capacity | February 1, upfront |

Q1 was observed January 31 at 15:00 UTC and remains valid until February 1 at
01:00 UTC. All dates in the example are in 2031.

1. **Count reserved hours.** February has 28 days in 2031. Two accelerators for 28
   days give 1,344 accelerator-hours. An estimate of actual usage would leave the
   reserved bill unchanged.
2. **Normalize the quoted unit.** Q1 is $5,376 ÷ 1,344 = **$4.00 per accelerator-hour**
   in nominal terms. The proposed deal bills $3.98 × 1,344 = **$5,349.12**.
3. **Compare at the same date.** On February 1, Q1 costs $5,376 ÷ 1.01 =
   **$5,322.77** in present value. The proposed deal costs **$5,349.12** in present
   value because it is prepaid. The upfront proposal costs **$26.35 more** in
   present value than the matching ask despite its lower hourly price.

To reproduce the arithmetic from the repository root with Python 3.11+:

```bash
python -B tasks/compute-quant/examples/quote_timing.py
```

The comparison uses an available ask as a replacement-cost benchmark. One ask
does not establish a market midpoint or a forward curve.

## Try two changes

- **Move the proposed payment to March 1.** Hold the service and nominal price
  fixed. Recompute the saving at the same February 1 valuation date and explain
  whether the decision changes. The script prints the comparison for both payment
  dates.
- **Remove Q1.** The only other rows are a $4,368 preemptible offer in P1 observed
  January 31 and a $5,040 matching quote first observed February 2. Both prices
  are for a two-accelerator node and payable March 1. Decide which rows can
  inform a comparison at the cutoff. Explain how you would label the evidence
  gap and what information could restore confidence in a decision.

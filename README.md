# Handover coverage checks in ALNS

Reproducibility material for the planned conference paper **Handover Coverage Checks in Adaptive Large Neighborhood Search for Human–Robot Collaborative Order Picking** (Ahmet Bengöz; Industrial Engineering 2027, submission planned).

## Scope

An independent queue-level counterexample and deterministic enumeration verify a necessary structural condition: every required handover must be visited. This is not a full ALNS implementation, a warehouse simulation, an empirical failure-rate estimate, or a full schedule-feasibility certificate.

The motivating archived implementation is pinned to [commit 60ee2b4, 9 March 2026](https://github.com/ahmetbengoz/chr-op-alns/blob/60ee2b4e5248f77ebf13ecc490e61e8dae2f3942/code/main_pipeline.py). The present repository contains only the independent coverage experiments; the later model-fidelity study and its outputs are not included.

## Reproduce

Python 3 standard library only. From the repository root:

```sh
python -m unittest -v
python coverage_audit.py
```

The script generates both CSV files in the repository root and checks coverage, minimum added-visit count, and preservation of existing route prefixes.

| Output | Result |
|---|---|
| coverage_results.csv | 297,840 enumerated states; 262,236 incomplete before restoration; zero after |
| counterexample.csv | Complete: 21 time units; truncated: 11 (2/4 served); restored: 21 |

The enumeration covers six synthetic configurations, not samples from actual ALNS trajectories. Appending missing visits does not certify capacity, temporal feasibility, or completed transportation. Actual objective evaluation must also verify a completed-request ledger.

## Citation and license

See CITATION.cff. MIT license for the software. No conference acceptance or publication is claimed.

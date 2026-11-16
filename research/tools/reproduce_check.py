"""Re-simulate a few test seeds of a final run's default point and compare with its committed numbers.

From the repository root:
    python research/tools/reproduce_check.py                                   # current final run (configs/final.yaml)
    python research/tools/reproduce_check.py --config configs/archive/final_20261103.yaml   # the S7 final run
Prints, per seed and scheme, the re-simulated and committed utility; differences should be 0 (or a
few 1e-16 from floating-point summation order on another computer). Uses the frozen estimator of
that configuration (fitted, deterministically, on first use).
"""
from __future__ import annotations

import argparse

import pandas as pd

from tvcsi.config import load_config, resolve_path
from tvcsi.estimator import get_estimator
from tvcsi.sim import simulate
from tvcsi.sweep import get_table, needs_table

SCHEMES = ["Exact", "Proposed", "Proposed_risk", "Baseline", "fill_importance", "fill_age"]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default="configs/final.yaml")
    ap.add_argument("--seeds", type=int, nargs="+", default=None, help="default: first and last test seed")
    a = ap.parse_args()
    cfg = load_config(a.config)
    seeds = a.seeds or [cfg["seeds"]["test"][0], cfg["seeds"]["test"][-1]]
    ref = pd.read_csv(resolve_path(cfg, cfg["paths"]["results"]) / "default_runs.csv").set_index(["seed", "scheme"])
    est = get_estimator(cfg)
    worst = 0.0
    for seed in seeds:
        table = get_table(cfg) if needs_table(SCHEMES, cfg) else None
        m = simulate(cfg, seed, SCHEMES, table=table, estimator=est).metrics
        for s in SCHEMES:
            now, old = m[s]["utility"], ref.loc[(seed, s), "utility"]
            worst = max(worst, abs(now - old))
            print(f"seed {seed} {s:16s} re-simulated {now:.12f}  committed {old:.12f}  diff {now - old:+.1e}", flush=True)
    print(f"largest |difference| = {worst:.1e}  ->  {'REPRODUCED' if worst < 1e-9 else 'NOT REPRODUCED'}")


if __name__ == "__main__":
    main()

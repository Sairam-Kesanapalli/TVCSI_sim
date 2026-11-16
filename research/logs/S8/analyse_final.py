"""S8: tables for the paper from a final run (no simulation; reads the sweep CSVs only).

From the repository root:
    <venv>/Scripts/python research/logs/S8/analyse_final.py [--results results/final_20261116]
Writes <results>/analysis/:
  default_table.csv    every scheme at the default point: mean and 95 % CI half-width (Student t over seeds)
  default_paired.csv   Proposed - each simple baseline at the default point (seed-paired, Holm-corrected)
  best_baseline.csv    every sweep point: Proposed vs the BEST simple baseline at that point (paired, Holm
                       over all simple baselines present at that point)
  summary.md           the same in readable form
Simple baselines: periodic (Baseline), snr_threshold, prediction_only and the five faculty fill_* rules.
importance_only is left out because it is the same rule as fill_importance (identical decisions).
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from tvcsi.metrics import t_interval
from tvcsi.stats import paired_holm

SIMPLE = ["Baseline", "snr_threshold", "prediction_only", "fill_periodic", "fill_age", "fill_uncertainty",
          "fill_importance", "fill_channel"]
METRICS = ["utility", "bits", "regret", "cvar", "violation_rate_feasible", "crit_worst_violation_feasible",
           "reliability_met", "objective_p1"]
SWEEPS = ["budget", "users", "speed", "critical_share", "snr", "users_scaled"]


def default_table(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for name, g in df.groupby("scheme", sort=False):
        r = {"scheme": name, "n_seeds": g["seed"].nunique()}
        for m in METRICS:
            mean, half = t_interval(g[m])
            r[m], r[m + "_ci95"] = mean, half
        rows.append(r)
    return pd.DataFrame(rows).sort_values("utility", ascending=False).reset_index(drop=True)


def best_baseline(res: Path) -> pd.DataFrame:
    rows = []
    for sweep in SWEEPS:
        f = res / f"sweep_{sweep}.csv"
        if not f.exists():
            continue
        df = pd.read_csv(f)
        for x, g in df.groupby("x"):
            present = [s for s in SIMPLE if s in set(g["scheme"])]
            means = g[g["scheme"].isin(present)].groupby("scheme")["utility"].mean()
            best = means.idxmax()
            h = paired_holm(g, "Proposed", "utility", present)
            hb = h[h["other"] == best].iloc[0]
            beaten = bool(((h["mean_diff"] > 0) & (h["p_holm"] < 0.05)).all())
            prop = g[g["scheme"] == "Proposed"]["utility"].mean()
            rows.append(dict(sweep=sweep, x=x, best_baseline=best, proposed=prop, best=means[best],
                             diff=hb["mean_diff"], ci95=hb["ci95"], wins=int(hb["wins"]), n=int(hb["n"]),
                             p_holm=hb["p_holm"], rel_pct=100 * hb["mean_diff"] / means[best],
                             significant=bool(hb["mean_diff"] > 0 and hb["p_holm"] < 0.05),
                             all_simple_beaten=beaten))
    return pd.DataFrame(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--results", default="results/final_20261116")
    res = Path(ap.parse_args().results)
    out = res / "analysis"
    out.mkdir(exist_ok=True)

    d = pd.read_csv(res / "default_runs.csv")
    tab = default_table(d)
    tab.to_csv(out / "default_table.csv", index=False)
    paired = paired_holm(d, "Proposed", "utility", [s for s in SIMPLE if s in set(d["scheme"])])
    paired.to_csv(out / "default_paired.csv", index=False)
    bb = best_baseline(res)
    bb.to_csv(out / "best_baseline.csv", index=False)

    pd.set_option("display.width", 220)
    lines = [f"# S8 analysis of `{res}`", "",
             f"Test seeds: {d['seed'].nunique()}. 95 % CI = Student t over seeds; paired tests over seeds, Holm-corrected.", "",
             "## Default point", "", "```", tab.round(4).to_string(index=False), "```", "",
             "## Proposed - each simple baseline (default point)", "", "```", paired.round(6).to_string(index=False),
             "```", "",
             "## Proposed vs the best simple baseline at every sweep point", "", "```", bb.round(4).to_string(index=False),
             "```", ""]
    for sweep, g in bb.groupby("sweep", sort=False):
        lines.append(f"* {sweep}: significant win at {int(g['significant'].sum())}/{len(g)} points; "
                     f"gain {g['rel_pct'].min():+.2f} % .. {g['rel_pct'].max():+.2f} %")
    lines.append(f"* ALL sweeps: significant win at {int(bb['significant'].sum())}/{len(bb)} points")
    (out / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[-(bb['sweep'].nunique() + 1):]))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()

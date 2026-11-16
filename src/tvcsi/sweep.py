"""Parameter sweeps, the default-configuration run and the solver runtime benchmark (spec 8).

python -m tvcsi.sweep [--quick] writes results/sweep_<name>.csv, results/default_runs.csv,
results/default_loss_traces.npz, results/runtime.csv and the per-point TVCSI tables.
"""
from __future__ import annotations

import os

# One BLAS thread per worker: parallelism comes from running seeds in separate processes.
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import argparse  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import time  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from .config import apply_overrides, feedback_budget, feedback_costs, load_config, resolve_path  # noqa: E402
from .schemes import periodic_modes  # noqa: E402
from .sim import ORACLE, fit_tvcsi_table, metrics_rows, simulate  # noqa: E402
from .solvers import brute_force, dp_mckp, greedy_tvcsi  # noqa: E402
from .estimator import estimator_path, get_estimator, load_estimator  # noqa: E402
from .tvcsi import TVCSITable  # noqa: E402

ONE_D_SWEEPS = ("budget", "users", "speed", "critical_share", "snr")
SCALED_SWEEPS = ("users_scaled",)       # S8: large systems, run in their own (low-memory) worker pool
PLUGIN_ESTIMATORS = ("full", "no_confidence", "no_importance")   # schemes that need the plug-in table


def sweep_points(cfg: dict) -> list[dict]:
    """Every simulated configuration: the five 1-D sweeps, the default point, the speed x budget grid
    needed for fig 10, and (S8) the scaled user sweep. Each point varies only the listed parameters.

    A scaled sweep sets `param` to the value x and every `per_user` parameter to (its value) x x, e.g.
    radio.carrier_prbs = 33 x K, so that every user keeps the same resources at every K."""
    all_schemes = cfg["schemes"]["main"] + cfg["schemes"]["supplementary"]
    sw = cfg["sweeps"]
    points = [dict(sweep="default", param="", x=np.nan, x2=np.nan, overrides={}, schemes=all_schemes, pool="main")]
    for name in ONE_D_SWEEPS:
        for x in sw[name]["values"]:
            points.append(dict(sweep=name, param=sw[name]["param"], x=x, x2=np.nan,
                               overrides={sw[name]["param"]: x}, schemes=all_schemes, pool="main"))
    for s in sw["speed"]["values"]:
        for b in sw["budget"]["values"]:
            points.append(dict(sweep="speed_budget", param=f"{sw['speed']['param']}|{sw['budget']['param']}",
                               x=s, x2=b, overrides={sw["speed"]["param"]: s, sw["budget"]["param"]: b},
                               schemes=cfg["schemes"]["main"] + ["full_feedback"], pool="main"))
    for name in SCALED_SWEEPS:
        sc = sw.get(name)
        if not sc:
            continue
        for x in sc["values"]:
            ov = {sc["param"]: x} | {k: int(v * x) for k, v in (sc.get("per_user") or {}).items()}
            points.append(dict(sweep=name, param=sc["param"], x=x, x2=np.nan, overrides=ov,
                               schemes=list(sc["schemes"]), pool=name))
    return points


def needs_table(schemes: list[str], cfg: dict) -> bool:
    """True if any scheme uses the mean-regret plug-in table (the *_plugin ablations). Points without
    such a scheme skip the table fit, which costs as much as several simulations."""
    from .schemes import build_scheme
    return any(build_scheme(n, cfg).estimator in PLUGIN_ESTIMATORS for n in schemes)


def config_key(cfg: dict) -> str:
    """Stable hash of everything that affects a simulation (identical configs share runs)."""
    return hashlib.sha1(json.dumps(cfg, sort_keys=True, default=str).encode()).hexdigest()[:12]


def _table_cfg(cfg: dict) -> dict:
    """The parts of a config that a table fit depends on.

    Excluded: schemes/sweeps/paths/plots/runtime (bookkeeping); the evaluation-only constraints (no
    decision reads them); and quality/radio/link_level, because the table holds beam REGRET only and
    the fitting policies (prediction_only, random modes) never look at Q, so no fitted number depends
    on the quality model (tests/test_phase2_quality.py checks this). The S4 `estimator`
    and S5 `risk` sections are excluded too: the plug-in table does not use them.
    """
    return {k: v for k, v in cfg.items()
            if k not in ("sweeps", "schemes", "paths", "plots", "runtime", "constraints",
                         "quality", "radio", "link_level", "estimator", "risk")}


def get_table(cfg: dict) -> TVCSITable:
    """Fit (or load from cache) the table for this configuration on the validation seeds."""
    tables_dir = resolve_path(cfg, cfg["paths"]["results"]) / "tables"
    path = tables_dir / f"{config_key(_table_cfg(cfg))}.json"
    if path.exists():
        return TVCSITable.from_json(path)
    table = fit_tvcsi_table(cfg)
    table.to_json(path, meta={"val_seeds": cfg["seeds"]["val"]})
    return table


def _fit_job(cfg: dict) -> None:
    get_table(cfg)


def _sim_job(args) -> tuple[str, int, list[dict], dict | None]:
    cfg, key, seed, schemes, keep, table, est_path, use_table = args
    if use_table and table is None:
        table = get_table(cfg)
    res = simulate(cfg, seed, schemes, table=table if use_table else None, keep_traces=keep,
                   estimator=load_estimator(est_path))
    traces = {n: tr["loss"] for n, tr in res.traces.items()} if keep else None
    return key, seed, metrics_rows(res), traces


def _run_jobs(jobs: list, n_jobs: int, label: str, t0: float) -> list:
    """Run simulations in a process pool; results come back in job order (deterministic CSVs).
    Prints progress every ~5 % so long runs can be followed in the log."""
    from concurrent.futures import as_completed
    results: list = [None] * len(jobs)
    step = max(1, len(jobs) // 20)
    with ProcessPoolExecutor(n_jobs) as pool:
        futs = {pool.submit(_sim_job, j): i for i, j in enumerate(jobs)}
        for done, f in enumerate(as_completed(futs), start=1):
            results[futs[f]] = f.result()
            if done % step == 0 or done == len(jobs):
                print(f"  [{label}] {done}/{len(jobs)} simulations ({time.time() - t0:.0f}s)", flush=True)
    return results


def run_sweeps(cfg: dict, n_jobs: int) -> None:
    out = resolve_path(cfg, cfg["paths"]["results"])
    out.mkdir(parents=True, exist_ok=True)
    points = sweep_points(cfg)

    # Identical configurations (e.g. K=8 in the user sweep and 30 km/h in the speed sweep are
    # both the default point) are simulated once and reported in every sweep they belong to.
    unique: dict[str, tuple[dict, list[str]]] = {}
    pool_of: dict[str, str] = {}
    for p in points:
        pcfg = apply_overrides(cfg, p["overrides"])
        p["key"] = config_key(pcfg)
        prev = unique.get(p["key"], (pcfg, []))[1]
        unique[p["key"]] = (pcfg, sorted(set(prev) | set(p["schemes"]), key=_scheme_order(cfg)))
        pool_of[p["key"]] = "main" if pool_of.get(p["key"]) == "main" else p["pool"]
    use_table = {k: needs_table(s, c) for k, (c, s) in unique.items()}

    t0 = time.time()
    get_estimator(cfg)                     # S4: ONE frozen estimator (base config) for every point
    est_path = str(estimator_path(cfg))
    if cfg["tvcsi"]["refit_per_point"]:
        fixed_table = None   # each worker loads its point's table from the cache
        # S8: only configurations with a plug-in scheme need a table
        fit_cfgs = {config_key(_table_cfg(c)): c for k, (c, _) in unique.items() if use_table[k]}
        with ProcessPoolExecutor(n_jobs) as pool:
            list(pool.map(_fit_job, fit_cfgs.values()))
    else:
        fixed_table = get_table(cfg)   # one table, fitted at the default configuration
    print(f"tables ready: {sum(use_table.values())} of {len(unique)} configurations need one "
          f"({time.time() - t0:.0f}s)", flush=True)

    default_key = next(p["key"] for p in points if p["sweep"] == "default")
    results = []
    for pool_name in ["main", *SCALED_SWEEPS]:
        keys = [k for k in unique if pool_of[k] == pool_name]
        if not keys:
            continue
        # heaviest first (K x number of schemes) for load balance
        keys.sort(key=lambda k: -unique[k][0]["system"]["K"] * len(unique[k][1]))
        jobs = [(unique[k][0], k, seed, unique[k][1], k == default_key, fixed_table, est_path, use_table[k])
                for k in keys for seed in cfg["seeds"]["test"]]
        workers = n_jobs if pool_name == "main" else min(n_jobs, int(cfg["sweeps"][pool_name].get("n_jobs") or n_jobs))
        print(f"{pool_name}: {len(keys)} configurations x {len(cfg['seeds']['test'])} seeds = {len(jobs)} "
              f"simulations on {workers} workers", flush=True)
        results += _run_jobs(jobs, workers, pool_name, t0)
    print(f"{len(results)} simulations done ({time.time() - t0:.0f}s)", flush=True)

    by_key: dict[str, list[dict]] = {}
    traces: dict[str, list] = {}
    for key, seed, rows, tr in results:
        by_key.setdefault(key, []).extend({**r, "seed": seed} for r in rows)
        if tr is not None:
            for name, loss in tr.items():
                traces.setdefault(name, []).append(loss)

    frames: dict[str, list[pd.DataFrame]] = {}
    for p in points:
        df = pd.DataFrame(by_key[p["key"]])
        df = df[df["scheme"].isin(p["schemes"] + [ORACLE])]   # the oracle row is always kept
        frames.setdefault(p["sweep"], []).append(df.assign(sweep=p["sweep"], param=p["param"], x=p["x"], x2=p["x2"]))
    for name, fs in frames.items():
        df = pd.concat(fs, ignore_index=True)
        lead = ["sweep", "param", "x", "x2", "seed", "scheme"]
        df = df[lead + [c for c in df.columns if c not in lead]]
        fname = "default_runs.csv" if name == "default" else f"sweep_{name}.csv"
        df.to_csv(out / fname, index=False)
    np.savez_compressed(out / "default_loss_traces.npz", **{n: np.array(v) for n, v in traces.items()})


def _scheme_order(cfg: dict):
    order = cfg["schemes"]["main"] + cfg["schemes"]["supplementary"]
    return lambda n: order.index(n) if n in order else len(order)


def run_runtime(cfg: dict) -> None:
    """Wall time per slot decision of each solver on random instances (fig 14).

    Instances use uniform random utilities and the default budget fraction. The brute-force
    enumeration of mode vectors is cached (it is fixed per K) and excluded from the timing.
    """
    rt = cfg["runtime"]
    rows = []
    for seed in range(rt["n_seeds"]):
        rng = np.random.default_rng(10_000 + seed)
        for K in rt["K_values"]:
            kcfg = apply_overrides(cfg, {"system.K": K})
            costs, budget = feedback_costs(kcfg), feedback_budget(kcfg)
            V = rng.random((rt["n_instances"], K, len(costs)))
            solvers = {"DP": lambda v: dp_mckp(v, costs, budget),
                       "Greedy": lambda v: greedy_tvcsi(v, costs, budget),
                       "Baseline": lambda v: periodic_modes(seed, K, cfg["baseline"]["m_fixed"], costs, budget)}
            if K <= rt["brute_force_max_K"]:
                brute_force(V[0], costs, budget)   # warm the enumeration cache
                solvers["Brute force"] = lambda v: brute_force(v, costs, budget)
            for name, solve in solvers.items():
                t0 = time.perf_counter()
                for v in V:
                    solve(v)
                rows.append(dict(K=K, seed=seed, solver=name,
                                 seconds_per_decision=(time.perf_counter() - t0) / len(V)))
    out = resolve_path(cfg, cfg["paths"]["results"])
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out / "runtime.csv", index=False)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--config", default=None)
    ap.add_argument("--quick", action="store_true", help="T=300, 2 test/val seeds (pipeline check only)")
    ap.add_argument("--skip-runtime", action="store_true")
    args = ap.parse_args()
    cfg = load_config(args.config)
    if args.quick:
        cfg = apply_overrides(cfg, {"sim.T": 300, "sim.warmup": 50, "seeds.test": cfg["seeds"]["test"][:2],
                                    "seeds.val": cfg["seeds"]["val"][:2], "runtime.n_seeds": 2,
                                    "runtime.n_instances": 5, "paths.results": "results/quick"})
        if cfg["sweeps"].get("users_scaled"):
            cfg = apply_overrides(cfg, {"sweeps.users_scaled.values": [8, 32]})   # S8: no K = 500 in a quick check
            cfg = apply_overrides(cfg, {"runtime.K_values": [k for k in cfg["runtime"]["K_values"] if k <= 64]})
    n_jobs = cfg["sim"]["n_jobs"] or os.cpu_count()
    run_sweeps(cfg, n_jobs)
    if not args.skip_runtime:
        t0 = time.time()
        run_runtime(cfg)
        print(f"runtime benchmark done ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    main()

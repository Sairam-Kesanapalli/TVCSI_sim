# Reproducing the results of the paper

Everything in the paper comes from this repository: code (`src/tvcsi/`, `scripts/`), configuration
(`configs/final.yaml`), measured input data (`data/`) and fixed random seeds. This file lists the exact
steps and commands.

## 1. Environment

* Python **3.11 or newer** (results produced with 3.13.2 on Windows 11, 16-thread CPU, 16 GB RAM).
* Create a virtual environment **outside** the repository and install the exact versions:

```bash
python -m venv ../venv-tvcsi
# Windows: ..\venv-tvcsi\Scripts\activate     Linux/macOS: source ../venv-tvcsi/bin/activate
python -m pip install -r requirements.txt
python -m pip install -e .
python -m pytest -q          # expected: 73 passed, 1 skipped (the skip needs Sionna; 74 passed with it)
```

The first test run fits the learned estimator once (2-5 minutes, deterministic, cached in
`results/estimators/`).

Optional (not needed to reproduce the paper): `requirements-linklevel.txt` (PyTorch + Sionna) to
re-measure the 5G NR quality curves (`scripts/measure_q.py`, about 1 h on a laptop GPU for all 30 curves)
or re-train the codec / GRU (`scripts/train_models.py`, CPU).

## 2. Data

| File | What | How it was made |
|---|---|---|
| `data/q_curves.csv` (+ `_meta.json`) | measured task quality Q = 1 - BLER of each message type vs SNR, for every PRB allocation used (30 curves) | `python scripts/measure_q.py curves` (Sionna 5G NR PDSCH link-level simulation, fixed seeds) |
| `data/q_validation.csv`, `data/carrier_selection.csv` | validation against NVIDIA's pre-computed tables and the finite-blocklength bound; carrier choice | `scripts/measure_q.py validate`, `select` |
| `data/models/s6_models.npz` (+ `.json`) | trained progressive CSI codec and GRU predictor weights | `python scripts/train_models.py` (train seeds 3000-3019, validation 2000-2004) |

**Synthetic data.** All channels are **synthetic**: a time-correlated multipath ULA channel (Jakes AR(1)
path gains, Gaussian random-walk angles), generated on the fly from the seeds below. Message importance
is a synthetic two-state Markov process. No external dataset is used. To export the exact channels and
pilot estimates the simulator uses: `python scripts/export_dataset.py` (writes `results/dataset/`, not in
git).

## 3. Parameters, seeds and baselines

* **All parameters** are in `configs/final.yaml` (generated from `configs/default.yaml` by
  `research/logs/S8/make_final_config.py`; nothing numeric is hard-coded in `src/`). Every value is
  justified in `ASSUMPTIONS.md` (what / why / how / where).
* **Seeds** (disjoint): test 1000-1019 (all reported numbers), validation 2000-2004 (model selection,
  plug-in tables), train 3000-3019 (estimator, codec, GRU). Each seed spawns independent random
  streams for channel, importance, pilot noise, encoder and policy (`sim.rng_streams`).
* **Default point:** K = 8 users, M = B = 32, 30 km/h, SNR 15 dB, budget 0.25 x K x 128 bits = 256
  bits/slot, critical share 0.25, T = 2000 slots (first 100 discarded).
* **Schemes and baselines:** `src/tvcsi/schemes.py`; the list and definitions are in `README.md`
  ("Schemes"). Baseline configuration: periodic round robin with the 64-bit mode
  (`baseline.m_fixed: 2`); the five `fill_*` baselines give each user, in their order, the largest
  report that fits.
* **Sweeps:** `configs/final.yaml -> sweeps` (budget, users, speed, critical share, SNR, scaled users up
  to 500, and the speed x budget grid for fig10).

## 4. Regenerate every result and figure

From the repository root, in this order (times on a 16-thread CPU):

```bash
python research/logs/S8/make_final_config.py                 # writes configs/final.yaml (already committed)
python -m tvcsi.sweep --config configs/final.yaml             # all simulations + runtime benchmark (~4-5 h)
python -m tvcsi.plots --config configs/final.yaml             # all figures -> figures/final_20261116/ (PNG)
python scripts/make_summary.py --config configs/final.yaml    # results/final_20261116/summary.md
python scripts/sensitivity.py --config configs/final.yaml     # results/final_20261116/sensitivity.md
python scripts/calibrate_q.py --config configs/final.yaml     # figures/final_20261116/calib_q.png (quality curves)
python research/logs/S8/analyse_final.py                      # paper tables -> results/final_20261116/analysis/
```

Quick pipeline check (a few minutes, not the paper's numbers): `python -m tvcsi.sweep --config configs/final.yaml --quick`.

Quick reproduction check (about 5 minutes): `python research/tools/reproduce_check.py` re-simulates the
first and last test seed of the default point and compares with the committed numbers (differences
0 or ~1e-16 across computers).

## 5. Where each paper item comes from

| Paper item | File |
|---|---|
| Table: default point | `results/final_20261116/analysis/default_table.csv` |
| Paired comparisons (Holm) | `results/final_20261116/analysis/default_paired.csv`, `best_baseline.csv` |
| Utility vs budget / users / speed / critical share / SNR | `figures/final_20261116/fig01`-`fig05`, `base01`-`base05` |
| Scaled system up to 500 users | `figures/final_20261116/fig17`, `fig18`, `base06` |
| Feedback needed for 90 % of full-feedback utility | `figures/final_20261116/fig10` (`results/final_20261116/fig10_bits_to_target.csv`) |
| Critical-user violations | `figures/final_20261116/fig12`, `fig16` |
| Loss distribution, runtime | `figures/final_20261116/fig13`, `fig14` |
| Measured quality curves | `figures/final_20261116/calib_q.png`, `data/q_curves.csv` |

The previous final run (before the faculty revision, 10 seeds, sparser grids) is kept as
`results/final_20261103/` with its configuration `configs/archive/final_20261103.yaml`.

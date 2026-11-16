# Checkpoint S8: faculty revision (denser sweeps, 95 % CI everywhere, up to 500 users) and paper draft

**Status: COMPLETE (2026-11-16).** Branch `research/s8-faculty-revision`. Next: Google Deep Review
rounds on the paper draft (`paper/`), recorded in `paper/revisions/revision_report.md`.

## 1. In one paragraph (beginner version)
The faculty asked for smoother graphs (more x-axis points, more samples), a 95 % confidence interval
on every plot, and larger x-values (e.g. 500 users). We doubled the test seeds (10 → 20), made every
sweep denser (29 → 74 points), added a "scaled" system where each user keeps the same bandwidth and
the number of users goes from 8 to 500, and drew a confidence band plus error bars on every curve.
That is 5080 simulations (about 3 h on 16 cores). **The Proposed scheme beats the best of eight simple
baselines at 71 of 74 points**, reaches 98 % of the genie, needs 1.8–3.0× fewer feedback bits than
periodic reporting, and its gain stays the same from 8 to 500 users. A complete IEEE conference draft
was written from these numbers.

## 2. What was done
1. Sweep grids (`configs/default.yaml`, ASSUMPTIONS items 75–77): budget 15 values 0.04–1, users
   K = 2–16 (10), speed 3–100 km/h (13; above ≈110 km/h the AR(1) coefficient J0(2π f_D T_s) turns
   negative at 3.5 GHz / 1 ms), SNR −5…35 dB (17), critical share 0–1 (12); test seeds 1000–1019.
   Budget 0.025 was dropped (25.6 bits is below the smallest 32-bit report).
2. 12 new measured quality curves for the new PRB allocations (K = 3, 5, 10, 14 → 90/54/27/19 PRBs;
   `scripts/measure_q.py`, GPU, 297 s); the 18 existing curves are unchanged. Validation re-run:
   mean |ΔSNR| 0.29 dB, max 0.98 dB vs link tables (`data/q_validation.csv`).
3. Scaled system `users_scaled` (item 77): K = 8, 16, 32, 64, 128, 256, 500 with 33 PRBs per user
   (carrier = 33 K PRBs) and budget β K C_3, in its own 2-worker pool (≈1.6 GB per K = 500 run).
4. 95 % CI on every figure (item 78): Student-t band and error bars (`plots.draw_ci`), per-seed CDF
   intervals (fig13), Clopper-Pearson intervals for measured BLER points (`metrics.binomial_ci`).
5. Estimator refit on the extended training grid (item 79; train / validation seeds only; frozen):
   `results/estimators/estimator_b20ac43933c7.json`, validation MAE 0.120.
6. Validation before the full run: pytest 74 passed (`logs/S8/02_pytest_before_sweep.log`), quick run
   498 simulations (`logs/S8/03_quick_check.log`).
7. Full run `python -m tvcsi.sweep --config configs/final.yaml` (`logs/S8/04_sweep_final.log`):
   254 configurations × 20 seeds = 5080 simulations, 10829 s, plus the runtime benchmark (82 s).
   Windows power throttling of the hidden workers was switched off with `research/tools/no_throttle.py`
   (scheduling speed only; results unaffected).
8. Post-processing (`logs/S8/07_postprocess.log`): plots, `make_summary.py`, `sensitivity.py`,
   `research/logs/S8/analyse_final.py` → `results/final_20261116/analysis/`.
9. Paper draft `paper/main.tex` + `references.bib` (IEEEtran conference); `paper/make_overleaf_zip.py`
   copies the 8 figures used, runs static LaTeX checks (OK) and writes `paper/Overleaf_Source.zip`.
   `REPRODUCE.md`, `requirements.txt`, `requirements-linklevel.txt` for the submission package.

## 3. Key numbers (test seeds 1000–1019, mean ± 95 % CI)
* Default point: Proposed **2.780 ± 0.019**, Optimised 2.779, Proposed_risk 2.778, periodic 2.732,
  best faculty baseline (fill_importance) 2.689, Exact 2.839, full feedback 2.804, plug-in 1.232.
  Proposed − each of 8 simple baselines: 20/20 seeds, Holm p < 1e-14.
* Best baseline per point: significant win at **71/74** (budget 14/15, users 10/10, speed 13/13,
  critical share 12/12, SNR 15/17, scaled 7/7). Not significant: budget 1.0 (tie), SNR −5 / −2.5 dB.
  Largest gains: +0.164 (+14.5 %) at 5 dB, +0.180 (+7.1 %) at 100 km/h, +0.11 (+4.6 %) at budget 0.04.
* Bits to 90 % of full feedback: 1.8–3.0× fewer than periodic at every speed.
* Scaled: per-user utility Proposed 0.3477 vs periodic 0.3414 at K = 500 (+1.84 %), 98.1 % of genie,
  flat from 8 to 500. Decision time at K = 500: greedy 4.0 ms, DP 13.2 ms.
* Critical violations over feasible slots: Proposed 5.6 %, periodic 10.7 %; ε = 0.1 met in 20/20 seeds
  (periodic 2/20). Target met from budget 0.125 (Proposed), 0.1 (Proposed_risk), 0.5 (periodic).
* Greedy vs DP on the same estimates: 99.998 % of the DP value; DP never significantly better.

## 4. Things to know
* Budgets that admit the same number of 32-bit units give identical results (0.04 / 0.05,
  0.125 / 0.15). Periodic reporting starves users whose index always loses the collision rule when
  its period does not divide K (dips at budget 0.04–0.1 and K = 3, 5); this is the baseline as
  specified, not a bug.
* `importance_only` ≡ `fill_importance`, and `Proposed_plugin` / `Optimised_plugin` ≡ `prediction_only`
  at every point (zero feedback): expected.
* The S7 results (`results/final_20261103/`, 10 seeds) are kept unchanged; their config is
  `configs/archive/final_20261103.yaml`.

## 5. Open items
* Fill in the affiliation in `paper/main.tex` (placeholder).
* Deep Review rounds (≥ 2) and the revision report; then the final submission zip.

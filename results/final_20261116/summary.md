# TVCSI simulator — results summary

Models: **trained** (`tvcsi.models.trained:TrainedEncoder`, `tvcsi.models.trained:TrainedDecoder`, `tvcsi.models.trained:Persistence`; weights `data/models/s6_models.npz`, trained by scripts/train_models.py, research/checkpoints/S6_checkpoint.md).

Default configuration: K=8, M=B=32, speed=30 km/h, SNR=15 dB, crit_share=0.25, budget_frac=0.25 (C_FB_max=256 bits/slot), T=2000 slots (first 100 excluded), 20 test seeds. Values are mean ± 95% t-interval half-width over seeds.

Task quality: **measured**, Q = 1 - BLER of each message type's payload over 33 PRBs per user of a 270-PRB carrier (5G NR PDSCH link-level simulation, data/q_curves.csv; ASSUMPTIONS.md Phase 2).

## Default configuration, all schemes

| scheme | utility | regret | CVaR0.95 | crit. violation | bits/slot | switch rate |
|---|---|---|---|---|---|---|
| Exact | 2.839 ± 0.018 | 0.258 ± 0.005 | 1.048 ± 0.020 | 0.170 ± 0.008 | 20.5 ± 0.8 | 0.065 ± 0.002 |
| Optimised | 2.779 ± 0.019 | 0.162 ± 0.005 | 1.193 ± 0.035 | 0.208 ± 0.011 | 256.0 ± 0.0 | 0.201 ± 0.004 |
| Proposed | 2.780 ± 0.019 | 0.161 ± 0.005 | 1.192 ± 0.035 | 0.208 ± 0.011 | 256.0 ± 0.0 | 0.201 ± 0.004 |
| Baseline | 2.732 ± 0.020 | 0.125 ± 0.004 | 1.289 ± 0.040 | 0.250 ± 0.013 | 256.0 ± 0.0 | 0.224 ± 0.004 |
| prediction_only | 1.232 ± 0.125 | 0.736 ± 0.036 | 3.478 ± 0.159 | 0.787 ± 0.086 | 0.0 ± 0.0 | 0.000 ± 0.000 |
| importance_only | 2.689 ± 0.019 | 0.257 ± 0.007 | 1.353 ± 0.036 | 0.325 ± 0.014 | 256.0 ± 0.0 | 0.114 ± 0.002 |
| snr_threshold | 2.104 ± 0.069 | 0.393 ± 0.016 | 2.351 ± 0.092 | 0.500 ± 0.058 | 256.0 ± 0.0 | 0.187 ± 0.005 |
| full_feedback | 2.804 ± 0.018 | 0.058 ± 0.002 | 1.125 ± 0.029 | 0.195 ± 0.009 | 1024.0 ± 0.0 | 0.359 ± 0.006 |
| Proposed_no_importance | 2.773 ± 0.020 | 0.151 ± 0.005 | 1.216 ± 0.037 | 0.207 ± 0.011 | 256.0 ± 0.0 | 0.214 ± 0.005 |
| Proposed_plugin | 1.232 ± 0.125 | 0.736 ± 0.036 | 3.478 ± 0.159 | 0.787 ± 0.086 | 0.0 ± 0.0 | 0.000 ± 0.000 |
| Optimised_plugin | 1.232 ± 0.125 | 0.736 ± 0.036 | 3.478 ± 0.159 | 0.787 ± 0.086 | 0.0 ± 0.0 | 0.000 ± 0.000 |
| Proposed_risk | 2.778 ± 0.019 | 0.166 ± 0.006 | 1.199 ± 0.039 | 0.206 ± 0.011 | 256.0 ± 0.0 | 0.198 ± 0.004 |
| fill_periodic | 2.625 ± 0.018 | 0.218 ± 0.005 | 1.572 ± 0.052 | 0.337 ± 0.014 | 256.0 ± 0.0 | 0.120 ± 0.002 |
| fill_age | 2.681 ± 0.018 | 0.174 ± 0.004 | 1.430 ± 0.038 | 0.294 ± 0.011 | 256.0 ± 0.0 | 0.132 ± 0.002 |
| fill_uncertainty | 1.977 ± 0.084 | 0.488 ± 0.025 | 2.589 ± 0.136 | 0.550 ± 0.063 | 256.0 ± 0.0 | 0.094 ± 0.002 |
| fill_importance | 2.689 ± 0.019 | 0.257 ± 0.007 | 1.353 ± 0.036 | 0.325 ± 0.014 | 256.0 ± 0.0 | 0.114 ± 0.002 |
| fill_channel | 1.804 ± 0.090 | 0.537 ± 0.021 | 2.855 ± 0.122 | 0.661 ± 0.066 | 256.0 ± 0.0 | 0.091 ± 0.003 |

`full_feedback` ignores the budget (reference only). Utility = mean over slots of sum_k U_k. Violation = fraction of (critical user, slot) pairs with Q < Q_min.

## Feasibility oracle and the constraints of P1 (default point)

`BestBeam_oracle` gives every user the beam with the largest **true** gain in every slot, for free: perfect CSI everywhere, no budget. No scheme can beat it in any slot. A critical slot is **feasible** if this oracle reaches Q >= Q_min there; otherwise every scheme violates. Violations among feasible slots are the part a scheduler can fix. All of this is computed after the decisions, from the true channel, and no scheme sees it.

* Critical slots that are infeasible even with the true best beam: **16.1%**. Payload (39i) infeasible slots, all users: 0.4%.
* Constraint parameters (3GPP-cited where a standard exists; ASSUMPTIONS.md items 39-41): eps = 0.1 (TS 38.214); payload {'critical': 1200, 'normal': 300, 'background': 50} bytes (TS 22.185) over 5.94 MHz per user (270 PRBs / K, TS 38.101-1); lambda_F = 0.001, lambda_B = 0.05, lambda_R = 0.1 (no standard value). Sensitivity to all of them: results/sensitivity.md.

| scheme | crit. violation (all) | crit. violation (feasible) | worst crit. user (feasible) | 39j met (share of seeds) | payload miss 39i (all) | payload miss (feasible) | P1 objective 39a |
|---|---|---|---|---|---|---|---|
| Exact | 0.170 ± 0.008 | 0.011 ± 0.001 | 0.014 ± 0.002 | 1.00 ± 0.00 | 0.012 ± 0.001 | 0.009 ± 0.001 | 2.687 ± 0.018 |
| Optimised | 0.208 ± 0.011 | 0.057 ± 0.007 | 0.069 ± 0.008 | 1.00 ± 0.00 | 0.016 ± 0.001 | 0.013 ± 0.001 | 2.324 ± 0.022 |
| Proposed | 0.208 ± 0.011 | 0.056 ± 0.007 | 0.068 ± 0.007 | 1.00 ± 0.00 | 0.016 ± 0.001 | 0.013 ± 0.001 | 2.324 ± 0.021 |
| Baseline | 0.250 ± 0.013 | 0.107 ± 0.009 | 0.125 ± 0.011 | 0.10 ± 0.14 | 0.024 ± 0.002 | 0.020 ± 0.002 | 2.258 ± 0.023 |
| prediction_only | 0.787 ± 0.086 | 0.748 ± 0.101 | 0.893 ± 0.098 | 0.00 ± 0.00 | 0.439 ± 0.049 | 0.437 ± 0.050 | 0.884 ± 0.141 |
| importance_only | 0.325 ± 0.014 | 0.196 ± 0.013 | 0.216 ± 0.012 | 0.00 ± 0.00 | 0.047 ± 0.003 | 0.044 ± 0.003 | 2.252 ± 0.021 |
| snr_threshold | 0.500 ± 0.058 | 0.405 ± 0.068 | 0.588 ± 0.105 | 0.05 ± 0.10 | 0.188 ± 0.020 | 0.185 ± 0.020 | 1.538 ± 0.078 |
| full_feedback | 0.195 ± 0.009 | 0.041 ± 0.004 | 0.049 ± 0.004 | 1.00 ± 0.00 | 0.012 ± 0.001 | 0.008 ± 0.001 | 1.524 ± 0.019 |
| Proposed_no_importance | 0.207 ± 0.011 | 0.056 ± 0.006 | 0.069 ± 0.008 | 1.00 ± 0.00 | 0.016 ± 0.001 | 0.012 ± 0.001 | 2.310 ± 0.024 |
| Proposed_plugin | 0.787 ± 0.086 | 0.748 ± 0.101 | 0.893 ± 0.098 | 0.00 ± 0.00 | 0.439 ± 0.049 | 0.437 ± 0.050 | 0.884 ± 0.141 |
| Optimised_plugin | 0.787 ± 0.086 | 0.748 ± 0.101 | 0.893 ± 0.098 | 0.00 ± 0.00 | 0.439 ± 0.049 | 0.437 ± 0.050 | 0.884 ± 0.141 |
| Proposed_risk | 0.206 ± 0.011 | 0.054 ± 0.006 | 0.066 ± 0.007 | 1.00 ± 0.00 | 0.017 ± 0.001 | 0.013 ± 0.001 | 2.323 ± 0.021 |
| fill_periodic | 0.337 ± 0.014 | 0.210 ± 0.012 | 0.225 ± 0.011 | 0.00 ± 0.00 | 0.041 ± 0.002 | 0.038 ± 0.002 | 2.164 ± 0.021 |
| fill_age | 0.294 ± 0.011 | 0.158 ± 0.008 | 0.172 ± 0.008 | 0.00 ± 0.00 | 0.031 ± 0.001 | 0.027 ± 0.001 | 2.229 ± 0.020 |
| fill_uncertainty | 0.550 ± 0.063 | 0.464 ± 0.075 | 0.583 ± 0.090 | 0.00 ± 0.00 | 0.211 ± 0.028 | 0.208 ± 0.028 | 1.425 ± 0.097 |
| fill_importance | 0.325 ± 0.014 | 0.196 ± 0.013 | 0.216 ± 0.012 | 0.00 ± 0.00 | 0.047 ± 0.003 | 0.044 ± 0.003 | 2.252 ± 0.021 |
| fill_channel | 0.661 ± 0.066 | 0.597 ± 0.077 | 0.703 ± 0.069 | 0.00 ± 0.00 | 0.272 ± 0.028 | 0.269 ± 0.028 | 1.226 ± 0.102 |
| BestBeam_oracle | 0.161 ± 0.008 | 0.000 ± 0.000 | 0.000 ± 0.000 | 1.00 ± 0.00 | 0.004 ± 0.001 | 0.000 ± 0.000 | n/a |

'39j met' is 1 for a seed when every critical user's violation rate over its feasible slots is <= eps. The P1 objective is utility - lambda_F bits - lambda_B sum_k s_k - lambda_R CVaR; it is undefined (n/a) for the oracle, which uses no feedback channel.

## Proposed vs every simple baseline (default point, seed-paired, Holm-corrected)

| other | Proposed - other | wins | Holm p | Proposed_risk - other | wins | Holm p |
|---|---|---|---|---|---|---|
| Baseline | 0.047 ± 0.004 | 20/20 | 7.5e-15 | 0.046 ± 0.004 | 20/20 | 4.3e-15 |
| fill_periodic | 0.155 ± 0.008 | 20/20 | 4.7e-19 | 0.153 ± 0.008 | 20/20 | 2.5e-19 |
| fill_age | 0.099 ± 0.006 | 20/20 | 3.8e-18 | 0.097 ± 0.005 | 20/20 | 1.7e-18 |
| fill_uncertainty | 0.803 ± 0.083 | 20/20 | 2.5e-14 | 0.801 ± 0.083 | 20/20 | 2.5e-14 |
| fill_importance | 0.091 ± 0.006 | 20/20 | 2.4e-17 | 0.089 ± 0.006 | 20/20 | 1.6e-17 |
| fill_channel | 0.976 ± 0.084 | 20/20 | 3.7e-15 | 0.974 ± 0.084 | 20/20 | 3.7e-15 |
| importance_only | 0.091 ± 0.006 | 20/20 | 2.4e-17 | 0.089 ± 0.006 | 20/20 | 1.6e-17 |
| snr_threshold | 0.676 ± 0.065 | 20/20 | 1.6e-14 | 0.674 ± 0.066 | 20/20 | 1.7e-14 |

fill_* are the five faculty baselines (largest mode that fits, ASSUMPTIONS item 64); Proposed_risk adds the critical-user virtual queue (items 65-66).

## Gap decomposition at the default point (paired by seed)

| pair | meaning | utility difference |
|---|---|---|
| Exact - Optimised | information gap | 0.059 ± 0.004 |
| Optimised - Proposed | greedy gap | -0.000 ± 0.001 |
| Proposed - Baseline | contribution | 0.047 ± 0.004 |

## Greedy vs DP

* Random instances (2000, K<=8, random budgets): mean greedy/DP value ratio **0.9829**.
* On the TVCSI estimates along the Proposed trajectory at the default point: mean ratio of estimated utility **0.99998** (± 0.00000 over seeds), worst slot 0.9960, greedy exactly optimal in 95.1% of slots.

## Expected ordering Exact >= Optimised >= Proposed >= Baseline

Checked at the default point and at every point of the five 1-D sweeps using the paired per-seed utility difference. A violation is listed when the mean difference is negative; 'significant' means the 95% interval excludes zero.

**The expected ordering is violated at 44 of 204 (point, pair) checks.**

| sweep | x | pair | mean difference | 95% CI excludes 0 |
|---|---|---|---|---|
| default | default | Optimised - Proposed | -0.000 ± 0.001 | no |
| budget | 0.075 | Optimised - Proposed | -0.000 ± 0.004 | no |
| budget | 0.1 | Optimised - Proposed | -0.000 ± 0.005 | no |
| budget | 0.125 | Optimised - Proposed | -0.003 ± 0.003 | yes |
| budget | 0.15 | Optimised - Proposed | -0.003 ± 0.003 | yes |
| budget | 0.25 | Optimised - Proposed | -0.000 ± 0.001 | no |
| budget | 0.3 | Optimised - Proposed | -0.001 ± 0.001 | no |
| budget | 0.9 | Optimised - Proposed | -0.000 ± 0.000 | no |
| critical_share | 0 | Optimised - Proposed | -0.000 ± 0.001 | no |
| critical_share | 0.1 | Optimised - Proposed | -0.000 ± 0.001 | no |
| critical_share | 0.2 | Optimised - Proposed | -0.000 ± 0.001 | no |
| critical_share | 0.25 | Optimised - Proposed | -0.000 ± 0.001 | no |
| critical_share | 0.3 | Optimised - Proposed | -0.000 ± 0.001 | no |
| critical_share | 0.4 | Optimised - Proposed | -0.000 ± 0.001 | no |
| critical_share | 0.6 | Optimised - Proposed | -0.000 ± 0.001 | no |
| critical_share | 0.7 | Optimised - Proposed | -0.000 ± 0.001 | no |
| critical_share | 0.8 | Optimised - Proposed | -0.000 ± 0.001 | no |
| critical_share | 0.9 | Optimised - Proposed | -0.002 ± 0.001 | yes |
| critical_share | 1 | Optimised - Proposed | -0.001 ± 0.002 | no |
| snr | 2.5 | Optimised - Proposed | -0.001 ± 0.006 | no |
| snr | 5 | Optimised - Proposed | -0.004 ± 0.005 | no |
| snr | 10 | Optimised - Proposed | -0.000 ± 0.002 | no |
| snr | 15 | Optimised - Proposed | -0.000 ± 0.001 | no |
| snr | 20 | Optimised - Proposed | -0.000 ± 0.001 | no |
| snr | 25 | Optimised - Proposed | -0.000 ± 0.000 | no |
| snr | 27.5 | Optimised - Proposed | -0.000 ± 0.000 | no |
| snr | 30 | Optimised - Proposed | -0.000 ± 0.000 | no |
| speed | 3 | Optimised - Proposed | -0.001 ± 0.001 | no |
| speed | 10 | Optimised - Proposed | -0.000 ± 0.001 | no |
| speed | 15 | Optimised - Proposed | -0.000 ± 0.001 | no |
| speed | 20 | Optimised - Proposed | -0.000 ± 0.001 | no |
| speed | 30 | Optimised - Proposed | -0.000 ± 0.001 | no |
| speed | 50 | Optimised - Proposed | -0.001 ± 0.001 | no |
| speed | 60 | Optimised - Proposed | -0.001 ± 0.001 | yes |
| speed | 80 | Optimised - Proposed | -0.001 ± 0.001 | no |
| speed | 100 | Optimised - Proposed | -0.000 ± 0.000 | no |
| users | 2 | Optimised - Proposed | -0.000 ± 0.000 | no |
| users | 3 | Optimised - Proposed | -0.000 ± 0.001 | no |
| users | 6 | Optimised - Proposed | -0.000 ± 0.001 | no |
| users | 8 | Optimised - Proposed | -0.000 ± 0.001 | no |
| users | 10 | Optimised - Proposed | -0.000 ± 0.001 | no |
| users | 12 | Optimised - Proposed | -0.001 ± 0.001 | yes |
| users | 14 | Optimised - Proposed | -0.001 ± 0.001 | no |
| users | 16 | Optimised - Proposed | -0.000 ± 0.001 | no |

Violations per pair: Optimised - Proposed: 44.

### Where Proposed significantly beats Baseline

| sweep | x | Proposed - Baseline |
|---|---|---|
| budget | 0.04 | 1.321 ± 0.111 |
| budget | 0.05 | 1.321 ± 0.111 |
| budget | 0.075 | 0.258 ± 0.058 |
| budget | 0.1 | 0.685 ± 0.086 |
| budget | 0.125 | 0.078 ± 0.006 |
| budget | 0.15 | 0.078 ± 0.006 |
| budget | 0.2 | 0.073 ± 0.006 |
| budget | 0.25 | 0.047 ± 0.004 |
| budget | 0.3 | 0.049 ± 0.004 |
| budget | 0.4 | 0.062 ± 0.005 |
| budget | 0.5 | 0.021 ± 0.004 |
| budget | 0.6 | 0.023 ± 0.004 |
| budget | 0.75 | 0.025 ± 0.004 |
| budget | 0.9 | 0.025 ± 0.004 |
| budget | 1 | 0.026 ± 0.004 |
| critical_share | 0 | 0.017 ± 0.003 |
| critical_share | 0.1 | 0.034 ± 0.004 |
| critical_share | 0.2 | 0.047 ± 0.004 |
| critical_share | 0.25 | 0.047 ± 0.004 |
| critical_share | 0.3 | 0.047 ± 0.004 |
| critical_share | 0.4 | 0.057 ± 0.005 |
| critical_share | 0.5 | 0.065 ± 0.004 |
| critical_share | 0.6 | 0.071 ± 0.005 |
| critical_share | 0.7 | 0.079 ± 0.005 |
| critical_share | 0.8 | 0.079 ± 0.005 |
| critical_share | 0.9 | 0.080 ± 0.004 |
| critical_share | 1 | 0.081 ± 0.005 |
| snr | -5 | 0.013 ± 0.012 |
| snr | -2.5 | 0.028 ± 0.004 |
| snr | 0 | 0.043 ± 0.015 |
| snr | 2.5 | 0.162 ± 0.008 |
| snr | 5 | 0.208 ± 0.010 |
| snr | 7.5 | 0.143 ± 0.008 |
| snr | 10 | 0.080 ± 0.006 |
| snr | 12.5 | 0.050 ± 0.004 |
| snr | 15 | 0.047 ± 0.004 |
| snr | 17.5 | 0.036 ± 0.004 |
| snr | 20 | 0.023 ± 0.003 |
| snr | 22.5 | 0.013 ± 0.002 |
| snr | 25 | 0.008 ± 0.001 |
| snr | 27.5 | 0.006 ± 0.001 |
| snr | 30 | 0.004 ± 0.001 |
| snr | 32.5 | 0.003 ± 0.001 |
| snr | 35 | 0.002 ± 0.001 |
| speed | 3 | 0.035 ± 0.009 |
| speed | 5 | 0.033 ± 0.007 |
| speed | 10 | 0.031 ± 0.005 |
| speed | 15 | 0.038 ± 0.005 |
| speed | 20 | 0.037 ± 0.005 |
| speed | 30 | 0.047 ± 0.004 |
| speed | 40 | 0.068 ± 0.006 |
| speed | 50 | 0.087 ± 0.005 |
| speed | 60 | 0.108 ± 0.007 |
| speed | 70 | 0.132 ± 0.006 |
| speed | 80 | 0.146 ± 0.005 |
| speed | 90 | 0.166 ± 0.008 |
| speed | 100 | 0.180 ± 0.009 |
| users | 2 | 0.003 ± 0.001 |
| users | 3 | 0.215 ± 0.082 |
| users | 4 | 0.013 ± 0.002 |
| users | 5 | 0.244 ± 0.081 |
| users | 6 | 0.035 ± 0.005 |
| users | 8 | 0.047 ± 0.004 |
| users | 10 | 0.061 ± 0.004 |
| users | 12 | 0.053 ± 0.004 |
| users | 14 | 0.042 ± 0.004 |
| users | 16 | 0.050 ± 0.004 |

## Other observations (measured, stated plainly)

* Exact spends 21 of 256 bits per slot on average and reaches 2.839, above full feedback (2.804). The genie skips feedback whenever the predicted beam is already right and picks the cheapest mode whose decoded beam is right, so it is an upper bound on scheduling, not on CSI quality.
* The critical violation rate is 0.170-0.250 (scheme means) for the four main schemes at the default point. 16.1% of critical slots are infeasible even with the true best beam, so every scheme violates there; over the feasible slots the rates are Exact 0.011, Optimised 0.057, Proposed 0.056, Baseline 0.107 (fig 12b).
* Optimised (exact DP on Uhat) is below Proposed (greedy on the same Uhat) at 43 of 67 sweep points, although greedy is within 0.00% of the DP optimum on Uhat itself (above). Where Optimised loses, optimising an inaccurate estimate more exactly does not translate into higher true utility, and each scheme's predictor history follows its own decisions.

## TVCSI estimator calibration (default point, Proposed trajectory)

Mean estimated gain of feedback, Uhat[m] - Uhat[0], against the true gain U[m] - U[0] realised on the same user-slots, and their per-sample correlation.

| mode | estimated gain | true gain | correlation |
|---|---|---|---|
| 1 | 0.0027 | -0.0030 | 0.127 |
| 2 | 0.0163 | 0.0126 | 0.237 |
| 3 | 0.0186 | 0.0159 | 0.284 |

Uhat = v E[Q | gNB-side features] from the frozen learned estimator (S4, ASSUMPTIONS items 56-63), fitted on train seeds and chosen on validation seeds; these numbers are on the test seeds along the Proposed trajectory. The pre-S4 mean-regret plug-in (kept as Proposed_plugin) had a constant estimated gain of 0 here (correlation 0).

## Feedback needed to reach 0.9 x full-feedback utility (fig 10)

| speed [km/h] | Exact | Optimised | Proposed | Baseline |
|---|---|---|---|---|
| 3 | 0.040 ± 0.000 | 0.040 ± 0.000 | 0.040 ± 0.002 | 0.075 ± 0.011 |
| 5 | 0.040 ± 0.000 | 0.040 ± 0.000 | 0.040 ± 0.001 | 0.075 ± 0.011 |
| 10 | 0.040 ± 0.000 | 0.040 ± 0.000 | 0.040 ± 0.001 | 0.117 ± 0.011 |
| 15 | 0.040 ± 0.000 | 0.040 ± 0.001 | 0.040 ± 0.000 | 0.117 ± 0.010 |
| 20 | 0.040 ± 0.000 | 0.040 ± 0.000 | 0.040 ± 0.001 | 0.118 ± 0.010 |
| 30 | 0.040 ± 0.000 | 0.040 ± 0.003 | 0.040 ± 0.003 | 0.120 ± 0.009 |
| 40 | 0.040 ± 0.000 | 0.058 ± 0.005 | 0.057 ± 0.005 | 0.122 ± 0.007 |
| 50 | 0.040 ± 0.000 | 0.069 ± 0.004 | 0.069 ± 0.004 | 0.124 ± 0.008 |
| 60 | 0.040 ± 0.000 | 0.077 ± 0.005 | 0.076 ± 0.005 | 0.181 ± 0.013 |
| 70 | 0.040 ± 0.000 | 0.083 ± 0.004 | 0.083 ± 0.004 | 0.208 ± 0.006 |
| 80 | 0.040 ± 0.000 | 0.088 ± 0.005 | 0.088 ± 0.005 | 0.220 ± 0.005 |
| 90 | 0.040 ± 0.000 | 0.091 ± 0.005 | 0.091 ± 0.005 | 0.233 ± 0.004 |
| 100 | 0.040 ± 0.000 | 0.095 ± 0.005 | 0.094 ± 0.005 | 0.243 ± 0.034 |

Entries are budget fractions of K*C_3.

## Solver runtime per slot decision [ms] (fig 14)

| K | Baseline | Brute force | DP | Greedy |
|---|---|---|---|---|
| 2 | 0.015 | 0.012 | 0.028 | 0.023 |
| 4 | 0.014 | 0.021 | 0.055 | 0.037 |
| 6 | 0.015 | 0.217 | 0.079 | 0.052 |
| 8 | 0.016 | 6.097 | 0.144 | 0.069 |
| 10 | 0.015 | 124.793 | 0.134 | 0.087 |
| 12 | 0.016 | — | 0.184 | 0.117 |
| 16 | 0.014 | — | 0.218 | 0.127 |
| 32 | 0.014 | — | 0.405 | 0.243 |
| 64 | 0.015 | — | 0.867 | 0.469 |
| 128 | 0.018 | — | 2.000 | 1.004 |
| 256 | 0.021 | — | 4.851 | 2.090 |
| 500 | 0.026 | — | 13.193 | 4.025 |

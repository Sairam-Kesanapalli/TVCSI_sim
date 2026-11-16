# Sensitivity of the constraint metrics (default point)

The constraint parameters of P1 (Eq. 39) have no single correct value. Defaults are taken from 3GPP where a standard exists (ASSUMPTIONS.md items 39-41); this file re-checks every conclusion over a range of values. Mean ± 95% t-interval over the test seeds.

## eps (Eq. 39j): share of seeds where every critical user meets the tolerance

Evaluated over each critical user's feasible slots. Default eps = 0.1 (3GPP TS 38.214 5.2.2.1 CQI target BLER). The URLLC target 1e-5 (TR 38.913 7.9) is not resolvable here: each critical user has about 1900 slots per seed, of which only the feasible ones count.

| scheme | eps = 0.01 | eps = 0.05 | eps = 0.1 |
|---|---|---|---|
| Exact | 0.1 | 1.0 | 1.0 |
| Proposed | 0.0 | 0.1 | 1.0 |
| Optimised | 0.0 | 0.1 | 1.0 |
| Baseline | 0.0 | 0.0 | 0.1 |
| importance_only | 0.0 | 0.0 | 0.0 |
| snr_threshold | 0.0 | 0.1 | 0.1 |
| prediction_only | 0.0 | 0.0 | 0.0 |
| BestBeam_oracle | 1.0 | 1.0 | 1.0 |

## lambda (Eq. 39a): P1 objective, one weight varied at a time

Defaults: lambda_F = 0.001, lambda_B = 0.05, lambda_R = 0.1. No standard value exists for these weights.

**lambda_F**

| scheme | 0 | 0.0005 | 0.001 | 0.002 |
|---|---|---|---|---|
| Exact | 2.708 ± 0.018 | 2.698 ± 0.018 | 2.687 ± 0.018 | 2.667 ± 0.018 |
| Proposed | 2.580 ± 0.021 | 2.452 ± 0.021 | 2.324 ± 0.021 | 2.068 ± 0.021 |
| Optimised | 2.580 ± 0.022 | 2.452 ± 0.022 | 2.324 ± 0.022 | 2.068 ± 0.022 |
| Baseline | 2.514 ± 0.023 | 2.386 ± 0.023 | 2.258 ± 0.023 | 2.002 ± 0.023 |
| importance_only | 2.508 ± 0.021 | 2.380 ± 0.021 | 2.252 ± 0.021 | 1.996 ± 0.021 |
| snr_threshold | 1.794 ± 0.078 | 1.666 ± 0.078 | 1.538 ± 0.078 | 1.282 ± 0.078 |
| prediction_only | 0.884 ± 0.141 | 0.884 ± 0.141 | 0.884 ± 0.141 | 0.884 ± 0.141 |

**lambda_B**

| scheme | 0 | 0.05 | 0.1 |
|---|---|---|---|
| Exact | 2.713 ± 0.018 | 2.687 ± 0.018 | 2.661 ± 0.018 |
| Proposed | 2.405 ± 0.021 | 2.324 ± 0.021 | 2.244 ± 0.022 |
| Optimised | 2.404 ± 0.021 | 2.324 ± 0.022 | 2.243 ± 0.023 |
| Baseline | 2.347 ± 0.022 | 2.258 ± 0.023 | 2.169 ± 0.024 |
| importance_only | 2.298 ± 0.021 | 2.252 ± 0.021 | 2.207 ± 0.022 |
| snr_threshold | 1.613 ± 0.078 | 1.538 ± 0.078 | 1.463 ± 0.079 |
| prediction_only | 0.884 ± 0.141 | 0.884 ± 0.141 | 0.884 ± 0.141 |

**lambda_R**

| scheme | 0 | 0.1 | 0.2 |
|---|---|---|---|
| Exact | 2.792 ± 0.018 | 2.687 ± 0.018 | 2.583 ± 0.018 |
| Proposed | 2.444 ± 0.020 | 2.324 ± 0.021 | 2.205 ± 0.023 |
| Optimised | 2.443 ± 0.020 | 2.324 ± 0.022 | 2.204 ± 0.024 |
| Baseline | 2.387 ± 0.021 | 2.258 ± 0.023 | 2.129 ± 0.026 |
| importance_only | 2.388 ± 0.020 | 2.252 ± 0.021 | 2.117 ± 0.023 |
| snr_threshold | 1.773 ± 0.070 | 1.538 ± 0.078 | 1.303 ± 0.087 |
| prediction_only | 1.232 ± 0.125 | 0.884 ± 0.141 | 0.537 ± 0.156 |

### Full grid

Over all 36 combinations of the three weights: Proposed beats Baseline in mean in **36 of 36**; it is significantly worse (95% interval below zero) in **0 of 36**.

Best implementable scheme (highest mean objective) per combination: Proposed 36.

## Payload size (Eq. 39i): every payload multiplied by a scale factor

Base sizes (TS 22.185): critical 1200 B, normal 300 B, background 50 B; 270 PRBs shared by K = 8 users. The scale applies to the Shannon check of Eq. 39i only; the measured Q curves keep the base sizes (a different payload would be a different measured curve).

| scale | infeasible share (oracle) | Exact miss (feasible) | Optimised miss (feasible) | Proposed miss (feasible) | Baseline miss (feasible) |
|---|---|---|---|---|---|
| 0.25 | 0.000 ± 0.000 | 0.002 ± 0.000 | 0.005 ± 0.001 | 0.005 ± 0.001 | 0.008 ± 0.001 |
| 0.5 | 0.000 ± 0.000 | 0.004 ± 0.000 | 0.007 ± 0.001 | 0.007 ± 0.001 | 0.011 ± 0.001 |
| 1 | 0.004 ± 0.001 | 0.009 ± 0.001 | 0.013 ± 0.001 | 0.013 ± 0.001 | 0.020 ± 0.002 |
| 2 | 0.066 ± 0.003 | 0.010 ± 0.001 | 0.026 ± 0.002 | 0.026 ± 0.002 | 0.036 ± 0.002 |

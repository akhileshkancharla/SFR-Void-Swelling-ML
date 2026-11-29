# Figure 6 model check

Input: `cleaned_dataset/sfr_swelling_analysis_v1.csv`, restricted to 176 Figure 6 net volume-change points in eight source files. The original CSV was not changed.

## Leave one source series out

The score is the mean of eight held-out-series MAEs, in percentage points of net volume change. Models used fixed settings and the same eight splits. No random row split was used.

| Model | Mean series MAE | Worst series MAE |
|---|---:|---:|
| Dose and context spline | 2.466 | 4.884 |
| Random forest | 2.999 | 5.397 |
| Dose spline | 3.147 | 5.255 |
| Gradient boosting | 3.155 | 5.541 |
| Training median | 3.258 | 6.326 |
| Training mean | 3.611 | 5.764 |
| Physics mean plus GP residual | 3.727 | 8.338 |

The spline improved mean series MAE by 24.3% against the training median in this independent local implementation. The earlier Fabric notebook reported 26.7% with its own spline configuration; these are separate runs and should not be combined.

## Facility transfer

| Train to test | Best RMSE in this check | Mean baseline RMSE | Notes |
|---|---:|---:|---|
| FBTR to FFTF | 4.052, gradient boosting | 5.278 | Random forest: 4.067. Both still underpredict high values. |
| FFTF to FBTR | 2.830, dose and context spline | 3.630 | Median baseline: 3.164. |

The directions have different test sets (127 and 49 points) and are not directly comparable. D9 Figure 6B remains difficult: when training on FBTR and testing on FFTF, gradient boosting MAE was 3.963 and random forest MAE was 4.095, with maximum point errors of 12.208 and 13.142 percentage points respectively. The dose and context spline MAE was 5.540 for this subgroup.

## Stress checks

- The 21 held-out points with observed net volume change at or above 10% were underpredicted by every tested model on average. Random forest had the smallest MAE in this subset at 5.258 percentage points, with bias of -4.449. These values indicate substantial high-end error, not an accurate 10% crossing dose.
- Removing the 15 flagged negative Figure 6 points and refitting all eight folds changed the context spline mean series MAE from 2.466 to 2.474. The model ranking at the top did not change.
- The fixed physics-plus-GP approach had empirical coverage of 62.2% for FBTR-to-FFTF and 59.2% for FFTF-to-FBTR using nominal 90% intervals. Its intervals are not calibrated. This specific GP setup is a diagnostic comparison, not a definitive test of all physics-informed methods.

## Decision

Keep the dose and context spline as the current cross-series reference model. Keep random forest and gradient boosting as facility-transfer comparators. Do not present the current GP intervals or a 10% crossing dose as validated. The next evidence needed is an independent specimen-level set with exact irradiation conditions, source provenance, and measurement uncertainty.

Reproduce with `work/check_figure6_models.py` and the project-local Python packages under `work/pydeps`. The output CSVs contain point-level predictions, per-series scores, facility-transfer scores, subgroup scores, and negative-value sensitivity results.

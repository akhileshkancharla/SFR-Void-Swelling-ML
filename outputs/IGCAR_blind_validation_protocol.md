# Proposed independent validation of the SFR swelling pilot

## Purpose

Test whether a model trained only on the published Figure 6 data predicts net volume change for independent specimens better than a simple training-set baseline. This is a research validation exercise, not a component qualification or safety assessment.

## Data boundary

IGCAR may retain all specimen records within its approved environment. The team can provide the frozen model and evaluation code for review and local execution. Returned results can be aggregate scores and approved plots. No raw or identifiable records need to leave that environment.

## Before opening the test set

1. Freeze the cleaned dataset version, model code, software versions and fitted model. Preserve the eight Figure 6 source files and the 16 flagged negative points with their audit status.
2. Agree on the exact target. The existing pilot predicts percent net volume change. If the IGCAR records measure another quantity, such as void swelling from microscopy or diametral strain, do not mix targets; define a separate evaluation.
3. Agree on the test cohort and exclusions before seeing its outcomes. Group repeated measurements by specimen, alloy heat and campaign. Mark records outside the published data's dose and temperature ranges.
4. Agree on whether the main score is specimen-weighted or group-weighted MAE. Report both when possible, plus RMSE and signed bias, in percentage points.

## Blind test

- Run the frozen dose and context spline and a training-average or training-median baseline on the same specimens.
- Report errors overall and separately for material, component type, dose range and temperature range. Show the count for every subgroup.
- Examine observed values at or above 10% net volume change separately. Do not estimate a 10% crossing dose unless the specimen series includes measurements that bracket that level and the target definition matches the pilot.
- Record how many observations lie outside training dose or temperature coverage. Treat those results as extrapolation.
- If uncertainty intervals are included, report empirical coverage and width; do not call them calibrated unless an independent calibration procedure has been completed.

## Decision after the test

The collaboration should review the model and baseline results, subgroup failures, provenance and measurement uncertainty together. Only then decide whether additional IGCAR data would help, which conditions it should cover, and whether to retrain. The blind test should remain untouched for future comparisons.

## Current evidence boundary

The published-data pilot has 176 Figure 6 points in eight digitized source series. All 16 flagged negative values in the wider swelling dataset match the raw spreadsheets; the original measurements have not been verified point by point. The model is not qualified for design, operational or safety decisions.

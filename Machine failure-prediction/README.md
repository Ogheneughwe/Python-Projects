# Machine Failure Prediction — Week 1

**Author:** Ogheneughwe Godwin AKISE
**Programme:** AMDOR Analytics Intermediate Data Science Internship — Programme 02 (Manufacturing), Week 1, December 2026

## 1. Problem

Unexpected machine failures stop production, raise maintenance costs and delay orders. The plant wants to know whether sensor readings and operating conditions contain warning signals that can help technicians decide **which machines to inspect first**.

- **Prediction task:** binary classification. Given one operating snapshot (sensor readings + product type), estimate a risk score for `Machine failure` (1 = failed, 0 = did not).
- **Intended use:** rank records for inspection. The model supports, and does not replace, maintenance judgement.
- **Out of scope:** proving physical causes; automatically controlling or shutting down equipment; guaranteeing every failure is caught; using post-failure information as a predictor.

## 2. Data

`data/ai4i2020.csv` — the AI4I 2020 Predictive Maintenance dataset (synthetic), 10,000 rows × 14 columns.

### Data dictionary

| Column | Type | Meaning | Used as predictor? |
|---|---|---|---|
| UDI | int | Row number (1–10,000); rows are in time order | No — identifier |
| Product ID | text | Quality letter + serial number, unique on every row | No — identifier |
| Type | category | Product quality: L (low, 60%), M (medium, 30%), H (high, 10%) | Yes |
| Air temperature [K] | float | Air temperature around the machine | Yes |
| Process temperature [K] | float | Process temperature | Yes |
| Rotational speed [rpm] | int | Spindle speed | Yes |
| Torque [Nm] | float | Twisting force (load) | Yes |
| Tool wear [min] | int | Minutes the current tool has been used | Yes |
| Machine failure | 0/1 | **Target** | Target |
| TWF, HDF, PWF, OSF, RNF | 0/1 | Failure modes: tool wear, heat dissipation, power, overstrain, random | **No — leakage** (used only for error analysis) |

### Brief fields not supported by this data

| Brief field | Status |
|---|---|
| machine_id | Not available. Product ID is unique per row, so no machine histories. |
| timestamp | No clock time. UDI gives the order of the rows, which form one sequence of 120 tools. |
| vibration | Not available. |
| maintenance_history | Only tool wear. No service records or time since maintenance. |

Rolling averages, sensor variability and time-since-maintenance features were **not built this week**. The rows form one sequence, but there is no clock time, machine ID or maintenance log; tool wear already measures time since the last tool change. Rolling features along UDI are a next step.

### Data-quality notes

- No missing values, no duplicate rows, no impossible readings (temperatures in range, speed/torque > 0, tool wear ≥ 0, process temperature always above air temperature). **No rows excluded.**
- **Class imbalance:** 339 failures (3.39%) vs 9,661 non-failures.
- **Label noise:** 9 failures have no mode flagged; 18 records have RNF = 1 but `Machine failure` = 0; 24 failures have two or more modes. The target is kept exactly as supplied.
- **The rows are a time sequence.** Air temperature is smooth along UDI (lag-1 autocorrelation 0.999), and tool wear rises by 2, 3 or 5 minutes per row (after an L, M or H product) and resets 119 times: 120 tools used one after another. Torque is not linked row to row (0.005) because it depends on each product.

## 3. Method

1. **Leakage control:** the five failure-mode flags, the target and the two IDs are excluded. An `assert` in the notebook fails if any appear in the predictors.
2. **Engineered features** (same-row only, no future data): `temp_diff_K` = process − air temperature; `power_W` = torque × speed × 2π/60; `strain_minNm` = tool wear × torque.
3. **Split:** stratified 80/20 train/test, seed 42 (8,000 / 2,000 rows; 271 / 68 failures). The test set is used once.
4. **Preprocessing inside scikit-learn Pipelines** (feature creation, scaling, one-hot encoding), so nothing is fitted on test data.
5. **Baselines:** always-"no failure" (shows the accuracy trap) and logistic regression on raw inputs.
6. **Candidates:** logistic regression, random forest and XGBoost with engineered features and class weighting. Compared on 5-fold stratified cross-validation using **PR-AUC** (suited to rare events).
7. **Tuning:** small grid search on the selected model (CV PR-AUC).
8. **Alert threshold:** chosen on out-of-fold training predictions to minimise cost, assuming **a missed failure costs 10 units and a false alarm 1 unit**.
9. **Evaluation:** precision, recall, F1, ROC-AUC, PR-AUC, confusion matrix, false-negative rate, business cost, recall by failure mode, and a time-ordered split (train on earlier rows, test on later rows) as a check.
10. **Interpretation:** permutation importance (test set) and the forest's built-in importance.

## 4. Results

### Cross-validation (training data, 5 folds)

| Model | PR-AUC | ROC-AUC | Recall @0.5 | Precision @0.5 |
|---|---|---|---|---|
| Always "no failure" | 0.034 | 0.500 | 0.000 | 0.000 |
| Logistic regression (raw) — baseline | 0.441 | 0.897 | 0.804 | 0.137 |
| Logistic regression (+features) | 0.459 | 0.923 | 0.841 | 0.162 |
| **Random forest (+features)** | **0.890** | 0.979 | 0.834 | 0.847 |
| XGBoost (+features) | 0.863 | 0.980 | 0.838 | 0.734 |

Selected: **random forest**, tuned to `max_features=0.5`, `min_samples_leaf=2` (CV PR-AUC 0.897). Threshold: **0.49**.

### Test set (2,000 records, 68 failures — used once)

| Model | Caught | Missed | False alarms | Recall | Precision | F1 | ROC-AUC | PR-AUC | Cost |
|---|---|---|---|---|---|---|---|---|---|
| Always "no failure" | 0 | 68 | 0 | 0.000 | 0.000 | 0.000 | 0.500 | 0.034 | 680 |
| Logistic regression (raw) | 56 | 12 | 339 | 0.824 | 0.142 | 0.242 | 0.907 | 0.382 | 459 |
| **Random forest (final, @0.49)** | **58** | **10** | **11** | **0.853** | **0.841** | **0.847** | **0.969** | **0.873** | **111** |

The always-"no failure" model has 96.6% accuracy and catches nothing, so accuracy is not used to judge models.

**Recall by failure mode (test):** HDF 29/29, PWF 13/13, OSF 16/16, **TWF 2/10**, no-mode 0/2. Tool-wear failures are the main weakness.

**Time-ordered check (train on first 80% of rows by UDI, test on last 20%):** recall 0.718, precision 0.718, PR-AUC 0.785, ROC-AUC 0.973 (39 failures). The random-split figures are probably a best case; the time-ordered figures are the more realistic estimate for future use.

**Most influential inputs (permutation importance, drop in PR-AUC):** torque 0.61, rotational speed 0.52, air temperature 0.47, tool wear 0.30, process temperature 0.24, Type 0.05. These are associations, not causes.

**Inspection capacity (test set):** top 50 records (2.5%) → 48 failures caught (71%); top 68 → 58 (85%); top 200 → 63 (93%).

## 5. How to reproduce

**Google Colab (recommended)**
1. Open `notebooks/Machine_Failure_Prediction_Week1.ipynb` in Colab.
2. Runtime → Run all. When asked, upload `data/ai4i2020.csv`.
3. The last cell downloads `week1_outputs.zip`.

**Locally**
```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/Machine_Failure_Prediction_Week1.ipynb
```
Run from this project folder so the notebook finds `data/` and writes to `outputs/` (or copy the CSV next to the notebook). Seed 42 is fixed; full run takes about a minute.

## 6. Outputs

| Path | Contents |
|---|---|
| `outputs/figures/` | 13 charts (class balance, sensor distributions, speed–torque, correlation, UDI check, engineered features, CV comparison, threshold, confusion matrices, ROC/PR, importances, capacity) |
| `outputs/models/failure_model.joblib` | Trained pipeline + threshold + cost assumption |
| `outputs/metrics.json` | Headline metrics, settings and library versions |
| `outputs/cv_model_comparison.csv` | Cross-validation results |
| `outputs/test_model_comparison.csv` | Test results incl. confusion counts and cost |
| `outputs/recall_by_failure_mode.csv` | Error analysis by failure mode |
| `outputs/risk_scores_test.csv` | Risk score, band and flag for each test record |
| `outputs/capacity_table.csv` | Failures caught per inspection budget |
| `outputs/permutation_importance.csv`, `model_feature_importance.csv` | Interpretation |
| `outputs/field_availability.csv` | Brief fields vs available data |

Loading the model:
```python
import joblib, pandas as pd
bundle = joblib.load("outputs/models/failure_model.joblib")
scores = bundle["model"].predict_proba(new_df[bundle["features"]])[:, 1]
flags = scores >= bundle["threshold"]
```

## 7. Repository layout

```
machine-failure-prediction/
├── data/ai4i2020.csv
├── notebooks/Machine_Failure_Prediction_Week1.ipynb
├── outputs/  (figures/, models/, CSVs, metrics.json)
├── presentation/  (Friday slide outline)
├── README.md
├── MODEL_CARD.md
└── requirements.txt
```

See `MODEL_CARD.md` for intended use, assumptions, limitations and risks.

# Model Card — Machine Failure Risk Ranker (Week 1)

**Author:** Ogheneughwe Godwin AKISE · AMDOR Analytics Intermediate Data Science Internship, Week 1 · December 2026
**Artefact:** `outputs/models/failure_model.joblib`

## Model details
- **Type:** random forest classifier (scikit-learn), 300 trees, `max_features=0.5`, `min_samples_leaf=2`, `class_weight="balanced"`, seed 42.
- **Pipeline:** feature creation (temperature difference, mechanical power, tool wear × torque) → one-hot encoding of `Type` → classifier. All steps are fitted on training data only.
- **Inputs:** Type, air temperature, process temperature, rotational speed, torque, tool wear.
- **Output:** a risk score from 0 to 1, and a flag when the score is ≥ **0.49**.

## Intended use
- **Primary use:** rank operating records so the maintenance team can decide which to inspect first, within its daily inspection capacity.
- **Users:** maintenance planners and technicians, who make the final decision.
- **Not for:** automatically stopping or controlling machines; claiming a reading *causes* failure; guaranteeing that all failures will be caught; predicting how many hours or days ahead a failure will occur.

## Training and evaluation data
- AI4I 2020 Predictive Maintenance dataset (synthetic), 10,000 records, 339 failures (3.39%).
- Stratified 80/20 split: 8,000 training records (271 failures), 2,000 test records (68 failures).
- Model choice, tuning and threshold were all decided by 5-fold cross-validation on the training set. The test set was used once.

## Performance (test set, threshold 0.49)

| Metric | Value |
|---|---|
| Recall (failures caught) | 0.853 (58 of 68) |
| False-negative rate (failures missed) | 0.147 (10 of 68) |
| Precision (alerts that are real) | 0.841 (58 of 69) |
| F1 | 0.847 |
| ROC-AUC | 0.969 |
| PR-AUC | 0.873 |
| False alarms | 11 of 1,932 non-failures |
| Business cost (10 × missed + 1 × false alarm) | 111 units (baseline LR: 459; no model: 680) |

**By failure mode:** heat dissipation 29/29, power 13/13, overstrain 16/16, **tool wear 2/10**, unlabelled failures 0/2.
**Time-ordered check (train on earlier rows, test on later rows):** recall and precision 0.718, PR-AUC 0.785.

## Assumptions
- One row = one operating snapshot; readings and label refer to the same moment. Rows are in time order, but the main evaluation treats them as a random sample (a time-ordered check is reported).
- A missed failure costs about **10×** a false alarm. This is a placeholder and must be confirmed with the business.
- `Machine failure` is the correct target, used as supplied despite known label noise.
- Future data will look like the training data (same machines, product types and operating ranges).

## Limitations
- **Synthetic data with rule-based failures.** Real plant data will be noisier; expect lower scores.
- **No machine ID, clock time, vibration or maintenance logs.** The rows form one sequence of 120 tools, but the model cannot give a lead time, and rolling features were not built this week.
- **Weak on tool-wear failures** (2 of 10 caught). Tool-wear failures occur at high wear (about 200–240 minutes) where many healthy records also sit.
- **Small number of failures** (68 in test). Each miss moves recall by about 1.5 points; the time-ordered check suggests the headline figures are optimistic.
- **Risk scores are relative rankings, not calibrated probabilities**, because failures were up-weighted in training.
- **Random failures and unlabelled failures cannot be predicted** from these readings.

## Risks and mitigations
| Risk | Mitigation |
|---|---|
| Missed failure leads to breakdown | Keep a tool-life rule alongside the model; review recall monthly; technicians keep final say |
| Alert fatigue from false alarms | Set the alert level from the capacity table; track the hit rate of inspections |
| Over-trust in feature importance as cause | Present drivers as associations only |
| Data drift (new machines, products, conditions) | Re-validate on real plant data before use; retrain when operating ranges change |
| Wrong cost assumption | Confirm costs with maintenance and finance, then re-run the threshold step |

## Interpretation
Permutation importance (drop in test PR-AUC): torque 0.61, rotational speed 0.52, air temperature 0.47, tool wear 0.30, process temperature 0.24, Type 0.05. Failures are **associated with** high or unusual load, long tool use and a small gap between process and air temperature. These are associations within this dataset, not proof of physical cause.

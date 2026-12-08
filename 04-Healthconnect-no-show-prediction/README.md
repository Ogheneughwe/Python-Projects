<div align="center">

<img src="assets/analystlab_logo.png" alt="AnalystLab Africa" width="200">

# HealthConnect Clinic: Appointment No-Show Risk Model

### Ranking booked appointments by no-show risk so clinic staff know where a supportive reminder will help most

<br>

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-logistic%20regression-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google%20Colab-Notebooks-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Weeks](https://img.shields.io/badge/Weeks-4%20to%208-63A537?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Demo%20candidate-D9730F?style=for-the-badge)

**Problem framing &nbsp;·&nbsp; Baseline &nbsp;·&nbsp; Refinement &nbsp;·&nbsp; Error analysis &nbsp;·&nbsp; Stability testing &nbsp;·&nbsp; Cross-track integration &nbsp;·&nbsp; Model card**

<sub>

[**Question**](#-the-clinic-question) &nbsp;•&nbsp; [**Results**](#-key-results) &nbsp;•&nbsp; [**Charts**](#-the-evidence) &nbsp;•&nbsp; [**Journey**](#-the-week-4-to-8-journey) &nbsp;•&nbsp; [**Model**](#-the-final-model) &nbsp;•&nbsp; [**Run it**](#-run-it) &nbsp;•&nbsp; [**Limits**](#-limits)

</sub>

**AnalystLab Africa Experience Lab &nbsp;·&nbsp; Data Science track &nbsp;·&nbsp; Weeks 4 to 8 project**

</div>

<br>

## 🎯 The clinic question

HealthConnect Clinic, a fictional healthcare provider, loses capacity to missed appointments. Staff can only phone or message so many patients, so the question is where that effort goes:

<table>
<tr>
<td>

**Can the information available when an appointment is booked rank appointments by no-show risk, so that supportive reminders go to the patients who may need them most?**

</td>
</tr>
</table>

The model is **advisory**. It prioritises outreach. It does not cancel, penalise or restrict anyone.

## 📊 Key results

| Question | Answer |
|---|---|
| What was modelled? | 4,737 attended and no-show appointments from a 5,000-row dataset (263 cancelled appointments were left out). Test set: 966 appointments, half no-shows. |
| How was it split? | By patient (`GroupShuffleSplit`, 80/20, `random_state=42`), so no patient appears in both train and test. 1,696 patients in total. |
| Final model | Logistic regression, `class_weight="balanced"`, 38 features, alert threshold **0.45**. |
| How well does it rank? | Hold-out **ROC-AUC 0.689**, **PR-AUC 0.672**. Moderate discrimination. |
| At the 0.45 threshold | **Recall 0.718** (347 of 483 no-shows flagged), **precision 0.607**, F1 0.658. |
| The price of that recall | **225 attending patients flagged** and **136 no-shows missed** on the hold-out set. |
| Does it beat the Week 5 baseline? | **Not clearly.** Mean cross-validated ROC-AUC 0.6750 against 0.6756, and PR-AUC 0.6812 against 0.6819. The candidate won 3 of 5 folds on ROC-AUC and 2 of 5 on PR-AUC. |
| Was the simpler model better? | No. Dropping two calendar features cost 0.0021 recall at 0.45, just over the 0.002 limit set in advance, so the full 38 features were kept. |
| Is it ready for production? | **No.** It is a demonstration and integration candidate. The threshold is provisional and the engineering pipeline check is still open (see [Limits](#-limits)). |

**Recommendation.** Use the score to order a reminder list, keep a person in the loop, and agree the threshold with the clinic once outreach capacity is known. Present the model as a moderate prioritisation tool, not as an accurate predictor.

## 📈 The evidence

| | |
|---|---|
| ![Confusion matrix](assets/01_confusion_matrix.png) | ![Folds](assets/02_baseline_vs_final_folds.png) |
| **Hold-out confusion matrix at 0.45.** The model finds most no-shows but flags many patients who then attend. | **Baseline against final model, five folds.** Differences are small and the winner changes from fold to fold. |
| ![Coefficients](assets/03_top_coefficients.png) | ![Analytics patterns](assets/04_analytics_patterns.png) |
| **Largest coefficients.** Longer booking lead time and prior no-shows raise risk. The model reads these as associations, not causes. | **Data Analytics patterns, training sample.** No-show rates rise with lead time (30% to 68%) and with previous no-shows (47% to 65%). |

## 🧭 The Week 4 to 8 journey

```mermaid
flowchart LR
  A[Week 4<br>Problem, plan,<br>architecture] --> B[Week 5<br>Preprocessing and<br>baseline model]
  B --> C[Week 6<br>Refined model and<br>error analysis]
  C --> D[Week 7<br>Eight tests,<br>refinement, risks]
  D --> E[Week 8<br>Final model, model card,<br>ML Engineering handoff]
```

| Week | What was done | Key outcome |
|---|---|---|
| 4 | Defined the ML problem, workflow, system architecture, project plan and risk register. | A shared plan for five tracks. |
| 5 | Cleaned and explored the data, engineered features, split by patient, trained a logistic regression baseline. | The reference every later model is measured against. |
| 6 | Added three interaction features, compared models, analysed false positives and false negatives, set a provisional 0.45 threshold. | A refined 38-feature logistic regression. Gain over baseline: +0.0017 ROC-AUC, +0.0037 PR-AUC. |
| 7 | Ran eight tests (T01 to T08): fold stability, baseline comparison, error and segment analysis, feature stability, overfitting, threshold trade-off, Data Analytics cross-check. | The small gain did not hold across folds. Ablation of calendar features rejected. |
| 8 | Froze the final model, wrote the model card and risk register, handed the scoring contract to ML Engineering, prepared presentation material. | Final model package and individual video presentation. |

## 🤝 Cross-track work

| Link | What moved | Status |
|---|---|---|
| Data Analytics → Data Science | Lead-time and previous-no-show patterns. Data Science retested them after adopting the Analytics lead-time bands (0-7, 8-21, 22-40, 41-60 days). | Both directions reproduced. **Pass.** |
| Data Science → ML Engineering | Model file, 38-feature order, probability definition, threshold and a one-row reference test (`HC_W8_TEST_001`, expected probability 0.4951596731, tolerance 1e-6). | Handoff completed. |
| ML Engineering → Data Science | The pipeline's score for the reference test. | **Pending.** No result was returned before submission, so end-to-end reproduction is not claimed. |

## 🤖 The final model

| Item | Value |
|---|---|
| Model | `LogisticRegression` (scikit-learn), `liblinear`, L2, `C=1.0`, `class_weight="balanced"`, `random_state=42` |
| Target | Appointment outcome, positive class = No-Show |
| Output | Predicted probability of no-show |
| Rule | `risk_flag = no_show_probability >= 0.45` (provisional) |
| Features | 38, in a frozen order: patient, booking, appointment and reminder fields, plus `history_x_lead_time`, `distance_x_lead_time`, `history_interaction` |
| Intended use | Prioritising supportive reminders and reconfirmation calls |
| Not for | Denying or delaying care, automatic cancellation, penalties, clinical decisions, or claiming that a feature causes a no-show |

The full specification is in `data/healthconnect_week8_final_model_card.csv`, with the feature order in `data/healthconnect_week8_ml_feature_contract.csv`.

## 🚀 Run it

**Google Colab:** upload a notebook from `notebooks/`, upload the files it reads from `data/`, then choose *Runtime > Run all*. Run them in week order.

**On your computer:**
```bash
pip install -r ../requirements.txt
jupyter notebook "notebooks/wk8_final_model__selection,_documentation_&_presentation.ipynb"
```

**Score the reference case** (the model was saved with scikit-learn 1.6.1):
```python
import joblib, pandas as pd
model = joblib.load("models/healthconnect_week7_final_model.pkl")
x = pd.read_csv("data/healthconnect_week8_ml_reference_input.csv")
p = model.predict_proba(x)[0, 1]
print(round(p, 10), int(p >= 0.45))   # expected: 0.4951596731 1
```

`random_state=42` is used throughout. Do not change the column order: the model expects the 38 features exactly as listed in the feature contract.

## 📁 Files

| Path | Contents |
|---|---|
| `notebooks/wk5_…`, `wk6_…`, `wk7_…`, `wk8_…` | One notebook per week, Week 5 baseline to Week 8 final package |
| `data/HealthConnect_Appointment_Data.csv` | Original 5,000-row dataset. Never overwritten. |
| `data/X_*`, `y_*` | Processed train and test matrices for Weeks 5 to 7 |
| `data/healthconnect_week7_*.csv` | Cross-validation, ablation, hold-out metrics and cross-track retests |
| `data/healthconnect_week8_*.csv` | Model card, feature contract, metadata, risk register, integration record, readiness checklist, reference test |
| `models/` | Baseline, Week 6 and final model files (`healthconnect_week7_final_model.pkl` is the final one) |
| `reports/` | Weeks 4 to 8 reports, project summaries, risk registers and the Week 8 package |
| `reports/…Week8_…Final_Model_Data_Science_Package (2).pdf` | Final model and Data Science package |
| `reports/wk8_…Individual-Video-Presentation.pdf` | Presentation material |
| `diagrams/` | ML system architecture and workflow design |
| `assets/` | Charts and logo used in this README |

## 📚 Data source and limits

The data is the approved AnalystLab Africa HealthConnect dataset (`HealthConnect_Appointment_Data.csv`) with its data dictionary. It is a training dataset for a fictional clinic.

## ⚠️ Limits

- **Moderate discrimination.** ROC-AUC is 0.689. The model orders risk usefully but is not accurate at the individual level.
- **Not clearly better than the baseline.** The final model is kept for its transparency and probability output, not for a reliable accuracy gain.
- **Error trade-off.** At 0.45, 225 attending patients are flagged and 136 no-shows are missed on the hold-out set. Error rates differ across appointment segments.
- **The threshold is provisional.** It needs agreement on outreach capacity and on the cost of missing a no-show against a needless contact.
- **Validation gaps.** Patient-grouped cross-validation was not possible in Week 7 because `patient_id` was not in the processed matrices. Preprocessing was not repeated inside each fold.
- **The engineering check is open.** ML Engineering did not return the `HC_W8_TEST_001` result, so reproduction in the pipeline is unconfirmed.
- **Traceability.** Linking predictions back to appointment IDs needs work before any live use.
- **Associations, not causes.** Lead time and prior no-shows are linked to missed appointments. That does not show they cause them.
- **Drift.** Booking behaviour changes over time, so a live model would need monitoring.
- This is a training project. It is not a validated clinical or operational system.

## 🛠 Tech stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0?style=flat-square)
![Google Colab](https://img.shields.io/badge/Google%20Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=white)

## 📖 References

- AnalystLab Africa. (2026). *Week 8: HealthConnect final integration, presentation and project showcase* [Assignment brief].
- Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research, 12*, 2825–2830.
- Tabassi, E. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). National Institute of Standards and Technology.

The full reference lists are in the reports.

## 👤 Author

**Ogheneughwe Godwin AKISE**, Data Science Intern, AnalystLab Africa

[LinkedIn](https://www.linkedin.com/in/ogheneughwe-akise) · [GitHub](https://github.com/Ogheneughwe) · [X](https://x.com/ogheneughwe)

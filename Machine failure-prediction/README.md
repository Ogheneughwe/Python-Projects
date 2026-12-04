<div align="center">

<img src="assets/amdor_logo.png" alt="AMDOR Analytics" width="230">

# Machine Failure Prediction for Proactive Maintenance

### Ranking operating records by failure risk so the maintenance team knows what to inspect first

<br>

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-compared-EC4E20?style=for-the-badge)
![Google Colab](https://img.shields.io/badge/Google%20Colab-Run%20all-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Report](https://img.shields.io/badge/Report-19%20pages-63A537?style=for-the-badge)
![Slides](https://img.shields.io/badge/Slides-11-D9730F?style=for-the-badge)

**Data quality &nbsp;·&nbsp; Leakage control &nbsp;·&nbsp; Physical features &nbsp;·&nbsp; Model comparison &nbsp;·&nbsp; Cost-based threshold &nbsp;·&nbsp; Error analysis &nbsp;·&nbsp; Inspection plan**

<sub>

[**Question**](#-the-maintenance-question) &nbsp;•&nbsp; [**Results**](#-six-questions-six-answers) &nbsp;•&nbsp; [**Plan**](#-recommendations) &nbsp;•&nbsp; [**Charts**](#-the-evidence) &nbsp;•&nbsp; [**Method**](#-method) &nbsp;•&nbsp; [**Model**](#-the-model) &nbsp;•&nbsp; [**Run it**](#-run-it)

</sub>

**AMDOR Analytics Intermediate Data Science Internship 2026 &nbsp;·&nbsp; Programme 02, Manufacturing &nbsp;·&nbsp; Week 1 project**

</div>

<br>

## 🎯 The maintenance question

Unexpected machine failures stop production, raise maintenance costs and delay customer orders. The maintenance team can only inspect a small share of operations each day, so the question is where to spend that attention:

<table>
<tr>
<td>

**Do the sensor readings carry enough warning signal to rank operating records by failure risk, so technicians inspect the riskiest first?**

</td>
</tr>
</table>

The project answers this on **the 10,000 records of the AI4I 2020 dataset** with one reproducible notebook: **data audit → leakage control → physical features → model comparison on cross-validation → cost-based alert threshold → single test → error analysis → inspection plan.**

> [!NOTE]
> The five failure-mode flags (TWF, HDF, PWF, OSF, RNF) make up the target, so they would give the answer away. They are excluded from the inputs, an `assert` stops the code if one gets in, and they are used only to explain the errors.

<br>

## ❓ Six questions, six answers

| | Question | Answer | |
|:---:|---|---|:---:|
| **Q1** | **What is in the data?** | **10,000 records, 339 failures (3.39 %)**, about 1 in 30. No missing value, duplicate or impossible reading. **27 records** where the label and the failure modes disagree, kept and documented. | <sub>Fig. 1</sub> |
| **Q2** | **How do failures differ?** | They sit at **both ends of the speed–torque curve**. Median torque 53.7 vs 39.9 Nm; median tool wear 165 vs 107 min; Type L fails most (3.92 %). | <sub>Fig. 2</sub> |
| **Q3** | **Are the records in time order?** | Yes. Tool wear rises 2, 3 or 5 min per product (L, M, H) and resets **119 times**: **120 tools used one after another**. | <sub>Fig. 3</sub> |
| **Q4** | **Which model, and how good?** | **Random forest** with three physical features: CV PR-AUC **0.897** vs 0.441 for the baseline. On 2,000 unseen records: **58 of 68 failures caught, 11 false alarms** at the cost-based threshold 0.49. | <sub>Fig. 4–5</sub> |
| **Q5** | **Where does it fail?** | **Heat 29/29, overstrain 16/16, power 13/13**, but **tool wear only 2/10**. Trained on earlier rows and tested on later ones, recall falls from 85.3 % to **71.8 %**. | <sub>Fig. 6</sub> |
| **Q6** | **How should the plant use it?** | As a daily inspection list: the **top 50 records (2.5 %) catch 71 %** of failures, the top 68 catch 85 %. | <sub>Fig. 7</sub> |

<table>
<tr>
<td width="50%" valign="top">

### 💰 Cost, not accuracy
A model that never predicts failure scores **96.6 % accuracy** and catches nothing. Under an assumed 10:1 cost of a missed failure to a false alarm, the final model costs **111 units** against 459 for the baseline and 680 for doing nothing.

</td>
<td width="50%" valign="top">

### 🔧 Know the blind spot
Tool-wear failures happen at about 198–235 minutes of wear, where many healthy tools also sit. The model cannot single them out, so a **tool-life rule** should run alongside it.

</td>
</tr>
</table>

<br>

## 🧰 Recommendations

| | Action | Evidence |
|:---:|---|---|
| **1** | 🔍 **Inspect the riskiest records each day, sized to capacity** | Top 50 records catch 71 % of failures, top 68 catch 85 %; returns flatten after about 70. Ranked list: [`outputs/risk_scores_test.csv`](outputs/risk_scores_test.csv). |
| **2** | 🚨 **Alert at a risk score of 0.49** | Minimises cost on training folds when a missed failure costs ten false alarms. The curve is flat between 0.4 and 0.6, so the choice is not fragile. |
| **3** | 🛠 **Keep a tool-life rule** | Inspect or replace tools past about 200 minutes, because the model catches only 2 of 10 tool-wear failures. |
| **4** | 💷 **Replace the assumed costs with plant costs** | The 10:1 ratio sets the threshold; re-run that step when real costs are known. |
| **5** | ⏱ **Make the time-ordered split the main evaluation** | The records are a sequence; the time-ordered recall (71.8 %) is the more realistic figure. |
| **6** | 📡 **Collect machine ID, timestamps, vibration and maintenance logs** | They would allow machine histories, rolling features and early-warning lead times. |

<br>

## 📈 The evidence

<p align="center"><img src="outputs/figures/13_capacity_curve.png" alt="Failures caught for each inspection budget" width="70%"><br><b>Fig. 7 · The capture curve</b> · <sub>the riskiest 2.5 % of records hold 71 % of failures</sub></p>

<table>
<tr>
<td width="50%" align="center"><img src="outputs/figures/01_class_balance_and_modes.png" alt="Target balance and failure modes"><br><b>Fig. 1 · Target and failure modes</b><br><sub>3.4 % failures; modes used for analysis only</sub></td>
<td width="50%" align="center"><img src="outputs/figures/03_torque_vs_speed.png" alt="Torque against rotational speed"><br><b>Fig. 2 · Failures at the extremes</b><br><sub>both ends of the speed–torque curve</sub></td>
</tr>
<tr>
<td align="center"><img src="outputs/figures/05_udi_order.png" alt="Readings along the row order"><br><b>Fig. 3 · The records are a sequence</b><br><sub>air temperature and failure rate along UDI</sub></td>
<td align="center"><img src="outputs/figures/07_cv_model_comparison.png" alt="Model comparison on cross-validation"><br><b>Fig. 4 · Model comparison</b><br><sub>PR-AUC on 5-fold cross-validation</sub></td>
</tr>
<tr>
<td align="center"><img src="outputs/figures/09_confusion_matrices.png" alt="Confusion matrices on the test set"><br><b>Fig. 5 · Test results</b><br><sub>baseline vs final model, used once</sub></td>
<td align="center"><img src="outputs/figures/11_permutation_importance.png" alt="Permutation importance"><br><b>Fig. 6 · What drives the scores</b><br><sub>torque, speed, air temperature, tool wear</sub></td>
</tr>
</table>

<sub>All 13 figures are in [`outputs/figures/`](outputs/figures), in AMDOR colours: grey = no failure, orange = failure, green = model results.</sub>

<br>

## 📄 The report and the presentation

| | File |
|---|---|
| 📘 **Report** (19 pages: abstract, literature, data, methodology with equations, results with 95 % confidence intervals, discussion, limitations, APA references) | [`report/Machine_Failure_Prediction_Report.pdf`](report/Machine_Failure_Prediction_Report.pdf) · [Word version](report/Machine_Failure_Prediction_Report.docx) |
| 📝 **Project summary** (3 pages, with APA references) | [`report/Machine_Failure_Prediction_Project_Summary.pdf`](report/Machine_Failure_Prediction_Project_Summary.pdf) · [Word version](report/Machine_Failure_Prediction_Project_Summary.docx) |
| 🖥 **Friday presentation** (11 slides with speaker notes) | [`presentation/AMDOR_Machine_Failure_Presentation.pptx`](presentation/AMDOR_Machine_Failure_Presentation.pptx) |
| 🧾 **Model card** (intended use, assumptions, risks) | [`MODEL_CARD.md`](MODEL_CARD.md) |

<br>

## 🧪 Method

```mermaid
flowchart LR
    A[(ai4i2020.csv<br/>10,000 records)] --> B[Data audit<br/>labels and modes]
    B --> C[Leakage control<br/>modes and IDs out]
    C --> D[Physical features<br/>temp gap, power, strain]
    D --> E[Stratified split 80/20<br/>test locked away]
    E --> F[5-fold CV<br/>baselines, LR, RF, XGBoost]
    F --> G[Cost-based threshold<br/>on out-of-fold scores]
    G --> H[Single test<br/>+ error analysis]
    E --> T[Time-ordered check<br/>earlier rows train, later test]
    H --> I{{Inspection plan<br/>58 of 68 failures caught}}
```

<details>
<summary><b>🧹 Data quality: what was checked and found</b> <sub>(click to expand)</sub></summary>
<br>

| Check | Result |
|---|---|
| Missing values, duplicate rows | 0, 0 |
| Impossible readings (temperatures out of range, speed or torque ≤ 0, negative wear, process colder than air) | 0 |
| Product ID | 10,000 distinct values: identifies a record, not a machine |
| Failures | 339 of 10,000 (3.39 %) |
| Failures with no failure mode flagged | 9, kept and documented |
| Random failures (RNF) labelled as non-failure | 18 of 19, kept and documented |
| Failures with two or more modes | 24 |
| Fields the brief expected but the data lacks | machine ID, timestamp, vibration, maintenance history |

No record was excluded.

</details>

<details>
<summary><b>🔒 Validation design: how leakage is avoided</b> <sub>(click to expand)</sub></summary>
<br>

- **Failure-mode flags and identifiers never enter the inputs**, enforced by an `assert`.
- **Scaling and encoding sit inside scikit-learn pipelines**, fitted on training folds only.
- **Stratified 80/20 split** (8,000 / 2,000 records; 271 / 68 failures), seed 42. The test set is used **once**.
- **5-fold stratified cross-validation on the training set** picks the model, its settings and the alert threshold (on out-of-fold predictions).
- **Time-ordered check:** because the rows are a sequence, the final model is also trained on the first 80 % of rows and tested on the last 20 % (39 failures).
- **Accuracy is not used to choose models.**

</details>

<details>
<summary><b>📐 Models and scores</b> <sub>(click to expand)</sub></summary>
<br>

Cross-validation on the training set (recall and precision at 0.5):

| Model | CV PR-AUC | ROC-AUC | Recall | Precision |
|---|:---:|:---:|:---:|:---:|
| Always "no failure" | 0.034 | 0.500 | 0.000 | 0.000 |
| Logistic regression, raw (baseline) | 0.441 | 0.897 | 0.804 | 0.137 |
| Logistic regression + features | 0.459 | 0.923 | 0.841 | 0.162 |
| **Random forest + features** | **0.890** | 0.979 | 0.834 | 0.847 |
| XGBoost + features | 0.863 | 0.980 | 0.838 | 0.734 |

Test set (2,000 records, 68 failures, used once):

| Model | Caught | Missed | False alarms | Recall | Precision | Cost |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Flag nothing | 0 | 68 | 0 | 0.000 | 0.000 | 680 |
| Logistic regression, raw (0.5) | 56 | 12 | 339 | 0.824 | 0.142 | 459 |
| **Random forest, tuned (0.49)** | **58** | **10** | **11** | **0.853** | **0.841** | **111** |

Time-ordered check (last 20 % of rows, 39 failures): 28 caught, 11 missed, 11 false alarms; recall and precision 0.718, PR-AUC 0.785.

</details>

<br>

## 🤖 The model

| Field | Value |
|---|---|
| **Model** | Random forest, 300 trees, `max_features=0.5`, `min_samples_leaf=2`, `class_weight="balanced"`, seed 42 |
| **Inputs** | product Type, air and process temperature, rotational speed, torque, tool wear; plus temperature gap, mechanical power and strain, built inside the pipeline |
| **Output** | risk score from 0 to 1 (a ranking, not a calibrated probability); alert at **0.49** |
| **Test results** | recall 0.853 (95 % CI 0.750–0.918), precision 0.841 (0.737–0.909), F1 0.847, ROC-AUC 0.969, PR-AUC 0.873 (0.794–0.940) |
| **By failure mode** | heat 29/29, overstrain 16/16, power 13/13, tool wear 2/10, no mode 0/2 |
| **Intended use** | rank records for inspection, alongside a tool-life rule; technicians decide |
| **Out of scope** | automatic shutdown, causal claims, use on another plant without retraining |

### Scoring new records

```python
import sys, joblib, pandas as pd

sys.path.insert(0, "outputs/models")          # holds failure_features.py, which the model needs
bundle = joblib.load("outputs/models/failure_model.joblib")

new = pd.DataFrame([
    {"Type": "L", "Air temperature [K]": 298.9, "Process temperature [K]": 309.8,
     "Rotational speed [rpm]": 1287, "Torque [Nm]": 61.9, "Tool wear [min]": 216},
    {"Type": "M", "Air temperature [K]": 300.1, "Process temperature [K]": 310.0,
     "Rotational speed [rpm]": 1500, "Torque [Nm]": 40.0, "Tool wear [min]": 100},
])
risk = bundle["model"].predict_proba(new[bundle["features"]])[:, 1]
print(risk, risk >= bundle["threshold"])      # [1. 0.] [ True False]
```

Load the model with the same scikit-learn version it was saved with (1.9.1), or re-run the notebook to retrain it.

<br>

## 🚀 Run it

**☁️ Google Colab (recommended)**

1. Open [`notebooks/Machine_Failure_Prediction_Week1.ipynb`](notebooks/Machine_Failure_Prediction_Week1.ipynb) in Colab (File → Upload notebook).
2. Runtime → **Run all**. When asked, upload [`data/ai4i2020.csv`](data/ai4i2020.csv).
3. The last cell downloads `week1_outputs.zip` with every chart, table and the trained model. A full run takes about a minute; every random step uses seed 42.

**💻 Locally**

```bash
git clone https://github.com/Ogheneughwe/Python-Projects.git
cd "Python-Projects/Machine failure-prediction"
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute --inplace notebooks/Machine_Failure_Prediction_Week1.ipynb
```

Run from this folder so the notebook finds `data/` and writes to `outputs/`.

<details>
<summary><b>📁 Folder structure</b> <sub>(click to expand)</sub></summary>
<br>

```
Machine failure-prediction/
├── notebooks/Machine_Failure_Prediction_Week1.ipynb   # full analysis, executed
├── failure_features.py                                # engineered features (written by the notebook)
├── data/ai4i2020.csv                                  # AI4I 2020 dataset
├── outputs/
│   ├── figures/                                       # 13 charts
│   ├── models/failure_model.joblib                    # trained pipeline + threshold
│   ├── models/failure_features.py                     # needed to load the model
│   ├── metrics.json, confidence_intervals.csv         # headline numbers and 95 % CIs
│   ├── cv_model_comparison.csv, test_model_comparison.csv
│   ├── recall_by_failure_mode.csv, capacity_table.csv
│   ├── risk_scores_test.csv                           # ranked inspection list
│   └── permutation_importance.csv, model_feature_importance.csv, field_availability.csv
├── report/Machine_Failure_Prediction_Report.pdf (.docx), Machine_Failure_Prediction_Project_Summary.pdf (.docx)
├── presentation/AMDOR_Machine_Failure_Presentation.pptx, slide_outline.md
├── assets/amdor_logo.png
├── MODEL_CARD.md
└── requirements.txt
```

</details>

<br>

## 📚 Data source and limits

- **`data/ai4i2020.csv`**: the AI4I 2020 Predictive Maintenance Dataset ([Matzka, 2020](https://doi.org/10.1109/AI4I49448.2020.00023); [UCI repository](https://doi.org/10.24432/C5HS5C)), 10,000 records, 14 columns, 339 failures.

> [!IMPORTANT]
> The data are **synthetic**, with rule-based failures, so the scores are an upper bound for plant data · the main evaluation uses a **random split**, and the time-ordered check gives lower recall (71.8 %) · **no machine ID, timestamp, vibration or maintenance log**, so the model scores the current record and gives no warning horizon · only **68 test failures** (39 in the time-ordered check) · scores are **rankings, not probabilities** · the **10:1 cost ratio is an assumption** · feature importance shows what the model relies on, **not physical causes**.

The model ranks records for inspection and supports the maintenance team. It does not control equipment, does not prove causes and does not catch every failure.

<br>

## 🛠 Tech stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-EC4E20?style=flat-square)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0?style=flat-square)
![Google Colab](https://img.shields.io/badge/Google%20Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=white)

</div>

<br>

## 👤 Author

**Ogheneughwe Godwin AKISE**<br>
Data Science Intern, AMDOR Analytics · Intermediate Data Science Internship, Programme 02 (Manufacturing)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Ogheneughwe%20Akise-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ogheneughwe-akise)
[![GitHub](https://img.shields.io/badge/GitHub-Ogheneughwe-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/Ogheneughwe)

<div align="center">

<sub>Data under the terms of their original source (UCI Machine Learning Repository).</sub>

</div>

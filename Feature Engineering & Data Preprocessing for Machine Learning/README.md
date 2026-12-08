<div align="center">

<img src="assets/analystlab_logo.png" alt="AnalystLab Africa" width="200">

# Heart Disease Data Preparation for Machine Learning

### Turning a raw patient dataset into a clean, encoded, scaled table that a model can learn from

<br>

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-preprocessing-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google%20Colab-Notebook-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Week](https://img.shields.io/badge/Week-2-63A537?style=for-the-badge)

**Data cleaning &nbsp;·&nbsp; Feature engineering &nbsp;·&nbsp; Outliers &nbsp;·&nbsp; Encoding &nbsp;·&nbsp; Scaling &nbsp;·&nbsp; Feature selection**

<sub>

[**Question**](#-the-question) &nbsp;•&nbsp; [**Results**](#-key-results) &nbsp;•&nbsp; [**Method**](#-method) &nbsp;•&nbsp; [**Run it**](#-run-it) &nbsp;•&nbsp; [**Files**](#-files) &nbsp;•&nbsp; [**Limits**](#-limits)</sub>

**AnalystLab Africa Data Science Internship Programme &nbsp;·&nbsp; Week 2 project**

</div>

<br>

## 🎯 The question

<table>
<tr>
<td>

**Can the heart disease dataset be cleaned and transformed so that it is ready for predictive modelling, without hiding bad values or distorting the data?**

</td>
</tr>
</table>

The target is `HeartDisease`. The predictors are demographic, symptom and clinical measurements: `Age`, `Sex`, `ChestPainType`, `RestingBP`, `Cholesterol`, `FastingBS`, `RestingECG`, `MaxHR`, `ExerciseAngina`, `Oldpeak` and `ST_Slope`.

## 📊 Key results

| Step | What was found or done |
|---|---|
| Dataset | 918 patients and 12 columns. 508 have heart disease and 410 do not. |
| Duplicates | None. |
| Invalid cholesterol | **172** records had `Cholesterol = 0`. They were set to missing and filled with the median of the valid values (**237.0**). |
| Invalid blood pressure | **1** record had `RestingBP = 0`. It was filled with the median of the valid values (**130.0**). |
| New features | `Age_Group` (Young 0-44, Middle-Aged 45-59, Elderly 60+) and `BP_Category` (Normal 0-119, Elevated 120-138, Hypertension 139+). The bands are project-defined, not clinical diagnoses. |
| Outliers | Checked with boxplots and the IQR rule for `MaxHR` and `Oldpeak`. Extreme values were **capped, not deleted**. |
| Encoding | One-hot encoding for the nominal variables, so no false order is implied. |
| Scaling | `StandardScaler`, applied after outlier treatment. |
| Output | A machine-learning-ready dataset, `Machine Learning Ready Dataset.csv`. |

## 🧪 Method

```mermaid
flowchart LR
  A[Load and<br>inspect] --> B[Check quality<br>missing, invalid,<br>duplicates]
  B --> C[Clean invalid<br>values]
  C --> D[Engineer<br>features]
  D --> E[Treat<br>outliers]
  E --> F[One-hot<br>encode]
  F --> G[Scale]
  G --> H[Select<br>features]
  H --> I[ML-ready<br>dataset]
```

- **Order matters.** Outliers are treated before scaling, so the IQR bounds stay in the original units.
- **`FastingBS` is binary,** so continuous IQR rules were not applied to it.
- **Outlier bounds:** lower = Q1 − 1.5 × IQR, upper = Q3 + 1.5 × IQR.
- **Correlation is read as association,** not cause. Feature selection flags useful, redundant and weak predictors before modelling.

## 🚀 Run it

**Google Colab:** upload `notebooks/Heart_Disease_Prediction_Updated.ipynb`, upload `data/heart.csv`, then choose *Runtime > Run all*.

**On your computer:**
```bash
pip install -r requirements.txt
jupyter notebook notebooks/Heart_Disease_Prediction_Updated.ipynb
```

## 📁 Files

| Path | Contents |
|---|---|
| `notebooks/Heart_Disease_Prediction_Updated.ipynb` | Full preprocessing workflow |
| `data/heart.csv` | Original dataset |
| `data/cleaned_heart_disease_data.csv` | After cleaning |
| `data/Machine Learning Ready Dataset.csv` | Final encoded and scaled table |
| `reports/AnalystLab_Africa_Week2_Business_Understanding_Report.pdf` | Business problem |
| `reports/AnalystLab_Africa_Week2_Data_Preprocessing_Report.pdf` | Preprocessing decisions and evidence |

## ⚠️ Limits

- Median filling of zeros is a simple choice. Other methods could give slightly different values.
- Age and blood-pressure bands follow project-defined cut-offs.
- This is a training project. Any later model would not be a validated clinical tool and would need clinical review.

## 🔭 Next step

Week 3 builds on this table with statistical validation and feature evaluation: [`03-Advanced Data Analysis, Statistical Validation & Feature Engineering`](../03-Advanced%20Data%20Analysis,%20Statistical%20Validation%20%26%20Feature%20Engineering).

## 🛠 Tech stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0?style=flat-square)
![Google Colab](https://img.shields.io/badge/Google%20Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=white)

## 📖 References

- AnalystLab Africa. (2026). *Data Science Internship Programme: Week 2, Feature Engineering and Data Preprocessing for Machine Learning* [Assignment brief].
- scikit-learn developers. (2026). [Imputation of missing values](https://scikit-learn.org/stable/modules/impute.html), [OneHotEncoder](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html) and [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html).
- World Health Organization. (2025). [Cardiovascular diseases (CVDs)](https://www.who.int/news-room/fact-sheets/detail/cardiovascular-diseases-(cvds)).

## 👤 Author

**Ogheneughwe Godwin AKISE**, Data Science Intern, AnalystLab Africa

[LinkedIn](https://www.linkedin.com/in/ogheneughwe-akise) · [GitHub](https://github.com/Ogheneughwe) · [X](https://x.com/ogheneughwe)

<div align="center">

<img src="assets/analystlab_logo.png" alt="AnalystLab Africa" width="200">

# Heart Disease: Statistical Validation and Feature Engineering

### Testing which patient measurements really separate heart disease from no heart disease, before modelling

<br>

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-statistical%20tests-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-features-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google%20Colab-Notebook-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Week](https://img.shields.io/badge/Week-3-63A537?style=for-the-badge)

**Exploratory analysis &nbsp;·&nbsp; Hypothesis tests &nbsp;·&nbsp; Correlation &nbsp;·&nbsp; Feature engineering &nbsp;·&nbsp; Feature evaluation**

<sub>

[**Question**](#-the-question) &nbsp;•&nbsp; [**Results**](#-key-results) &nbsp;•&nbsp; [**Charts**](#-the-evidence) &nbsp;•&nbsp; [**Workflow**](#-workflow) &nbsp;•&nbsp; [**Run it**](#-run-it) &nbsp;•&nbsp; [**Limits**](#-limits)</sub>

**AnalystLab Africa Data Science Internship Programme &nbsp;·&nbsp; Week 3 project**

</div>

<br>

## 🎯 The question

<table>
<tr>
<td>

**Which patient measurements are statistically linked to heart disease, and which engineered features should go into a predictive model?**

</td>
</tr>
</table>

The data is the cleaned heart disease dataset from Week 2: 918 patients. The aim is a final modelling dataset that supports a model for identifying people at risk, so that follow-up can start earlier.

## 📊 Key results

Every test below gave **p < 0.001**.

| Variable | Test | What it shows |
|---|---|---|
| Age | Mann-Whitney U | Patients with heart disease are older. |
| Maximum heart rate | Mann-Whitney U | Patients with heart disease reach a lower maximum heart rate. |
| Oldpeak (ST depression) | Mann-Whitney U | Higher in patients with heart disease, with more spread. |
| ST slope | Chi-square | Flat and downsloping patterns are more common with heart disease. |
| Exercise angina | Chi-square | Angina during exercise goes with heart disease. |
| Chest pain type | Chi-square | The asymptomatic type shows a very high rate of heart disease. |
| Numerical variables together | Spearman correlation | Mostly weak links. The strongest is Age and MaxHR (r = −0.365), so no serious multicollinearity. |

**Takeaway.** Age, MaxHR, Oldpeak, ST slope, exercise angina and chest pain type are the strongest candidates. They should be used together, since no single indicator is enough. These are statistical associations, not causes.

## 📈 The evidence

| | |
|---|---|
| <img width="508" alt="Age distribution by heart disease status" src="https://github.com/user-attachments/assets/fbbbcb3b-ca30-4b9c-a6f1-b4a650890ed9" /> | <img width="523" alt="MaxHR by heart disease status" src="https://github.com/user-attachments/assets/39537efe-c867-4aca-86ef-61f9766fecb2" /> |
| **Age by heart disease status.** | **Maximum heart rate by heart disease status.** |
| <img width="511" alt="Oldpeak by heart disease status" src="https://github.com/user-attachments/assets/9755589f-1005-4e4b-8ffc-182f634ca0c8" /> | <img width="556" alt="Heart rate to age ratio" src="https://github.com/user-attachments/assets/c97968ab-0b20-454d-8917-fb63aa765161" /> |
| **Oldpeak by heart disease status.** | **Heart-rate-to-age ratio, an engineered feature.** |

More charts are in the notebook, including resting blood pressure, cholesterol, the ST exercise risk feature, the final modelling dataset and the feature evaluation table.

## 🧭 Workflow

<img width="900" alt="Workflow diagram" src="https://github.com/user-attachments/assets/23c51c42-3ad9-40db-85c7-e78c9074dfd1" />

## 🚀 Run it

**Google Colab:** upload `notebooks/Advanced_Data_Analysis,_Statistical_Validation_&_Feature_Engineering.ipynb` and the CSV from `data/`, then choose *Runtime > Run all*. The notebook reads its file from `/content/sample_data/`, so change that path if you store the file elsewhere.

**On your computer:**
```bash
pip install -r requirements.txt
jupyter notebook "notebooks/Advanced_Data_Analysis,_Statistical_Validation_&_Feature_Engineering.ipynb"
```

## 📁 Files

| Path | Contents |
|---|---|
| `notebooks/Advanced_Data_Analysis,_Statistical_Validation_&_Feature_Engineering.ipynb` | Analysis, tests and feature engineering |
| `data/Final_modelling_heart_disease_dataset_week3.csv` | Final modelling dataset |
| `data_dictionary.md` | Every feature in the final dataset |
| `feature_engineering_documentation.md` | How each engineered feature was built |
| `reports/…Week3_Statistical_Analysis_Summary.pdf` | The tests and what they mean |
| `reports/…Week3_Business_Insights_and_Recommendation_Report.pdf` | Insights and recommendations |
| `reports/…Week3_Feature_Evaluation_and_Selection_Summary_Report.pdf` | Which features to keep |
| `reports/…Week3_Project_Continuity_Summary.pdf` | Link from Week 2 to Week 3 |

## ⚠️ Limits

- **Sample size:** 918 patients is enough for initial analysis, but a larger and more varied sample would be more reliable.
- **Source and bias:** the origin of the data is not fully described. It may mainly include people who sought care, and so under-represent undiagnosed cases.
- **Cleaning:** the raw data may have been imputed or had rows removed before it reached this project.
- **Missing factors:** family history, genetics, lifestyle and other conditions are not in the data.
- **Snapshot:** each patient appears once, so progression over time cannot be studied.
- **Thresholds:** `Age_Group` and `BP_Category` use standard cut-offs. Other cut-offs could change the picture.
- **Measurement noise:** clinical readings and reported symptoms vary from person to person.
- This is a training project, not a validated clinical tool.

## 🔭 Next steps

1. Split into training, validation and test sets.
2. Train candidate models such as logistic regression, decision trees, random forests and gradient boosting.
3. Tune hyperparameters on the validation set.
4. Evaluate once on the test set with accuracy, precision, recall, F1 and ROC-AUC.
5. Check feature importance against these findings.
6. Explain model predictions in terms a clinician can use.

The same approach, applied to appointment data, is in [`04-Healthconnect-no-show-prediction`](../04-Healthconnect-no-show-prediction).

## 🛠 Tech stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0?style=flat-square)
![Google Colab](https://img.shields.io/badge/Google%20Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=white)

## 👤 Author

**Ogheneughwe Godwin AKISE**, Data Science Intern, AnalystLab Africa

[LinkedIn](https://www.linkedin.com/in/ogheneughwe-akise) · [GitHub](https://github.com/Ogheneughwe) · [X](https://x.com/ogheneughwe)

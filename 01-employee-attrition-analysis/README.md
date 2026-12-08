<div align="center">

<img src="assets/analystlab_logo.png" alt="AnalystLab Africa" width="200">

# Employee Attrition Analysis

### Understanding who leaves, and which workforce factors go with it, before any model is built

<br>

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-EDA-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google%20Colab-Notebooks-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Week](https://img.shields.io/badge/Week-1-63A537?style=for-the-badge)

**Data inspection &nbsp;·&nbsp; Cleaning &nbsp;·&nbsp; Exploratory analysis &nbsp;·&nbsp; Business insights**

<sub>

[**Question**](#-the-business-question) &nbsp;•&nbsp; [**Results**](#-key-results) &nbsp;•&nbsp; [**Method**](#-method) &nbsp;•&nbsp; [**Run it**](#-run-it) &nbsp;•&nbsp; [**Files**](#-files) &nbsp;•&nbsp; [**Limits**](#-limits)</sub>

**AnalystLab Africa Data Science Internship Programme &nbsp;·&nbsp; Week 1 project**

</div>

<br>

## 🎯 The business question

ABC Manufacturing Ltd wants to understand employee attrition before it invests in predictive models.

<table>
<tr>
<td>

**What does the workforce look like, which groups leave most, and which variables should a future attrition model use?**

</td>
</tr>
</table>

## 📊 Key results

The data is the IBM HR Analytics Employee Attrition and Performance dataset: 1,470 employees and 35 columns, with no missing values and no duplicate rows.

| Question | Answer |
|---|---|
| How many employees left? | 237 of 1,470 (**16.1%**). The target is imbalanced, 1,233 stayed and 237 left. |
| Does overtime matter? | Yes. **30.5%** of employees who work overtime left, against **10.4%** of those who do not. |
| Which departments lose most? | Sales 20.6%, Human Resources 19.0%, Research & Development 13.8%. |
| Which roles lose most? | Sales Representative **39.8%**, Laboratory Technician 23.9%, Human Resources 23.1%. |
| Does age matter? | Employees who left are younger, with a lower mean and median age. |
| Does pay matter? | Employees on lower monthly income left more often. |
| Which variables go with attrition? | Negatively: total working years, job level, monthly income, age, years in current role, years with current manager, stock option level, years at company, job involvement, and job and environment satisfaction. Positively: distance from home. |

**Takeaway.** Attrition is concentrated in younger, lower-paid employees, in overtime and in a few roles. These are patterns to investigate, not proven causes. The 16% attrition rate means a future model must handle class imbalance.

## 🧪 Method

```mermaid
flowchart LR
  A[Understand the<br>business problem] --> B[Inspect the data<br>shape, types, quality]
  B --> C[Clean and group<br>Age_Group, Education_Group]
  C --> D[Univariate and<br>bivariate EDA]
  D --> E[Correlation<br>analysis]
  E --> F[Business insights<br>and next steps]
```

- **Quality checks:** missing values, duplicates, constant columns (`EmployeeCount`, `Over18`, `StandardHours`) and the identifier `EmployeeNumber`.
- **Grouped features:** `Age_Group`, `Education_Group` and grouped satisfaction and involvement scores, to make charts easier to read.
- **Charts:** bar charts, histograms, boxplots, a pie chart and an annotated correlation heatmap.
- **Correlation:** `Attrition` was encoded as 1 for Yes and 0 for No, and constant and non-numeric columns were dropped before the matrix was built.

## 🚀 Run it

**Google Colab:** upload a notebook from `notebooks/`, upload the CSV from `data/`, then choose *Runtime > Run all*. Run `01` before `02`.

**On your computer:**
```bash
pip install -r requirements.txt
jupyter notebook notebooks/02_Employee_Attrition_exploratory_data_analysis.ipynb
```

## 📁 Files

| Path | Contents |
|---|---|
| `notebooks/01_Employee_Attrition_data_cleaning.ipynb` | Inspection and cleaning |
| `notebooks/02_Employee_Attrition_exploratory_data_analysis.ipynb` | EDA, charts and correlation analysis |
| `data/WA_Fn-UseC_-HR-Employee-Attrition.csv` | Original dataset |
| `reports/AnalystLab_Africa_Business_Understanding_Report.pdf` | Business problem and questions |
| `reports/AnalystLab_Africa_Dataset_Inspection_Report.pdf` | Data inspection findings |
| `reports/AnalystLab_Africa_Employee_Attrition_Reflection_Report (1).pdf` | Reflection on steps and challenges |
| `reports/Employee-Attrition-Analysis.pptx` | Presentation |

## 📚 Data source

IBM HR Analytics Employee Attrition and Performance dataset: [kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)

## ⚠️ Limits

- The dataset is a published training dataset, not real ABC Manufacturing data.
- Attrition is 16.1% of employees, so accuracy alone would be a poor measure in any later model.
- Correlations and group rates are associations. They do not show why people leave.
- This is exploratory work. No predictive model was built.

## 🔭 Next steps

Feature engineering, statistical testing, encoding of categorical variables, feature selection and a classification model for attrition. The next project, Heart Disease Prediction, builds that workflow on a different dataset.

## 🛠 Tech stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0?style=flat-square)
![Google Colab](https://img.shields.io/badge/Google%20Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=white)

## 👤 Author

**Ogheneughwe Godwin AKISE**, Data Science Intern, AnalystLab Africa

[LinkedIn](https://www.linkedin.com/in/ogheneughwe-akise) · [GitHub](https://github.com/Ogheneughwe) · [X](https://x.com/ogheneughwe)

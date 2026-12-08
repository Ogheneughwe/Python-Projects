<div align="center">

<img src="assets/amdor_logo.png" alt="AMDOR Analytics" width="230">

# GiftHub: Customer Segmentation for an Online Retailer

### Grouping 4,338 customers by how recently, how often and how much they buy, so marketing can stop treating everyone the same

![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-K--Means%20%26%20Ward-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google%20Colab-Run%20all-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Clustering](https://img.shields.io/badge/Method-Clustering%20%2B%20RFM-63A537?style=for-the-badge)

**AMDOR Analytics Data Science Capstone &nbsp;·&nbsp; Project 3 &nbsp;·&nbsp; Submitted 26 October 2026**

[**Question**](#the-question) &nbsp;•&nbsp; [**Key results**](#key-results) &nbsp;•&nbsp; [**Evidence**](#the-evidence) &nbsp;•&nbsp; [**Segments**](#the-four-segments) &nbsp;•&nbsp; [**Method**](#method) &nbsp;•&nbsp; [**Limits**](#limits)

</div>

## The question

GiftHub sells gift items online to customers in several countries. Some buy often, some spend a lot, some buy once and disappear. Marketing currently sends similar offers to all of them.

**Can customer behaviour be grouped into a small number of segments that marketing can act on?**

## Key results

| Question | Answer |
|---|---|
| What data? | UCI Online Retail dataset: 541,909 invoice lines from a UK retailer, December 2010 to December 2011. |
| What was modelled? | **4,338 identifiable customers**, each described by Recency, Frequency, Monetary value and Cancellations. |
| What was removed? | Rows with no customer ID (24.9% of rows, 18.0% of gross revenue, £1.76M), zero or negative quantities (1,336), zero or negative prices (2,517) and duplicates (5,268 found in the audit). Cancelled invoices (3,836) were kept as a separate feature. |
| How many segments? | **Four**, using K-Means. |
| How good is the grouping? | Silhouette **0.3166** for K-Means against 0.2849 for hierarchical (Ward) clustering. Moderate separation. |
| Is it stable? | Yes. Across five random starts the Adjusted Rand Index averaged **0.9807**. |
| Who matters most? | **449 Champions (10.35%)** average £11,125 each, about 17 orders and bought within the last 13 days. |
| Who needs attention? | **779 High-Value at Risk customers (17.96%)** spend well but have gone quiet for about two months and cancel more often. |
| Biggest group | **1,979 Hibernating customers (45.62%)**: about 1.4 orders and £384 each, last seen over five months ago. |

## The evidence

**Customer behaviour is highly skewed.** Median spend is £668.56 but the mean is £2,048.22. The top 9.79% of customers (spend over £3,691) account for a very large share of value, and one customer placed 210 orders. Log transforms were applied before clustering so these buyers shape the segments without dominating them. Frequency and spend rank together strongly (Spearman 0.81).

<div align="center">
<img src="assets/01_eda_dashboard.png" alt="Exploratory analysis dashboard of customer behaviour" width="760">
</div>

**Choosing four segments.** The silhouette score is highest at two clusters (0.4091), but two groups would only split big spenders from small ones. The elbow flattens at three to four. Four clusters (silhouette 0.3166) gave segments with different business meaning.

<div align="center">
<img src="assets/02_choosing_k.png" alt="Elbow and silhouette plots for choosing the number of clusters" width="760">
</div>

**K-Means beat hierarchical clustering.** K-Means gave more usable group sizes (10% to 46%). Hierarchical clustering put 59% of customers into one block and isolated a 4% group.

<div align="center">
<img src="assets/03_kmeans_vs_hierarchical.png" alt="K-Means versus hierarchical clustering on a PCA projection and on frequency versus spend" width="760">
</div>

## The four segments

| Segment | Customers | Recency | Orders | Spend | Cancels per order | Suggested action |
|---|---|---|---|---|---|---|
| **Champions (VIPs)** | 449 (10.35%) | 12.6 days | 17.25 | £11,125 | 0.25 | VIP loyalty programme, early access to seasonal lines, a named account contact |
| **Loyal & Active** | 1,131 (26.07%) | 28.1 days | 4.09 | £1,421 | 0.02 | Cross-sell, milestone rewards, referral codes |
| **High-Value at Risk** | 779 (17.96%) | 63.2 days | 4.38 | £1,958 | 0.38 | Win-back offers and a check on delivery and order problems |
| **Hibernating** | 1,979 (45.62%) | 159.0 days | 1.39 | £384 | 0.10 | Low-cost reactivation and a second-purchase nudge |

<div align="center">
<img src="assets/04_segment_profiles.png" alt="Average recency, frequency, spend and cancellations for each segment" width="760">
</div>

## Method

```mermaid
flowchart LR
    A[541,909 invoice lines] --> B[Audit and clean: cancellations, bad quantities and prices, missing IDs, duplicates]
    B --> C[4,338 customers: Recency, Frequency, Monetary, Cancellations]
    C --> D[EDA, outliers, Spearman correlation]
    D --> E[log1p and StandardScaler]
    E --> F[K-Means and Ward hierarchical, k = 4]
    F --> G[Silhouette, PCA view, ARI stability]
    G --> H[Segment profiles and recommendations]
```

1. **Audit and clean.** Cancelled invoices (those starting with "C") were separated from purchases. Bad quantities, prices and anonymous rows were removed.
2. **Build the customer table.** Recency is days since the last purchase at 10 December 2011. Frequency is distinct invoices, Monetary is total spend in GBP, and Cancellations is distinct cancelled invoices.
3. **Prepare features.** All four were log-transformed and standardised.
4. **Cluster and compare.** K-Means and Ward hierarchical clustering were fitted with four clusters.
5. **Validate.** Silhouette scores, a PCA view and a stability test over five random starts.
6. **Profile and name** the segments, then write actions for each.

## Run it

1. Open `GiftHub_Segmentation_Capstone_Project_3.ipynb` in Google Colab or Jupyter.
2. Download the [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail) and place it where the notebook expects it.
3. Run all cells.

## Files

| File | Purpose |
|---|---|
| `GiftHub_Segmentation_Capstone_Project_3.ipynb` | Full notebook with code, outputs and written decisions |
| `assets/` | Charts used in this README and the logo |

## Limits

- RFM is a snapshot of December 2011. It does not show how customers drift over time.
- Segments use behaviour only. Product preferences, demographics and location were not used.
- The 24% of rows with no customer ID (£1.76M of sales) cannot be segmented.
- Silhouette 0.32 means moderate, overlapping groups, so segment edges are soft.
- The high cancellation rate in the High-Value at Risk group is an association. It is a lead to investigate, not proof of delivery or product problems.
- About 91% of customers are in the United Kingdom, so the segments mainly describe UK buyers.

## References

- Chen, D. (2015). *Online Retail* [Data set]. UCI Machine Learning Repository.

## Author

**Ogheneughwe Godwin AKISE**, Data Scientist, AMDOR Analytics capstone

[LinkedIn](https://www.linkedin.com/in/ogheneughwe-akise) · [GitHub](https://github.com/Ogheneughwe) · [X](https://x.com/ogheneughwe)

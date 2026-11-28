# FMCG Consumer Behaviour, Brand Preference & Market Intelligence Study

## Project Overview
This project analyses a simulated FMCG retail dataset containing 100,000 transaction records for the year 2024. It explores sales performance, brand and category revenue, customer-related attributes, payment patterns, geographical distribution and inventory indicators.

The project combines Python-based data cleaning and exploratory data analysis with an interactive three-page Power BI dashboard.

## Objectives
- Analyse overall sales, revenue and gross margin.
- Compare category-wise and brand-wise performance.
- Examine monthly and city-wise revenue trends.
- Explore available customer age, gender and loyalty attributes.
- Compare sales across retail channels and payment modes.
- Analyse inventory levels and reorder requirements.

## Dataset
- Records: 100,000
- Original columns: 21
- Period: January–December 2024
- Cities: 8
- Product categories: 8
- Data type: Simulated retail transaction data

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Microsoft Excel
- Microsoft Power BI

## Project Workflow
1. Dataset inspection and understanding
2. Data cleaning and preprocessing using Python
3. Missing-value and duplicate analysis
4. Age-group segmentation
5. Exploratory data analysis
6. KPI creation and dashboard development in Power BI
7. Interpretation of analytical findings

## Power BI Dashboard

### 1. Sales Performance Overview
Analyses monthly revenue, category performance, brand revenue, city-wise sales, sales channels and payment modes.

### 2. Customer & Market Insights
Presents age-group distribution, gender distribution, loyalty-flag records and category distribution across age groups.

### 3. Retail & Inventory Analytics
Examines stock levels, reorder status, category-wise reorder records and average lead time.

## Key Findings
- Total revenue is approximately ₹39.34 million.
- Fruits records the highest category revenue.
- ITC records the highest brand revenue.
- Kolkata records the highest city revenue.
- August records the highest monthly revenue.
- Inventory analysis identifies records at or below their reorder thresholds.

## Limitations
- The dataset is simulated and does not represent actual consumer transactions.
- Customer age information contains substantial missing values.
- No unique customer identifier is available.
- The one-year dataset does not support multi-year trend analysis.
- Reorder-level records do not necessarily indicate confirmed stockouts.

## Repository Structure
```text
FMCG-Market-Intelligence/
├── data/
├── scripts/
├── dashboard/
├── screenshots/
├── docs/
└── README.md
```

## Conclusion
This project demonstrates the application of Python and Power BI for FMCG retail data analysis, combining data preprocessing, exploratory analysis and interactive business intelligence visualisation.

**Note:** All findings are limited to the simulated dataset used in this project.

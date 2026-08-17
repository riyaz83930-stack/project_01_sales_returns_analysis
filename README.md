# Retail Sales & Returns Analysis

> **From raw transactions to actionable business decisions — a complete end-to-end Data Analytics project focused on sales, profitability, returns, and return-related profit impact.**

---

## 1. Project Overview

This project analyses a retail transaction dataset to understand:

- Sales and order behaviour
- Product and category performance
- Profitability and margins
- Customer and regional patterns
- Return behaviour
- Return reasons
- Product-level return rates
- Refund-adjusted profit
- Return-related profit impact
- Operational improvement opportunities

The project follows a complete analytics workflow:

**Raw Data → Data Cleaning → EDA → Business Analysis → Visualization → Final Insights & Recommendations**

The objective was not only to calculate metrics, but to convert the data into **business decisions and actionable recommendations**.

---

## 2. Business Problem

A business may generate strong sales and profit while still losing a meaningful portion of its profit opportunity through product returns.

Therefore, the key questions were:

1. Which products generate the most sales and profit?
2. Which products have unusually high return rates?
3. Why are customers returning products?
4. Which return problems are potentially controllable?
5. Which products create the largest financial impact from returns?
6. Should the business prioritise return rate or financial impact?
7. Where should management focus improvement efforts first?

---

## 3. Dataset Overview

The main analysis contains:

- **3,200 orders**
- **235 returned orders**
- **20 unique products**
- Multiple product categories
- Customer demographic information
- Regional information
- Payment information
- Product cost information
- Return reasons
- Refund information

The project combines information from:

- Orders
- Returns
- Product Cost

---

## 4. Project Structure

```text
project_1_ecommerce_returns/
│
├── raw_data/
│   ├── orders.csv
│   ├── returns.csv
│   ├── product_cost.csv
│   └── data_dictionary.md
│
├── cleaning/
│   └── 01_cleaning.ipynb
│
├── eda/
│   └── 02_eda.ipynb
│
├── buisness_analysis/
│   └── 03_business_analysis.ipynb
│
├── visualization/
│   └── 04_Visualization.ipynb
│
├── reports/
│   ├── Data_Cleaning_Report.ipynb
│   ├── EDA_Report.ipynb
│   ├── Business_Analysis_Report.ipynb
│   └── Final_report_and Business_recomendation.ipynb
│
├── results/
│   ├── orders_cleaned.csv
│   ├── returns_cleaned.csv
│   ├── product_cost_cleaned.csv
│   ├── orphan_return_order.csv
│   ├── merged_return_data.csv
│   └── final_datafile.csv
│
├── src/
│   └── data_loader.py
│
└── README.md
```
# # LocalMart Groceries – Monthly Sales Report Automation

## 1. Project Overview

This project is part of my Data Analyst Internship at Cynaris Solutions Private Limited.

LocalMart Groceries is a Bengaluru-based grocery retail business with five stores. The main objective is to automate monthly sales report generation and help the business understand its sales performance.

## 2. Project Objectives

- Automate monthly sales report generation.
- Calculate total revenue and average basket value.
- Identify the top 10 products.
- Identify provisional slow-moving products.
- Generate bar charts and pie charts.
- Create a formatted Excel sales report.

## 3. Dataset Details

The project contains six CSV files.

**Original datasets:**

1. `transactions.csv` – Transaction details, dates, products, quantities, prices, discounts, sales channels and cities.
2. `product_catalogue.csv` – Product names, categories, MRP, cost and stock details.
3. `customer_profiles.csv` – Customer information, purchase history and revenue details.

**Monthly sales test datasets:**

1. `p123_monthly_sales_2026_09.csv` – September 2026.
2. `p123_monthly_sales_2026_10.csv` – October 2026.
3. `p123_monthly_sales_2026_11.csv` – November 2026.

The monthly datasets contain invoice number, date, product, quantity, unit price, sales amount and basket ID.

## 4. Tools and Technologies

- Python 3.12
- Pandas
- Matplotlib
- OpenPyXL
- Visual Studio Code
- Git and GitHub
- Microsoft Excel

## 5. Project Structure

```text
LocalMart_Groceries/
│
├── data/
│   ├── transactions.csv
│   ├── product_catalogue.csv
│   ├── customer_profiles.csv
│   ├── p123_monthly_sales_2026_09.csv
│   ├── p123_monthly_sales_2026_10.csv
│   └── p123_monthly_sales_2026_11.csv
│
├── notebooks/
│   └── localmart_monthly_report.py
│
├── reports/
│   ├── LocalMart_Week1_Project_Plan.docx
│   ├── LocalMart_Week1_Insights_Note.docx
│   ├── LocalMart_Week1_Data_Inventory.docx
│   └── LocalMart_Monthly_Sales_Report.xlsx
│
├── charts/
│
└── README.md
```

## 6. How to Run the Project

**Step 1:** Install the required Python packages.

```bash
python -m pip install pandas matplotlib openpyxl
```

**Step 2:** Open the project folder in Visual Studio Code.

**Step 3:** Place monthly sales files in the `data` folder using the naming pattern `p123_monthly_sales_`.

**Step 4:** Run the Python script from the main project folder.

```bash
python notebooks/localmart_monthly_report.py
```

**Step 5:** Open the generated Excel report from the `reports` folder.

## 7. Week 1 Progress

- Created and organized the project folders.
- Inspected the original datasets.
- Identified the structure of all six CSV files.
- Checked missing values and duplicate rows in the three monthly datasets.
- Developed a Python script for monthly report automation.
- Successfully processed all three monthly sales datasets.
- Generated an Excel report with KPI summaries, product rankings and visualizations.
- Prepared the project plan, data inventory and initial insights documentation.

## 8. Initial Automation Results

| Month          |   Records |        Revenue |
| -------------- | --------: | -------------: |
| September 2026 |     1,400 |      ₹8,95,058 |
| October 2026   |     1,500 |     ₹11,56,690 |
| November 2026  |     1,300 |      ₹8,37,284 |
| **Total**      | **4,200** | **₹28,89,032** |

All three monthly datasets were processed successfully with no missing values in the required columns.

## 9. Expected Deliverables

- Automated monthly sales reporting script.
- Revenue and basket-related KPIs.
- Top 10 product analysis.
- Provisional slow-moving product analysis.
- Bar charts and pie charts.
- Formatted Excel report.
- Project documentation.

## 10. Internship Details

**Organization:** Cynaris Solutions Private Limited  
**Project:** LocalMart Groceries – Monthly Sales Report Automation  
**Role:** Data Analyst Intern

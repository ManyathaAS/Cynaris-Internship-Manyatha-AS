# LocalMart Groceries – Four-Week Project Plan

## Project Objective

To automate the monthly sales reporting process using the data provided by LocalMart Groceries. The report will calculate important business KPIs, identify top-selling and slow-moving products, and present the results through charts and a formatted summary.

## 1. Four-Week Work Plan

| Week                                       | Planned Activities                                                                                                    | Expected Deliverables                                            |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Week 1 – Foundation and Discovery          | Understand the client requirements, inspect the datasets, identify data quality issues, and prepare the project plan. | Client brief, data inventory, initial insights and project plan. |
| Week 2 – Data Cleaning and KPI Development | Clean and prepare the data, calculate revenue and average basket size, and identify top 10 and slow-moving products.  | Cleaned dataset and KPI calculation code.                        |
| Week 3 – Testing and Visualisation         | Test the calculations using three datasets, verify KPI accuracy, and create bar and pie charts.                       | Test results, charts and draft report.                           |
| Week 4 – Final Report and Delivery         | Automate the monthly reporting process, format the final summary report, document the code and review the results.    | Automated report, documented code and final project submission.  |

## 2. Acceptance Criteria Mapping

| Client Acceptance Criteria                                        | Planned Work                                                      | Evidence of Completion                                    |
| ----------------------------------------------------------------- | ----------------------------------------------------------------- | --------------------------------------------------------- |
| Report should generate automatically from any monthly Excel file. | Develop a reusable Python script that accepts monthly Excel data. | Successful report generation using different input files. |
| KPIs must be correct on three test datasets.                      | Calculate and verify the KPIs using three test datasets.          | Test results showing correct calculations.                |
| Bar and pie visualisations must be included.                      | Create suitable charts for sales and product analysis.            | Generated bar chart and pie chart.                        |
| Code must be documented.                                          | Add comments and explain the steps used in the code.              | Documented Python files and project README.               |

## 3. Initial Risks and Client Clarifications

1. The sales dataset contains product categories that do not always match the product catalogue. The correct source for product categories needs confirmation.
2. The sales dataset does not contain a store ID, so store-wise performance cannot currently be calculated.
3. The client needs to clarify how average basket size should be calculated.
4. The client needs to define how returned transactions should be treated when calculating revenue.
5. The client needs to confirm the criteria for identifying slow-moving products.
6. The format of the monthly Excel input file and the three test datasets needs confirmation.

## 4. Current Progress

- Completed the initial understanding of the client brief.
- Inspected all three provided CSV datasets.
- Checked missing values, duplicates, invalid values and data consistency.
- Identified initial data quality issues and business insights.
- Prepared the four-week project plan and acceptance criteria mapping.

## Expected Final Outcome

A Python-based automated monthly sales reporting solution that calculates the required KPIs, identifies product performance, generates bar and pie charts, and produces a formatted summary report with documented code.

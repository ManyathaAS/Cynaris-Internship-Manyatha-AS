# LocalMart Groceries – Data Inventory and Initial Insights

## 1. Data Pack Overview

The project includes three CSV files containing sales transactions, product catalogue details and customer profiles.

| File                      | Records | Columns |
| ------------------------- | ------: | ------: |
| da_sales_transactions.csv |   1,000 |      11 |
| da_product_catalogue.csv  |      50 |       7 |
| da_customer_profiles.csv  |     200 |      10 |

## 2. Data Quality Findings

- No missing values were detected in the three datasets.
- No duplicate sales rows or duplicate transaction, product or customer IDs were found.
- All sales Product IDs and Customer IDs matched their respective reference datasets.
- No invalid quantities, negative unit prices, out-of-range discounts or invalid return flags were detected.
- All checked date fields were successfully converted into valid dates.
- A major issue was identified: 888 sales rows have product categories that do not match the product catalogue. This requires correction or client confirmation.
- No store identifier is available in the sales data.

## 3. Initial Business Insights

- Out of 1,000 sales records, 97 have been flagged as returns.
- Marketplace has the highest transaction count with 255 records.
- Offline has the lowest transaction count with 246 records.
- The 45–54 age group has the highest customer count, with 51 customers.
- Six out of 200 customers are marked as churned.
- Sales transactions cover 2 July 2024 to 28 June 2026.

## 4. Limitations and Questions

The average basket size definition, revenue treatment for returned items and slow-mover definition require client confirmation. Store-wise analysis is limited because store identifiers are unavailable. The category mismatch must also be resolved before category-level reporting.

## 5. Acceptance Criteria Supported

The sales and product datasets provide inputs for KPI calculations and visualizations. Customer profiles support customer-level insights. The Python inspection script provides the foundation for documented analysis. Automated Excel reporting and accuracy across three test datasets still need to be developed and validated.

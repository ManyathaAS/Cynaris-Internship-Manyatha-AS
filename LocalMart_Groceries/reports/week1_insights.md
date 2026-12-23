# LocalMart Groceries – Week 1 Data Insights

## 1. Dataset Overview

The project contains three datasets:

- Sales Transactions: 1,000 records and 11 columns.
- Product Catalogue: 50 records and 7 columns.
- Customer Profiles: 200 records and 10 columns.

## 2. Key Findings

- The sales dataset contains 1,000 transactions.
- A total of 97 transactions are marked as returns (9.7%).
- Marketplace is the highest sales channel by transaction count, with 255 transactions.
- Offline is the lowest, with 246 transactions.
- The customer dataset contains 200 customers, of whom 6 are marked as churned.
- The 45–54 age group has the highest customer count, with 51 customers.
- Sales transactions cover the period from 2 July 2024 to 28 June 2026.

## 3. Data Quality Findings

- No missing values were found in the three datasets.
- No duplicate transaction IDs, product IDs or customer IDs were found.
- Sales product IDs and customer IDs match the respective reference datasets.
- A category mismatch was identified in 888 sales records when compared with the product catalogue.
- The sales dataset does not contain a store ID, so store-wise analysis is currently not possible.
- Customer profile dates extend beyond the latest sales transaction date and need clarification.

## 4. Recommendations and Questions

- Confirm which dataset should be treated as the correct source for product categories.
- Clarify how returned transactions should be handled in revenue calculations.
- Confirm the definition of average basket size.
- Define the criteria for identifying slow-moving products.
- Confirm whether store-level data and three test datasets are available.

## 5. Conclusion

The initial inspection shows that the datasets are mostly complete and contain useful information for sales, product and customer analysis. However, some data consistency issues and missing business definitions need clarification before developing the automated reporting solution.

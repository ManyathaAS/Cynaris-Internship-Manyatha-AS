
import pandas as pd
import os

# Project data folder
data_folder = "../data"

# Load the three CSV files
sales = pd.read_csv(os.path.join(data_folder, "da_sales_transactions.csv"))
products = pd.read_csv(os.path.join(data_folder, "da_product_catalogue.csv"))
customers = pd.read_csv(os.path.join(data_folder, "da_customer_profiles.csv"))

# Display basic information
print("========== SALES TRANSACTIONS ==========")
print(sales.head())
print("\nShape:", sales.shape)
print("\nMissing values:")
print(sales.isnull().sum())

print("\n========== PRODUCT CATALOGUE ==========")
print(products.head())
print("\nShape:", products.shape)
print("\nMissing values:")
print(products.isnull().sum())

print("\n========== CUSTOMER PROFILES ==========")
print(customers.head())
print("\nShape:", customers.shape)
print("\nMissing values:")
print(customers.isnull().sum())
print("Python file is running!")


print("\n========== DATA QUALITY CHECKS ==========")

# 1. Check duplicate records and IDs
print("\n--- Duplicate Checks ---")
print("Duplicate sales rows:", sales.duplicated().sum())
print("Duplicate transaction IDs:", sales["Transaction_ID"].duplicated().sum())
print("Duplicate product IDs:", products["Product_ID"].duplicated().sum())
print("Duplicate customer IDs:", customers["Customer_ID"].duplicated().sum())

# 2. Check whether IDs match across datasets
print("\n--- ID Matching Checks ---")

missing_products = set(sales["Product_ID"]) - set(products["Product_ID"])
missing_customers = set(sales["Customer_ID"]) - set(customers["Customer_ID"])

print("Product IDs missing from catalogue:", missing_products)
print("Customer IDs missing from profiles:", missing_customers)

# 3. Check product category consistency
print("\n--- Product Category Check ---")

category_check = sales.merge(
    products[["Product_ID", "Category"]],
    on="Product_ID",
    how="left",
    suffixes=("_sales", "_catalogue")
)

mismatches = category_check[
    category_check["Category_sales"] != category_check["Category_catalogue"]
]

print("Category mismatches:", len(mismatches))
print(mismatches[[
    "Product_ID", "Category_sales", "Category_catalogue"
]].drop_duplicates().head(10))

# 4. Check invalid numerical values
print("\n--- Invalid Value Checks ---")
print("Units less than or equal to zero:", (sales["Units"] <= 0).sum())
print("Negative unit prices:", (sales["Unit_Price"] < 0).sum())
print("Discounts outside 0-100:", 
      (~sales["Discount_Pct"].between(0, 100)).sum())
print("Invalid return flags:", 
      (~sales["Return_Flag"].isin([0, 1])).sum())

# 5. Check date ranges
print("\n--- Date Checks ---")
sales["Date"] = pd.to_datetime(sales["Date"], errors="coerce")
print("Invalid sales dates:", sales["Date"].isna().sum())
print("Sales date range:", sales["Date"].min(), "to", sales["Date"].max())

customers["First_Purchase_Date"] = pd.to_datetime(
    customers["First_Purchase_Date"], errors="coerce"
)
customers["Last_Purchase_Date"] = pd.to_datetime(
    customers["Last_Purchase_Date"], errors="coerce"
)

print("Invalid first purchase dates:",
      customers["First_Purchase_Date"].isna().sum())
print("Invalid last purchase dates:",
      customers["Last_Purchase_Date"].isna().sum())

print("\n========== QUALITY CHECKS COMPLETED ==========")



print("\n========== CATEGORY INVESTIGATION ==========")

# Check unique categories in sales data
print("\nCategories in sales:")
print(sorted(sales["Category"].unique()))

# Check unique categories in product catalogue
print("\nCategories in catalogue:")
print(sorted(products["Category"].unique()))

# Check how many categories each product has in sales
print("\nCategories assigned to each product in sales:")
print(
    sales.groupby("Product_ID")["Category"]
    .nunique()
    .sort_values(ascending=False)
)

# Display the complete catalogue mapping
print("\nProduct catalogue mapping:")
print(products[["Product_ID", "Name", "Category"]].to_string(index=False))

print("\n========== INVESTIGATION COMPLETED ==========")


print("\n========== ADDITIONAL DATA INSIGHTS ==========")

print("\n--- Return Flag Distribution ---")
print(sales["Return_Flag"].value_counts())

print("\n--- Sales Channel Distribution ---")
print(sales["Channel"].value_counts())

print("\n--- City Distribution ---")
print(sales["City"].value_counts())

print("\n--- Customer Churn Distribution ---")
print(customers["Churned"].value_counts())

print("\n--- Customer Age Groups ---")
print(customers["Age_Band"].value_counts())

print("\n--- Customer Purchase Date Range ---")
print("First purchase:",
      customers["First_Purchase_Date"].min())
print("Last purchase:",
      customers["Last_Purchase_Date"].max())

print("\n========== ADDITIONAL CHECKS COMPLETED ==========")

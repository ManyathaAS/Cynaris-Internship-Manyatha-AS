
"""
LocalMart Groceries - Monthly Sales Report Automation

This program:
1. Reads monthly CSV and Excel sales files.
2. Validates the required columns.
3. Calculates sales KPIs.
4. Identifies top 10 and slow-moving products.
5. Generates bar and pie charts.
6. Creates a formatted Excel report with charts.

Run from the main project folder:
python notebooks/localmart_monthly_report.py
"""

from pathlib import Path
from copy import copy

import pandas as pd
import matplotlib.pyplot as plt

from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.drawing.image import Image as ExcelImage


# ---------------------------------------------------------
# 1. PROJECT FOLDER SETTINGS
# ---------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_DIR / "data"
REPORT_DIR = PROJECT_DIR / "reports"
CHART_DIR = PROJECT_DIR / "charts"

REPORT_DIR.mkdir(exist_ok=True)
CHART_DIR.mkdir(exist_ok=True)


# ---------------------------------------------------------
# 2. MONTHLY TEST FILES
# ---------------------------------------------------------

# Automatically detect monthly sales files in the data folder.
MONTHLY_FILES = sorted(
    file.name
    for file in DATA_DIR.glob("p123_monthly_sales_*")
    if file.suffix.lower() in [".csv", ".xlsx", ".xls"]
)

REQUIRED_COLUMNS = [
    "invoice_no",
    "date",
    "product",
    "qty",
    "unit_price_inr",
    "amount_inr",
    "basket_id"
]


# ---------------------------------------------------------
# 3. LOAD AND VALIDATE DATA
# ---------------------------------------------------------

def load_sales_data(file_path):
    """Load a CSV or Excel file and validate its columns."""

    if file_path.suffix.lower() == ".csv":
        df = pd.read_csv(file_path)

    elif file_path.suffix.lower() in [".xlsx", ".xls"]:
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Only CSV and Excel files are supported.")

    df.columns = df.columns.str.strip()

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    # Convert important columns into numeric values.
    for column in ["qty", "unit_price_inr", "amount_inr"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Record basic data-quality information.
    print(f"Rows received: {len(df)}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    print(f"Missing values:\n{df.isnull().sum()}")

    # Remove rows that cannot support the required KPIs.
    df = df.dropna(
        subset=["product", "qty", "amount_inr", "basket_id"]
    )

    if df.empty:
        raise ValueError("No valid sales records found.")

    return df


# ---------------------------------------------------------
# 4. CALCULATE KPIs
# ---------------------------------------------------------

def calculate_kpis(df):
    """Calculate revenue and average basket measurements."""

    revenue = df["amount_inr"].sum()
    basket_count = df["basket_id"].nunique()
    units = df["qty"].sum()

    average_basket_value = (
        revenue / basket_count if basket_count else 0
    )

    average_units = (
        units / basket_count if basket_count else 0
    )

    return {
        "Total Revenue (INR)": revenue,
        "Total Baskets": basket_count,
        "Total Units Sold": units,
        "Average Basket Value (INR)": average_basket_value,
        "Average Units Per Basket": average_units
    }


# ---------------------------------------------------------
# 5. PRODUCT PERFORMANCE
# ---------------------------------------------------------

def get_product_sales(df):
    """Calculate quantity and revenue for each product."""

    return (
        df.groupby("product")
        .agg(
            Total_Quantity=("qty", "sum"),
            Total_Revenue=("amount_inr", "sum")
        )
        .reset_index()
    )


def get_top_products(df):
    """Return the ten products with the highest revenue."""

    products = get_product_sales(df)

    return products.sort_values(
        "Total_Revenue", ascending=False
    ).head(10)


def get_slow_movers(df):
    """
    Return five products with the lowest quantity sold.

    This is a provisional sales-based definition.
    Inventory-based slow movers require stock information
    and an agreed threshold from the client.
    """

    products = get_product_sales(df)

    return products.sort_values(
        "Total_Quantity", ascending=True
    ).head(5)


# ---------------------------------------------------------
# 6. GENERATE VISUALIZATIONS
# ---------------------------------------------------------

def generate_charts(df, top_products, month):
    """Create a bar chart and a pie chart for each month."""

    # Bar chart: Top 10 products by revenue.
    plt.figure(figsize=(10, 6))

    plt.bar(
        top_products["product"],
        top_products["Total_Revenue"]
    )

    plt.title(f"Top 10 Products by Revenue - {month}")
    plt.xlabel("Product")
    plt.ylabel("Revenue (INR)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    bar_path = CHART_DIR / f"{month}_top10_bar.png"
    plt.savefig(bar_path, dpi=150)
    plt.close()

    # Pie chart: Top 5 products and remaining products.
    product_revenue = (
        df.groupby("product")["amount_inr"]
        .sum()
        .sort_values(ascending=False)
    )

    pie_data = product_revenue.head(5).copy()
    other_revenue = product_revenue.iloc[5:].sum()

    if other_revenue > 0:
        pie_data.loc["Other Products"] = other_revenue

    plt.figure(figsize=(8, 8))

    plt.pie(
        pie_data.values,
        labels=pie_data.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title(f"Revenue Share by Product - {month}")
    plt.tight_layout()

    pie_path = CHART_DIR / f"{month}_revenue_pie.png"
    plt.savefig(pie_path, dpi=150)
    plt.close()

    return bar_path, pie_path


# ---------------------------------------------------------
# 7. PROCESS ONE MONTH
# ---------------------------------------------------------

def process_monthly_file(file_name):
    """Process one monthly dataset and return report results."""

    file_path = DATA_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    month = file_path.stem.replace(
        "p123_monthly_sales_", ""
    )

    print(f"\nProcessing: {file_name}")

    df = load_sales_data(file_path)

    kpis = calculate_kpis(df)
    top_products = get_top_products(df)
    slow_movers = get_slow_movers(df)

    bar_path, pie_path = generate_charts(
        df, top_products, month
    )

    print(f"Revenue: INR {kpis['Total Revenue (INR)']:,.2f}")
    print(
        "Average basket value: INR "
        f"{kpis['Average Basket Value (INR)']:,.2f}"
    )

    return {
        "Month": month,
        "KPIs": kpis,
        "Top Products": top_products,
        "Slow Movers": slow_movers,
        "Bar Chart": bar_path,
        "Pie Chart": pie_path
    }


# ---------------------------------------------------------
# 8. CREATE EXCEL REPORT
# ---------------------------------------------------------

def create_excel_report(results):
    """Create a formatted Excel report with KPI tables and charts."""

    report_path = REPORT_DIR / "LocalMart_Monthly_Sales_Report.xlsx"

    summary_rows = []

    with pd.ExcelWriter(
        report_path,
        engine="openpyxl"
    ) as writer:

        for result in results:

            month = result["Month"]

            summary_rows.append({
                "Month": month,
                **result["KPIs"]
            })

            result["Top Products"].to_excel(
                writer,
                sheet_name=f"Top10_{month}",
                index=False
            )

            result["Slow Movers"].to_excel(
                writer,
                sheet_name=f"Slow_{month}",
                index=False
            )

        summary_df = pd.DataFrame(summary_rows)

        summary_df.to_excel(
            writer,
            sheet_name="Monthly Summary",
            index=False
        )

    # Apply formatting and embed charts after saving the workbook.
    from openpyxl import load_workbook

    workbook = load_workbook(report_path)

    for worksheet in workbook.worksheets:

        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        # Format header cells.
        for cell in worksheet[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                fill_type="solid",
                fgColor="1F4E78"
            )
            cell.alignment = Alignment(horizontal="center")

        # Adjust column widths.
        for column_cells in worksheet.columns:
            max_length = max(
                len(str(cell.value or ""))
                for cell in column_cells
            )

            worksheet.column_dimensions[
                column_cells[0].column_letter
            ].width = min(max_length + 3, 35)

    # Add each month's charts to its own worksheet.
    for result in results:

        month = result["Month"]

        chart_sheet = workbook.create_sheet(
            f"Charts_{month}"
        )

        chart_sheet["A1"] = f"LocalMart Sales Charts - {month}"
        chart_sheet["A1"].font = Font(
            bold=True,
            size=16,
            color="1F4E78"
        )

        bar_image = ExcelImage(str(result["Bar Chart"]))
        pie_image = ExcelImage(str(result["Pie Chart"]))

        bar_image.width = 560
        bar_image.height = 340

        pie_image.width = 480
        pie_image.height = 340

        chart_sheet.add_image(bar_image, "A3")
        chart_sheet.add_image(pie_image, "A23")

    workbook.save(report_path)

    print(f"\nExcel report created: {report_path}")


# ---------------------------------------------------------
# 9. MAIN PROGRAM
# ---------------------------------------------------------

def main():
    """Run the report automation for all three test datasets."""

    results = []

    for file_name in MONTHLY_FILES:

        try:
            result = process_monthly_file(file_name)
            results.append(result)

        except Exception as error:
            print(f"ERROR processing {file_name}: {error}")

    if results:
        create_excel_report(results)

        print("\nMonthly report automation completed.")
        print(f"Successfully processed {len(results)} of "
              f"{len(MONTHLY_FILES)} files.")

    else:
        print("\nNo reports generated. Check the input files.")


if __name__ == "__main__":
    main()

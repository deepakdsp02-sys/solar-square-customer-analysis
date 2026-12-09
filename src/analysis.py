
import pandas as pd


def build_reports(
    customers,
    orders,
    products,
    payments,
    installations,
    services
):

    # Create copies to avoid modifying original data
    customers = customers.copy()
    orders = orders.copy()
    payments = payments.copy()
    installations = installations.copy()
    services = services.copy()

    # 1. Find duplicate customers

    duplicate_customers = customers[
        customers.duplicated(
            subset="Customer_ID",
            keep=False
        )
    ].copy()

    # 2. Check missing values

    missing_values = customers.isnull().sum()

    # 3. Clean customer names

    customers["Customer_Name"] = (
        customers["Customer_Name"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
        .str.title()
    )

    # 4. Handle missing values

    customers["City"] = customers["City"].fillna("Unknown")

    # 5. Merge customers and orders

    customer_orders = pd.merge(
        customers,
        orders,
        on="Customer_ID",
        how="inner"
    )

    # 6. City-wise sales

    city_sales = (
        customer_orders
        .groupby("City")["Order_Amount"]
        .sum()
        .reset_index()
    )

    # 7. Calculate total payments

    paid = (
        payments
        .groupby("Order_ID")["Paid_Amount"]
        .sum()
        .reset_index()
    )

    paid.rename(
        columns={"Paid_Amount": "paid_amount"},
        inplace=True
    )

    # 8. Merge payment data

    customer_orders = customer_orders.merge(
        paid,
        on="Order_ID",
        how="left"
    )

    customer_orders["paid_amount"] = (
        customer_orders["paid_amount"].fillna(0)
    )

    # 9. Calculate pending amount

    customer_orders["pending_amount"] = (
        customer_orders["Order_Amount"]
        - customer_orders["paid_amount"]
    )

    # 10. Monthly sales

    customer_orders["Order_Date"] = pd.to_datetime(
        customer_orders["Order_Date"],
        errors="coerce"
    )

    customer_orders["Month"] = (
        customer_orders["Order_Date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_sales = (
        customer_orders
        .groupby("Month")["Order_Amount"]
        .sum()
        .reset_index()
    )

    # 11. Top customers

    top_customers = (
        customer_orders
        .groupby(
            ["Customer_ID", "Customer_Name"]
        )["Order_Amount"]
        .sum()
        .reset_index()
        .sort_values(
            "Order_Amount",
            ascending=False
        )
    )

    # 12. Installation report

    installation_report = customer_orders.merge(
        installations,
        on="Order_ID",
        how="left",
        suffixes=("", "_installation")
    )

    # 13. Customer complaints

    customer_complaints = customers.merge(
        services,
        on="Customer_ID",
        how="inner"
    )

    # 14. Return all reports

    reports = {

        "customer_orders_report": customer_orders,

        "city_sales_report": city_sales,

        "monthly_sales_report": monthly_sales,

        "top_customers_report": top_customers,

        "customer_complaints_report": customer_complaints,

        "installation_report": installation_report,

        "duplicate_customers_report": duplicate_customers,

        "missing_values_report": missing_values.reset_index()
    }

    return reports

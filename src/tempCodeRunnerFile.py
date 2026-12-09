
import os
from pathlib import Path
from dotenv import load_dotenv

from file_handler import read_file, write_file
from analysis import build_reports


# Project folder location

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

REPORTS_DIR = BASE_DIR / "reports"


def main():

    # Load environment variables

    load_dotenv(BASE_DIR / ".env")

    print("Starting SolarSquare Analytics Project...")

    # 1. Read CSV files

    customers = read_file(DATA_DIR / "customers.csv")

    orders = read_file(DATA_DIR / "orders.csv")

    products = read_file(DATA_DIR / "solar_products.csv")

    payments = read_file(DATA_DIR / "payments.csv")

    installations = read_file(DATA_DIR / "installations.csv")

    services = read_file(DATA_DIR / "service_requests.csv")

    # Check file loading

    datasets = {
        "customers": customers,
        "orders": orders,
        "products": products,
        "payments": payments,
        "installations": installations,
        "services": services
    }

    for name, df in datasets.items():

        if df is None:
            raise ValueError(f"Unable to load {name} dataset")

        print(f"{name} dataset loaded successfully!")

    # 2. Perform data analysis

    reports = build_reports(
        customers,
        orders,
        products,
        payments,
        installations,
        services
    )

    # 3. Create reports folder

    REPORTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # 4. Export reports

    for report_name, df in reports.items():

        file_path = REPORTS_DIR / f"{report_name}.csv"

        write_file(df, file_path)

    print("All reports generated successfully!")

    # 5. PostgreSQL export (optional)

    if os.getenv("SAVE_TO_POSTGRES", "false").lower() == "true":

        from database import save_tables

        tables = {
            "customers": customers,
            "orders": orders,
            "products": products,
            "payments": payments,
            "installations": installations,
            "services": services,
            **reports
        }

        save_tables(tables)

    else:

        print("PostgreSQL export skipped.")

    print("SolarSquare project completed!")


if __name__ == "__main__":

    main()

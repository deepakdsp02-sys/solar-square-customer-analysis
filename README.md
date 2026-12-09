# solar-square-customer-analysis

## About the Project

I created this project to work with solar customer data and understand how data analysis works in a real business scenario.

The project uses Python and Pandas to read, clean, process, and analyze different datasets related to customers, orders, payments, installations, and service requests.

The main goal is to organize raw data and generate useful reports that can help understand sales, payments, and customer activities.

## What This Project Does

- Reads data from CSV, Excel, JSON, and Parquet files.
- Finds duplicate customer records.
- Cleans customer names and handles missing values.
- Combines customer and order data.
- Calculates sales for different cities.
- Generates monthly sales reports.
- Finds top customers based on their order amount.
- Calculates pending payment amounts.
- Checks installation records.
- Analyzes customer service requests.
- Saves the final reports as CSV files.
- Supports storing data in a PostgreSQL database.

## Tools and Technologies

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- Git and GitHub

**1. Create a virtual environment**

```bash
python3 -m venv venv
source venv/bin/activate
```

**2. Install the required libraries**

```bash
pip install -r requirements.txt
```

**3. Add your CSV files**

Place the required datasets inside the `data` folder.

**4. Run the project**

```bash
python src/main.py
```

## Output

After running the project, the generated reports are saved in the `reports` folder.

Some of the reports include:

- Customer orders report
- City-wise sales report
- Monthly sales report
- Top customers report
- Customer complaints report
- Installation report
- Duplicate customers report
- Missing values report

## What I Learned

While working on this project, I got practical experience with:

- Working with Pandas DataFrames.
- Reading and writing different file formats.
- Cleaning and handling real-world style datasets.
- Using merge, groupby, and other Pandas operations.
- Organizing Python code into separate modules.
- Connecting Python with PostgreSQL.
- Generating reports using Python.

## Author

Deepak Singh

GitHub: https://github.com/deepakdsp02-sys

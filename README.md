# CSV to PostgreSQL ETL Pipeline

**intern ID** : SMI86886
**internship program** : Slash Mark Data Engineering Internship

An end-to-end Python ETL (Extract, Transform, Load) pipeline that ingests raw CSV sales data, cleans and validates records using **Pandas**, and loads the structured dataset into **PostgreSQL** via **SQLAlchemy**.

## Pipeline Architecture & Cleaning Steps
1. **Extract (`extract`)**: Reads raw CSV data (`data/raw_sales.csv`) and logs initial row and column counts.
2. **Transform (`transform`)**:
   - Standardizes column headers to `snake_case`.
   - Removes exact duplicate records.
   - Drops rows missing primary identifiers (`order_id`) or valid dates.
   - Normalizes whitespace and capitalization (`Title Case`) for text fields and fills missing cities with `"Unknown"`.
   - Converts data types (`datetime`, `int`, `float`), imputes missing prices using category medians, and filters out negative or zero quantities.
   - Computes `total_amount` (`quantity * unit_price`) and appends an `etl_loaded_at` audit timestamp.
3. **Load (`load`)**: Connects securely to PostgreSQL using environment variables (`python-dotenv`) and `sqlalchemy.URL.create()`, writing the cleaned table (`clean_sales`) via SQLAlchemy.

## Project Structure
```text
csv-to-postgres-etl/
├── data/
│   └── raw_sales.csv       # Raw input CSV dataset
├── screenshots/            # Execution and SQL verification screenshots
├── .env.example            # Template for PostgreSQL environment variables
├── .gitignore              # Excludes venv/ and .env secrets
├── etl_pipeline.py         # Main Extract, Transform, Load script
├── generate_data.py        # Helper script to generate sample messy CSV data
├── requirements.txt        # Python dependencies
├── verify.sql              # SQL queries auditing row counts, types, and totals
└── README.md               # Project documentation

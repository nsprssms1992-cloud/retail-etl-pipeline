# Retail Orders ETL Pipeline (Python + MySQL)

A simple end-to-end ETL pipeline that extracts raw retail order CSV data, validates and cleans records using core Python, separates valid vs. rejected rows with error reasons, and loads clean records into MySQL.

## Folder Structure
- `data/` — Raw, cleaned, and rejected CSV files
- `script/clean_data.py` — Data validation & transformation script (core Python)
- `sql/schema_and_load.sql` — MySQL database/table creation and `LOAD DATA` script
- `sql/analysis_queries.sql` — Business analysis SQL queries

## Validation Rules
- **Transform:** Trims whitespace, normalizes casing (`city`, `product`, `customer_email`), standardizes dates (`YYYY-MM-DD`), strips currency symbols from `price`.
- **Reject:** Duplicate/non-numeric `order_id`, invalid dates (e.g., `2026-13-01`), non-positive `price` or `qty`, missing fields, or invalid `customer_email`.

## Results
- Clean records loaded to MySQL: **5**
- Rejected records logged with `error_reason`: **15**

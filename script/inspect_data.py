import csv
from datetime import datetime

file_path = "data/raw_orders.csv"
seen_order_ids = set()

error_summary = {
    "order_id": 0,
    "order_date": 0,
    "product": 0,
    "price": 0,
    "qty": 0,
    "city": 0,
    "customer_email": 0
}

total_rows = 0

with open(file_path, mode="r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    reader.fieldnames = [name.strip() for name in reader.fieldnames]
    print("Columns:", reader.fieldnames)
    print("-" * 50)

    for row in reader:
        total_rows += 1

        # 1. order_id check (empty, not digit, or duplicate)
        order_id = row["order_id"].strip()
        if not order_id or not order_id.isdigit() or order_id in seen_order_ids:
            error_summary["order_id"] += 1
        else:
            seen_order_ids.add(order_id)

        # 2. order_date check (valid YYYY-MM-DD format)
        order_date = row["order_date"].strip()
        try:
            datetime.strptime(order_date, "%Y-%m-%d")
        except ValueError:
            error_summary["order_date"] += 1

        # 3. product check (empty)
        product = row["product"].strip()
        if not product:
            error_summary["product"] += 1

        # 4. price check (remove ₹ and comma, check positive number)
        price_str = row["price"].replace("₹", "").replace(",", "").strip()
        try:
            price = float(price_str)
            if price <= 0:
                error_summary["price"] += 1
        except ValueError:
            error_summary["price"] += 1

        # 5. qty check (positive whole number only)
        qty_str = row["qty"].strip()
        try:
            qty = int(qty_str)
            if qty <= 0:
                error_summary["qty"] += 1
        except ValueError:
            error_summary["qty"] += 1

        # 6. city check (empty)
        city = row["city"].strip()
        if not city:
            error_summary["city"] += 1

        # 7. customer_email check (contains @ and .)
        email = row["customer_email"].strip().lower()
        if not email or "@" not in email or "." not in email:
            error_summary["customer_email"] += 1

print(f"Total rows inspected: {total_rows}")
print("Error Summary by Column:")
for column, count in error_summary.items():
    print(f"  {column}: {count}")
    
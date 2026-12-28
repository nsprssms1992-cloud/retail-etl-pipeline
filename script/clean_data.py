import csv
from datetime import datetime

input_file = "data/raw_orders.csv"
clean_file = "data/clean_orders.csv"
rejected_file = "data/rejected_orders.csv"

seen_order_ids = set()
clean_rows = []
rejected_rows = []

with open(input_file, mode="r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    reader.fieldnames = [name.strip() for name in reader.fieldnames]
    fieldnames = reader.fieldnames

    for row in reader:
        reasons = []

        # 1. order_id check
        order_id = (row.get("order_id") or "").strip()
        if not order_id or not order_id.isdigit():
            reasons.append("invalid order_id")
        elif order_id in seen_order_ids:
            reasons.append("duplicate order_id")

        # 2. order_date check
        order_date_raw = (row.get("order_date") or "").strip()
        clean_date = ""
        for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%Y/%m/%d"):
            try:
                clean_date = datetime.strptime(order_date_raw, fmt).strftime("%Y-%m-%d")
                break
            except ValueError:
                continue
        if not clean_date:
            reasons.append("invalid order_date")

        # 3. product check
        product = (row.get("product") or "").strip().title()
        if not product:
            reasons.append("empty product")

        # 4. price check
        price_raw = (row.get("price") or "").replace("₹", "").replace(",", "").strip()
        clean_price = ""
        try:
            price = float(price_raw)
            if price <= 0:
                reasons.append("non-positive price")
            else:
                clean_price = f"{price:.2f}"
        except ValueError:
            reasons.append("invalid price")

        # 5. qty check
        qty_raw = (row.get("qty") or "").strip()
        clean_qty = ""
        try:
            qty = int(qty_raw)
            if qty <= 0:
                reasons.append("non-positive qty")
            else:
                clean_qty = str(qty)
        except ValueError:
            reasons.append("invalid qty")

        # 6. city check
        city = (row.get("city") or "").strip().title()
        if not city:
            reasons.append("empty city")

        # 7. customer_email check
        email = (row.get("customer_email") or "").strip().lower()
        if not email or "@" not in email or "." not in email:
            reasons.append("invalid email")

        if reasons:
            row.pop(None, None)
            row["error_reason"] = "; ".join(reasons)
            rejected_rows.append(row)
        else:
            seen_order_ids.add(order_id)
            clean_rows.append({
                "order_id": order_id,
                "order_date": clean_date,
                "product": product,
                "price": clean_price,
                "qty": clean_qty,
                "city": city,
                "customer_email": email
            })

with open(clean_file, mode="w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(clean_rows)

with open(rejected_file, mode="w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames + ["error_reason"], extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rejected_rows)

print(f"Clean rows saved   : {len(clean_rows)} -> {clean_file}")
print(f"Rejected rows saved: {len(rejected_rows)} -> {rejected_file}")

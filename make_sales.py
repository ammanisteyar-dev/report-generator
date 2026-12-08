import csv
import random
from datetime import date, timedelta

random.seed(42)

products = {
    "Coffee Beans": 12.5,
    "Tea Box": 8.0,
    "Mug": 6.5,
    "Notebook": 4.0,
    "Water Bottle": 15.0,
}

styles = [
    lambda s: s,
    lambda s: s.lower(),
    lambda s: s.upper(),
    lambda s: "  " + s + " ",
]

formats = ["%Y-%m-%d", "%d/%m/%Y", "%b %d, %Y"]

rows = [["date", "product", "quantity", "unit_price"]]
start = date(2024, 1, 1)

for _ in range(40):
    day = start + timedelta(days=random.randint(0, 180))
    name = random.choice(list(products))
    quantity = random.randint(1, 20)
    if random.random() < 0.05:
        quantity = ""
    rows.append([
        day.strftime(random.choice(formats)),
        random.choice(styles)(name),
        quantity,
        products[name],
    ])

with open("sales_data.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

print("Created sales_data.csv with", len(rows) - 1, "rows")

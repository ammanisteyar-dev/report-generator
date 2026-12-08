import sys
import pandas as pd
from dateutil import parser
from openpyxl.styles import Font


def parse_date(value):
    if value is None or pd.isna(value):
        return None
    try:
        value = value.strip()
        if value[:4].isdigit():
            parsed = parser.parse(value, yearfirst=True, dayfirst=False)
        else:
            parsed = parser.parse(value, dayfirst=True)
        return parsed.strftime("%Y-%m-%d")
    except (ValueError, OverflowError):
        return None


def build_report(path_in, path_out):
    df = pd.read_csv(path_in, dtype=str)
    rows_in = len(df)

    df["product"] = df["product"].str.strip().str.title()
    df["date"] = df["date"].apply(parse_date)
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    df = df.dropna(subset=["date", "quantity", "unit_price"])
    skipped = rows_in - len(df)

    df["quantity"] = df["quantity"].astype(int)
    df["revenue"] = (df["quantity"] * df["unit_price"]).round(2)
    df["month"] = df["date"].str[:7]

    by_product = (
        df.groupby("product", as_index=False)
        .agg(units_sold=("quantity", "sum"), revenue=("revenue", "sum"))
        .sort_values("revenue", ascending=False)
    )
    by_month = (
        df.groupby("month", as_index=False)
        .agg(units_sold=("quantity", "sum"), revenue=("revenue", "sum"))
        .sort_values("month")
    )

    with pd.ExcelWriter(path_out, engine="openpyxl") as writer:
        by_product.to_excel(writer, sheet_name="By Product", index=False)
        by_month.to_excel(writer, sheet_name="By Month", index=False)
        df.to_excel(writer, sheet_name="Clean Data", index=False)

        for ws in writer.book.worksheets:
            for cell in ws[1]:
                cell.font = Font(bold=True)
            for col in ws.columns:
                longest = max(len(str(c.value)) if c.value is not None else 0 for c in col)
                ws.column_dimensions[col[0].column_letter].width = longest + 3

    print(f"Rows read: {rows_in}")
    print(f"Rows skipped (missing date/quantity/price): {skipped}")
    print(f"Total revenue: {df['revenue'].sum():.2f}")
    print()
    print("By product:")
    print(by_product.to_string(index=False))
    print()
    print("By month:")
    print(by_month.to_string(index=False))
    print()
    print(f"Saved report to {path_out}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python report.py sales_data.csv sales_report.xlsx")
        sys.exit(1)
    build_report(sys.argv[1], sys.argv[2])

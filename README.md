# Auto Report Generator

Turns a messy sales CSV into a clean Excel report with totals per product and per month, in one command. Fixes inconsistent product names and date formats, skips incomplete rows, and saves three sheets: By Product, By Month and Clean Data.

## Messy input (first rows of sample file)

    date,product,quantity,unit_price
    2024-06-12,coffee beans,1,12.5
    05/02/2024,Coffee Beans,18,12.5
    "Jan 08, 2024",Coffee Beans,7,12.5
    23/05/2024,TEA BOX,18,8.0
    2024-01-02,tea box,14,8.0

## Output (printed summary)

    Rows read: 40
    Rows skipped (missing date/quantity/price): 1
    Total revenue: 3828.50

    By product:
         product  units_sold  revenue
    Coffee Beans          99   1237.5
         Tea Box         126   1008.0
    Water Bottle          51    765.0
             Mug          68    442.0
        Notebook          94    376.0

The full Excel report is saved as `sales_report.xlsx` (included in this repo).

## What it does
- Standardizes product names (spacing and capitalization)
- Reads dates in different formats and converts them to YYYY-MM-DD
- Skips rows with missing date, quantity or price
- Calculates revenue per product and per month
- Saves a formatted Excel file with three sheets

## How to run

    pip install -r requirements.txt
    python report.py sales_data.csv sales_report.xlsx

## Built with
Python, pandas, openpyxl

## Need a report like this from your own data?
I automate spreadsheets and reports for small businesses. Contact me through my Fiverr or Upwork profile.

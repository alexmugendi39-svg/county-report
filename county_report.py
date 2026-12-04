"""Monday Report - get_county_report(county, start_date, end_date)
Run: python county_report.py
Uses parameterized query with ? placeholders - NEVER f-string / format SQL.
This prevents SQL injection and handles quotes in names safely.
"""
import sqlite3
import pandas as pd

DB_PATH = "distributor.db"

def get_county_report(county, start_date, end_date):
    """Return summary per product for one county + date range.

    Args:
        county: e.g. 'Mombasa'
        start_date: 'YYYY-MM-DD' e.g. '2026-11-01'
        end_date: 'YYYY-MM-DD' e.g. '2026-11-30'

    Returns:
        DataFrame with: product, total_orders, total_quantity, total_revenue_kes
        Empty DataFrame (with columns) if no results.
    """
    sql = """
        SELECT
            product,
            COUNT(*) AS total_orders,
            SUM(quantity) AS total_quantity,
            SUM(quantity * unit_price) AS total_revenue_kes
        FROM orders
        WHERE county = ?
          AND order_date BETWEEN ? AND ?
        GROUP BY product
        ORDER BY total_revenue_kes DESC
    """
    con = sqlite3.connect(DB_PATH)
    try:
        # params passed separately - sqlite escapes them, no string formatting
        df = pd.read_sql_query(sql, con, params=(county, start_date, end_date))
    finally:
        con.close()

    if df.empty:
        print(f"No results found for county='{county}' between {start_date} and {end_date}.")
    return df


if __name__ == "__main__":
    tests = [
        ("Mombasa", "2026-11-01", "2026-11-30"),
        ("Nairobi", "2026-11-01", "2026-11-15"),
        ("Kisumu", "2026-11-01", "2026-11-30"),
        ("Isiolo", "2026-12-01", "2026-12-31"),  # no results case
    ]
    for county, start, end in tests:
        print("\n" + "=" * 65)
        print(f"get_county_report({county!r}, {start!r}, {end!r})")
        print("=" * 65)
        result = get_county_report(county, start, end)
        print(result.to_string(index=False))

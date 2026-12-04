Nairobi Distributor - Automated County Report
Problem
Operations team opens a DB tool every week and types SQL manually. Slow, error-prone, different results each time.

Solution
One Python function anyone can run on any machine:

get_county_report(county, start_date, end_date)
No SQL typing. Just county + dates.

How to Run
pip install pandas
python county_report.py
# or in your own code:
from county_report import get_county_report
df = get_county_report("Mombasa", "2026-11-01", "2026-11-30")
print(df)
Example Call + Output
get_county_report("Mombasa", "2026-11-01", "2026-11-30")
Output:

          product  total_orders  total_quantity  total_revenue_kes
       Sugar 50kg             2             115             437000.0
Maize Flour 10kg             1             120             174000.0
       Rice 50kg             2              63             201600.0
  Tea Leaves 5kg             1              60              72000.0
Cooking Oil 20L             1              18              81000.0
get_county_report("Nairobi", "2026-11-01", "2026-11-15")
Output:

          product  total_orders  total_quantity  total_revenue_kes
       Sugar 50kg             1              50             190000.0
       Rice 50kg             2              88             281600.0
Maize Flour 10kg             1              90             130500.0
Cooking Oil 20L             1              25             112500.0
  Tea Leaves 5kg             1              70              84000.0
get_county_report("Kisumu", "2026-11-01", "2026-11-30")
Output:

          product  total_orders  total_quantity  total_revenue_kes
       Sugar 50kg             1              45             171000.0
Cooking Oil 20L             1              20              90000.0
Maize Flour 10kg             1              70             101500.0
       Rice 50kg             1              22              70400.0
No-results case
get_county_report("Isiolo", "2026-12-01", "2026-12-31")
Output:

No results found for county='Isiolo' between 2026-12-01 and 2026-12-31.
Empty DataFrame
Columns: [product, total_orders, total_quantity, total_revenue_kes]
It does NOT crash - it prints a friendly message and returns an empty DataFrame.

Why Parameterized Query? (?)
# SAFE - do this:
pd.read_sql_query("... WHERE county = ? AND order_date BETWEEN ? AND ?", con, params=(county, start, end))

# UNSAFE - never do this:
# f"SELECT ... WHERE county = '{county}'"  # SQL injection, breaks on quotes
? placeholders let SQLite escape inputs safely. If someone passes Mombasa'; DROP TABLE orders;-- it is treated as a county name, not as code.

Files
county_report.py - the function + 4 tests (3 real + 1 no-results)
distributor.db - SQLite DB (same 24 orders as previous project)
Pricing Note - Value of Automating vs Manual
Manual: 45 minutes every Monday x 52 weeks = ~39 hours/year of senior staff time, plus typos, plus different numbers each week when someone types the query differently.

Automating: Monday report in 5 seconds, same numbers every time, anyone can run it, no SQL knowledge needed.

Value to client: Saves ~39 hours/year + removes Monday errors + makes the report trustworthy. At KES 1,500/hour staff cost, that's ~KES 58,500/year in time saved alone, before counting better decisions from correct numbers.

What I would charge: Setup KES 20,000 - 30,000 to build + train, then KES 5,000 - 8,000/month support. It pays for itself in under 2 months.


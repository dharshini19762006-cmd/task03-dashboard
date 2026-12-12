# Task 03 - Management Dashboard

Open `dashboard.html` in any browser (no install, no internet needed).

## Workflow (original -> output)
`retail-sales-raw.csv` (525 rows) -> `build_dashboard.py` cleans it (same rules as Task 01: drop 25 exact duplicates, 10 invalid dates, 8 blank unit_price rows, trim and title-case category) -> 483 clean rows -> grouped by month x region x category -> embedded in `dashboard.html`.

Rebuild: `python build_dashboard.py retail-sales-raw.csv` (needs pandas and `template.html` in the same folder).

## Layout
4 KPI cards (Net sales, Gross margin %, Orders, Return rate), monthly net sales trend, gross margin % by category, net sales by region. Month and region filters with a Reset button. Date range (2026-01-01 to 2026-05-30), units and currency convention are shown on the page.

## Definitions (assumptions)
- Net sales = quantity x unit_price for orders where returned = 0.
- Cost = quantity x unit_cost for kept orders.
- Gross margin % = (net sales - cost) / net sales.
- Return rate = returned orders / orders.
- Currency is not given in the data dictionary, so it is shown as "currency units" (fictional practice data).

## Validation
Evidence screenshots are in the `evidence` folder; results are in `validation-filled.csv`.
1. All filter: net sales 699,180.00 (matches Task 02 total).
2. North filter: net sales 177,930.00.
3. No-data state: month 2026-06 shows the "No data" message.
4. Reset filters: returns to All months and All regions.

## Limitations
The dashboard uses grouped totals, so there is no row-level drill-down. Figures depend on the net sales definition above.
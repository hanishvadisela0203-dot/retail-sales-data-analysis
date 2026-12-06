# Retail Sales Data Analysis

An end-to-end beginner-to-intermediate Data Analyst portfolio project using Python, Pandas, SQL and data visualization.

> **Dataset transparency:** `data/sales_data.csv` is a synthetic dataset generated for this learning project. It does not represent a real retailer or actual customer transactions. Do not describe its results as real-world company performance.

## Project objectives
- Inspect and validate transaction data.
- Calculate sales KPIs such as net sales, order count and average order value.
- Explore sales by month, region, category and product.
- Answer business questions using SQL.
- Present findings through clear charts.

## Technology
Python 3.10+, Pandas, NumPy, Matplotlib, SQLite-compatible SQL, Jupyter Notebook.

## Repository structure
```text
retail-sales-data-analysis/
├── data/
│   └── sales_data.csv
├── notebooks/
│   └── retail_sales_analysis.ipynb
├── src/
│   └── analyze_sales.py
├── sql/
│   └── analysis_queries.sql
├── visualizations/
│   ├── monthly_sales.png
│   ├── sales_by_region.png
│   └── sales_by_category.png
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup in VS Code
1. Install Python 3.10 or later and the VS Code Python extension.
2. Open this folder in VS Code.
3. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
4. Activate it:
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
   - macOS/Linux: `source .venv/bin/activate`
5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
6. Run the analysis:
   ```bash
   python src/analyze_sales.py
   ```
7. Open `notebooks/retail_sales_analysis.ipynb` in VS Code and run cells from top to bottom.

## Dataset dictionary

| Column | Description |
|---|---|
| order_id | Unique transaction identifier |
| order_date | Transaction date |
| customer_id | Synthetic customer identifier |
| region | Sales region |
| category | Product category |
| product | Product name |
| quantity | Units in transaction |
| unit_price | Price per unit in INR |
| discount_pct | Discount rate as decimal |
| payment_method | Payment type |
| gross_sales | Quantity × unit price |
| discount_amount | Gross sales × discount rate |
| net_sales | Gross sales − discount amount |

## SQL practice
The file `sql/analysis_queries.sql` contains example queries for:
- Overall KPIs
- Monthly revenue
- Regional and category performance
- Top products
- Average order value
- Repeat customers
- Payment method mix

To run these queries, import the CSV into a SQLite table named `sales` using a database client or Python.

## Visualizations
The `visualizations/` folder contains preview charts. Running the Python script generates updated charts and summary CSVs.

## Business insights
After running the analysis, document the actual results here:
- Highest-sales month: _Fill from your output._
- Highest-sales region: _Fill from your output._
- Highest-sales category: _Fill from your output._
- Top product: _Fill from your output._
- One recommendation supported by the data: _Explain your reasoning._

## Limitations and next steps
- Synthetic data is useful for practising the workflow but cannot support claims about actual retail markets.
- The sample is not designed to establish causation or forecast future demand.
- Possible extensions: Power BI dashboard, customer segmentation, cohort analysis and a documented real public dataset.

## Author
Add your name, LinkedIn profile and GitHub profile here before publishing.

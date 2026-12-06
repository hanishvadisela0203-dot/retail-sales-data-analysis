-- Retail Sales Analysis | SQLite-compatible SQL
-- Load data/sales_data.csv into a table named sales before running.

-- 1. Total sales, orders and units sold
SELECT ROUND(SUM(net_sales), 2) AS total_net_sales,
       COUNT(DISTINCT order_id) AS total_orders,
       SUM(quantity) AS units_sold
FROM sales;

-- 2. Monthly sales trend
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(net_sales), 2) AS net_sales
FROM sales
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month;

-- 3. Sales by region
SELECT region, ROUND(SUM(net_sales), 2) AS net_sales
FROM sales
GROUP BY region
ORDER BY net_sales DESC;

-- 4. Category performance
SELECT category, ROUND(SUM(net_sales), 2) AS net_sales,
       SUM(quantity) AS units_sold
FROM sales
GROUP BY category
ORDER BY net_sales DESC;

-- 5. Top 10 products by revenue
SELECT product, ROUND(SUM(net_sales), 2) AS net_sales
FROM sales
GROUP BY product
ORDER BY net_sales DESC
LIMIT 10;

-- 6. Average order value
SELECT ROUND(SUM(net_sales) / COUNT(DISTINCT order_id), 2) AS average_order_value
FROM sales;

-- 7. Repeat customers (customers with more than one order)
SELECT customer_id, COUNT(DISTINCT order_id) AS order_count
FROM sales
GROUP BY customer_id
HAVING COUNT(DISTINCT order_id) > 1
ORDER BY order_count DESC;

-- 8. Payment method mix
SELECT payment_method, COUNT(*) AS transactions,
       ROUND(SUM(net_sales), 2) AS net_sales
FROM sales
GROUP BY payment_method
ORDER BY transactions DESC;

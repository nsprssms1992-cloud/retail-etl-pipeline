USE retail_db;

-- 1. Total Revenue
SELECT SUM(price * qty) AS total_revenue FROM orders;

-- 2. Sales by City
SELECT city, COUNT(*) AS total_orders, SUM(price * qty) AS city_revenue
FROM orders
GROUP BY city
ORDER BY city_revenue DESC;

-- 3. Top Products
SELECT product, SUM(qty) AS total_qty, SUM(price * qty) AS product_revenue
FROM orders
GROUP BY product
ORDER BY product_revenue DESC;

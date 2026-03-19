
-- Top revenue by category
SELECT category, SUM(total_sales) AS revenue
FROM sales_data
GROUP BY category
ORDER BY revenue DESC;

-- Top selling products
SELECT product, SUM(quantity) AS total_quantity
FROM sales_data
GROUP BY product
ORDER BY total_quantity DESC;

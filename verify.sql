-- 1. Verify total loaded row count (Expected: 4)
SELECT COUNT(*) AS total_loaded_rows
FROM clean_sales;

-- 2. Inspect PostgreSQL column names and data types
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'clean_sales'
ORDER BY ordinal_position;

-- 3. Preview all cleaned records
SELECT *
FROM clean_sales
ORDER BY order_id;

-- 4. Audit for NULL values across key columns (Expected: all 0s)
SELECT
    SUM(CASE WHEN order_id IS NULL THEN 1 ELSE 0 END) AS null_order_ids,
    SUM(CASE WHEN city IS NULL THEN 1 ELSE 0 END) AS null_cities,
    SUM(CASE WHEN unit_price IS NULL THEN 1 ELSE 0 END) AS null_prices,
    SUM(CASE WHEN total_amount IS NULL THEN 1 ELSE 0 END) AS null_totals
FROM clean_sales;

-- 5. Business verification query: Revenue summary by category
SELECT
    category,
    COUNT(order_id) AS order_count,
    SUM(quantity) AS units_sold,
    ROUND(SUM(total_amount)::numeric, 2) AS total_revenue
FROM clean_sales
GROUP BY category
ORDER BY total_revenue DESC;
-- ============================================================
-- Enterprise Retail Data Warehouse - DDL Scripts
-- ============================================================

-- 1. Customers Dimension Table
CREATE TABLE IF NOT EXISTS dim_customers (
    cust_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    city VARCHAR(50),
    state VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Products Dimension Table
CREATE TABLE IF NOT EXISTS dim_products (
    prod_id INT PRIMARY KEY,
    product_category VARCHAR(50),
    price DECIMAL(10,2),
    is_active BOOLEAN DEFAULT TRUE
);

-- 3. Transformed Retail Transactions Fact Table
CREATE TABLE IF NOT EXISTS fact_retail_sales (
    transaction_id SERIAL PRIMARY KEY,
    cust_id INT REFERENCES dim_customers(cust_id),
    prod_id INT REFERENCES dim_products(prod_id),
    processed_at TIMESTAMP,
    inserted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Sample Analytical Query
SELECT 
    c.city,
    p.product_category,
    COUNT(f.transaction_id) AS total_orders
FROM fact_retail_sales f
JOIN dim_customers c ON f.cust_id = c.cust_id
JOIN dim_products p ON f.prod_id = p.prod_id
GROUP BY c.city, p.product_category
ORDER BY total_orders DESC;
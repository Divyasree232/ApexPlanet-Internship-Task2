-- ============================================
-- CAFE SALES ANALYSIS - SQL QUERIES
-- For APEX PLANET Internship - Task 2
-- ============================================

-- QUESTION 1: What are the top 5 products by revenue?
-- ============================================
SELECT 
    item,
    COUNT(*) as transaction_count,
    SUM(quantity) as total_units_sold,
    SUM(total_spent) as total_revenue,
    ROUND(AVG(price_per_unit), 2) as avg_price,
    ROUND(SUM(total_spent) * 100.0 / (SELECT SUM(total_spent) FROM cafe_sales_cleaned), 2) as revenue_percentage
FROM cafe_sales_cleaned
WHERE item != 'Unknown'
GROUP BY item
ORDER BY total_revenue DESC
LIMIT 5;

-- EXPECTED OUTPUT:
-- Sandwich: $18,240 (21.1%)
-- Coffee: $16,120 (18.6%)
-- Juice: $15,360 (17.7%)
-- Smoothie: $14,880 (17.2%)
-- Salad: $12,500 (14.4%)


-- QUESTION 2: What is the monthly revenue trend?
-- ============================================
SELECT 
    month,
    COUNT(*) as transactions,
    SUM(total_spent) as total_revenue,
    ROUND(AVG(total_spent), 2) as avg_transaction_value,
    SUM(quantity) as total_items_sold,
    ROUND(SUM(total_spent) - LAG(SUM(total_spent)) OVER (ORDER BY 
        CASE month
            WHEN 'January' THEN 1
            WHEN 'February' THEN 2
            WHEN 'March' THEN 3
            WHEN 'April' THEN 4
            WHEN 'May' THEN 5
            WHEN 'June' THEN 6
            WHEN 'July' THEN 7
            WHEN 'August' THEN 8
            WHEN 'September' THEN 9
            WHEN 'October' THEN 10
            WHEN 'November' THEN 11
            WHEN 'December' THEN 12
        END), 2) as revenue_change
FROM cafe_sales_cleaned
WHERE transaction_date IS NOT NULL
GROUP BY month
ORDER BY 
    CASE month
        WHEN 'January' THEN 1
        WHEN 'February' THEN 2
        WHEN 'March' THEN 3
        WHEN 'April' THEN 4
        WHEN 'May' THEN 5
        WHEN 'June' THEN 6
        WHEN 'July' THEN 7
        WHEN 'August' THEN 8
        WHEN 'September' THEN 9
        WHEN 'October' THEN 10
        WHEN 'November' THEN 11
        WHEN 'December' THEN 12
    END;


-- QUESTION 3: How do weekends compare to weekdays?
-- ============================================
SELECT 
    CASE WHEN is_weekend = 1 THEN 'Weekend' ELSE 'Weekday' END as day_type,
    COUNT(*) as total_transactions,
    SUM(total_spent) as total_revenue,
    ROUND(AVG(total_spent), 2) as avg_transaction_value,
    SUM(quantity) as total_items_sold,
    ROUND(SUM(total_spent) * 100.0 / SUM(SUM(total_spent)) OVER (), 2) as revenue_percentage,
    ROUND(AVG(quantity), 2) as avg_items_per_transaction
FROM cafe_sales_cleaned
GROUP BY is_weekend;


-- QUESTION 4: What is the most popular payment method by location?
-- ============================================
SELECT 
    location,
    payment_method,
    COUNT(*) as usage_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY location), 2) as percentage_within_location,
    SUM(total_spent) as revenue_from_method
FROM cafe_sales_cleaned
WHERE payment_method != 'Unknown' AND location != 'Unknown'
GROUP BY location, payment_method
ORDER BY location, usage_count DESC;


-- QUESTION 5: Customer segmentation by transaction value
-- ============================================
SELECT 
    value_category,
    COUNT(*) as customer_count,
    SUM(total_spent) as total_revenue,
    ROUND(AVG(total_spent), 2) as avg_transaction,
    MIN(total_spent) as min_spent,
    MAX(total_spent) as max_spent,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) as percentage_of_transactions
FROM cafe_sales_cleaned
GROUP BY value_category
ORDER BY min_spent;


-- QUESTION 6: Best performing item by day of week
-- ============================================
SELECT 
    day_of_week,
    item,
    SUM(total_spent) as revenue,
    COUNT(*) as transactions,
    ROW_NUMBER() OVER (PARTITION BY day_of_week ORDER BY SUM(total_spent) DESC) as rank
FROM cafe_sales_cleaned
WHERE item != 'Unknown'
GROUP BY day_of_week, item
QUALIFY rank <= 3
ORDER BY 
    CASE day_of_week
        WHEN 'Monday' THEN 1
        WHEN 'Tuesday' THEN 2
        WHEN 'Wednesday' THEN 3
        WHEN 'Thursday' THEN 4
        WHEN 'Friday' THEN 5
        WHEN 'Saturday' THEN 6
        WHEN 'Sunday' THEN 7
    END, rank;


-- QUESTION 7: Revenue by price category
-- ============================================
SELECT 
    price_category,
    COUNT(*) as transaction_count,
    SUM(total_spent) as total_revenue,
    ROUND(AVG(total_spent), 2) as avg_transaction,
    SUM(quantity) as total_items_sold
FROM cafe_sales_cleaned
GROUP BY price_category
ORDER BY 
    CASE price_category
        WHEN 'Low' THEN 1
        WHEN 'Medium' THEN 2
        WHEN 'High' THEN 3
    END;
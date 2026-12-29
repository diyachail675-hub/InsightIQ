-- INSIGHTIQ: SALES DATA ANALYSIS
-- Dataset: Global Superstore
-- Database: insightiq
-- Table: sales

USE insightiq;

-- 1. Display total records
SELECT COUNT(*) AS Total_Records
FROM sales;

-- 2. Total Sales
SELECT SUM(Sales) AS Total_Sales
FROM sales;

-- 3. Total Profit
SELECT SUM(Profit) AS Total_Profit
FROM sales;

-- 4. Unique Orders
SELECT COUNT(DISTINCT `Order ID`) AS Total_Orders
FROM sales;

-- 5. Sales by Category
SELECT Category, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;

-- 6. Profit by Category
SELECT Category, SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Category
ORDER BY Total_Profit DESC;

-- 7. Sales by Region
SELECT Region, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;

-- 8. Sales by Customer Segment
SELECT Segment, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Segment
ORDER BY Total_Sales DESC;

-- 9. Monthly Sales Trend
SELECT
    YEAR(`Order Date`) AS Order_Year,
    MONTH(`Order Date`) AS Order_Month,
    SUM(Sales) AS Monthly_Sales
FROM sales
GROUP BY YEAR(`Order Date`), MONTH(`Order Date`)
ORDER BY Order_Year, Order_Month;

-- 10. Top 10 Customers by Sales
SELECT `Customer Name`, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY `Customer Name`
ORDER BY Total_Sales DESC
LIMIT 10;

-- 11. Top 10 Products by Sales
SELECT `Product Name`, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY `Product Name`
ORDER BY Total_Sales DESC
LIMIT 10;

-- 12. Sales and Profit by Ship Mode
SELECT
    `Ship Mode`,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY `Ship Mode`
ORDER BY Total_Sales DESC;
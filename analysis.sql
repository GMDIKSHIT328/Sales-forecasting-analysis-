-- Total sales
SELECT SUM(Sales) AS Total_Sales
FROM sales;

-- Total orders
SELECT COUNT(DISTINCT InvoiceNo) AS Total_Orders
FROM sales;

-- Total customers
SELECT COUNT(DISTINCT CustomerID) AS Total_Customers
FROM sales;

-- Monthly sales
SELECT
    EXTRACT(YEAR FROM InvoiceDate) AS Year,
    EXTRACT(MONTH FROM InvoiceDate) AS Month,
    SUM(Sales) AS Monthly_Sales
FROM sales
GROUP BY
    EXTRACT(YEAR FROM InvoiceDate),
    EXTRACT(MONTH FROM InvoiceDate)
ORDER BY Year, Month;

-- Top 10 products
SELECT
    Description,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Description
ORDER BY Total_Sales DESC
LIMIT 10;

-- Sales by country
SELECT
    Country,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Country
ORDER BY Total_Sales DESC;

-- Average order value
SELECT
    SUM(Sales) / COUNT(DISTINCT InvoiceNo) AS Average_Order_Value
FROM sales;

-- Monthly orders
SELECT
    EXTRACT(YEAR FROM InvoiceDate) AS Year,
    EXTRACT(MONTH FROM InvoiceDate) AS Month,
    COUNT(DISTINCT InvoiceNo) AS Orders
FROM sales
GROUP BY
    EXTRACT(YEAR FROM InvoiceDate),
    EXTRACT(MONTH FROM InvoiceDate)
ORDER BY Year, Month;

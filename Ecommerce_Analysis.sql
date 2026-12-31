create database ecommerce_project;
USE ecommerce_project;

CREATE TABLE sales (
    Order_ID VARCHAR(20) PRIMARY KEY,
    Order_Date DATE,
    Customer_Name VARCHAR(50),
    Product VARCHAR(50),
    Category VARCHAR(50),
    Region VARCHAR(30),
    Quantity INT,
    Unit_Price DECIMAL(10,2),
    Unit_Cost DECIMAL(10,2)
);
USE ecommerce_project;

SELECT COUNT(*) AS Total_Records
FROM sales;
SELECT * FROM sales
LIMIT 10;
SELECT 
    SUM(Quantity * Unit_Price) AS Total_Sales
FROM sales;
SELECT 
    SUM(Quantity * (Unit_Price - Unit_Cost)) AS Total_Profit
FROM sales;
SELECT 
    COUNT(*) AS Total_Orders
FROM sales;
SELECT
    ROUND(SUM(Quantity * Unit_Price) / COUNT(*), 2) AS Average_Order_Value
FROM sales;
SELECT
    Category,
    SUM(Quantity * Unit_Price) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;
SELECT
    Region,
    ROUND(SUM(Quantity * Unit_Price), 2) AS Total_Sales
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;
SELECT
    DATE_FORMAT(Order_Date, '%Y-%m') AS Sales_Month,
    ROUND(SUM(Quantity * Unit_Price), 2) AS Monthly_Sales
FROM sales
GROUP BY Sales_Month
ORDER BY Sales_Month;
SELECT
    Customer_Name,
    ROUND(SUM(Quantity * Unit_Price), 2) AS Total_Purchase
FROM sales
GROUP BY Customer_Name
ORDER BY Total_Purchase DESC
LIMIT 10;
SELECT
    Product,
    SUM(Quantity) AS Total_Quantity_Sold,
    ROUND(SUM(Quantity * Unit_Price), 2) AS Total_Sales
FROM sales
GROUP BY Product
ORDER BY Total_Quantity_Sold DESC
LIMIT 10;
SELECT
    Category,
    ROUND(
        SUM(Quantity * (Unit_Price - Unit_Cost)), 2
    ) AS Total_Profit
FROM sales
GROUP BY Category
ORDER BY Total_Profit DESC;
SELECT
    Region,
    ROUND(
        SUM(Quantity * (Unit_Price - Unit_Cost)), 2
    ) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Profit DESC;
SELECT
    Order_ID,
    Customer_Name,
    Region,
    ROUND(Quantity * Unit_Price, 2) AS Order_Value
FROM sales
WHERE Quantity * Unit_Price > 5000
ORDER BY Order_Value DESC;
SELECT
    Customer_Name,
    SUM(Quantity * Unit_Price) AS Total_Purchase,
    CASE
        WHEN SUM(Quantity * Unit_Price) >= 15000 THEN 'High Value'
        WHEN SUM(Quantity * Unit_Price) >= 7000 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS Customer_Segment
FROM sales
GROUP BY Customer_Name
ORDER BY Total_Purchase DESC;
SELECT
    Product,
    Total_Sales,
    RANK() OVER (ORDER BY Total_Sales DESC) AS Sales_Rank
FROM (
    SELECT
        Product,
        SUM(Quantity * Unit_Price) AS Total_Sales
    FROM sales
    GROUP BY Product
) AS Product_Sales;
SELECT
    DATE(Order_Date) AS Sales_Date,
    ROUND(SUM(Quantity * Unit_Price), 2) AS Daily_Sales
FROM sales
GROUP BY DATE(Order_Date)
ORDER BY Sales_Date;
SELECT
    Region,
    SUM(Quantity) AS Total_Quantity,
    ROUND(AVG(Quantity), 2) AS Average_Quantity
FROM sales
GROUP BY Region
ORDER BY Total_Quantity DESC;
SELECT
    Category,
    ROUND(
        SUM(Quantity * (Unit_Price - Unit_Cost)), 2
    ) AS Total_Profit,
    ROUND(
        SUM(Quantity * (Unit_Price - Unit_Cost))
        / SUM(Quantity * Unit_Price) * 100, 2
    ) AS Profit_Margin_Percentage
FROM sales
GROUP BY Category
ORDER BY Profit_Margin_Percentage DESC;
SELECT
    Customer_Name,
    COUNT(Order_ID) AS Total_Orders,
    ROUND(SUM(Quantity * Unit_Price), 2) AS Total_Purchase
FROM sales
GROUP BY Customer_Name
HAVING COUNT(Order_ID) > 1
ORDER BY Total_Orders DESC;
SELECT
    COUNT(*) AS Total_Orders,

    SUM(Quantity) AS Total_Quantity_Sold,

    ROUND(SUM(Quantity * Unit_Price), 2) AS Total_Sales,

    ROUND(
        SUM(Quantity * (Unit_Price - Unit_Cost)), 2
    ) AS Total_Profit,

    ROUND(
        SUM(Quantity * Unit_Price) / COUNT(*), 2
    ) AS Average_Order_Value

FROM sales;

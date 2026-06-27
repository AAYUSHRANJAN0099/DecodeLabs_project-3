SELECT * FROM orders LIMIT 10;

SELECT Product,
SUM(TotalPrice)
FROM orders
GROUP BY Product;

SELECT AVG(TotalPrice)
FROM orders;

SELECT *
FROM orders
WHERE orderStatus='Delivered';





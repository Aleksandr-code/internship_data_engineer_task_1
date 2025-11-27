CREATE TABLE `books_summary_years_count_avgprice`(
	`year` varchar(4) DEFAULT NULL,
	`book_count` int(12) DEFAULT NULL,
	`avg_price` DECIMAL(12,2) DEFAULT NULL
);

INSERT INTO `books_summary_years_count_avgprice` (`year`, `book_count`, `avg_price`)
SELECT 
	`year`, 
	COUNT(*) as 'book_count',
	ROUND(
		AVG(
			CASE 
				WHEN LEFT(price, 1) = '€' THEN SUBSTRING(price, 2) * 1.2
				WHEN LEFT(price, 1) = '$' THEN SUBSTRING(price, 2)
			END
		), 
	2) as 'avg_price'
FROM books GROUP BY `year` ORDER BY `year` DESC;
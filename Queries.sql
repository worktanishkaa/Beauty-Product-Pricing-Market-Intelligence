SELECT
    category,
    COUNT(*) AS total_products,
    SUM(price IS NULL) AS missing_prices
FROM cosmetics_products_fixed
GROUP BY category
ORDER BY missing_prices DESC;

SELECT
    category,
    COUNT(*) AS total_products
FROM cosmetics_products
GROUP BY category
ORDER BY total_products DESC;
SELECT COUNT(DISTINCT product_name) AS unique_products
FROM cosmetics_products;
SELECT
    COUNT(*) AS duplicate_groups,
    SUM(row_count - 1) AS extra_duplicate_rows


SELECT
    brand,
    COUNT(*) AS total_products
FROM cosmetics_products_fixed
WHERE brand IS NOT NULL
GROUP BY brand
ORDER BY total_products DESC
LIMIT 15;

SELECT
    brand,
    COUNT(rating) AS rated_products,
    ROUND(AVG(rating), 2) AS average_rating
FROM cosmetics_products_fixed
WHERE brand IS NOT NULL
GROUP BY brand
HAVING COUNT(rating) >= 5
ORDER BY average_rating DESC
LIMIT 15;

SELECT
    brand,
    SUM(noofratings) AS total_reviews
FROM cosmetics_products_fixed
WHERE brand IS NOT NULL
GROUP BY brand
ORDER BY total_reviews DESC
LIMIT 15;

SELECT
    website,
    COUNT(*) AS total_products
FROM cosmetics_products_fixed
GROUP BY website
ORDER BY total_products DESC;

SELECT
    website,
    COUNT(*) AS total_products,
    SUM(CASE WHEN price IS NULL THEN 1 ELSE 0 END) AS missing_prices
FROM cosmetics_products_fixed
GROUP BY website
ORDER BY missing_prices DESC;

SELECT
    subcategory,
    COUNT(*) AS total_products
FROM cosmetics_products_fixed
WHERE subcategory IS NOT NULL
GROUP BY subcategory
ORDER BY total_products DESC;

SELECT
    subcategory,
    COUNT(price) AS priced_products,
    ROUND(AVG(price), 2) AS average_price,
    MIN(price) AS minimum_price,
    MAX(price) AS maximum_price
FROM cosmetics_products_fixed
WHERE subcategory IS NOT NULL
GROUP BY subcategory
ORDER BY average_price DESC;

WITH ranked_prices AS (
    SELECT
        subcategory,
        price,
        ROW_NUMBER() OVER (
            PARTITION BY subcategory
            ORDER BY price
        ) AS row_num,
        COUNT(*) OVER (
            PARTITION BY subcategory
        ) AS total_count
    FROM cosmetics_products_fixed
    WHERE subcategory IS NOT NULL
      AND price IS NOT NULL
)
SELECT
    subcategory,
    ROUND(AVG(price), 2) AS median_price
FROM ranked_prices
WHERE row_num IN (
    FLOOR((total_count + 1) / 2),
    FLOOR((total_count + 2) / 2)
)
GROUP BY subcategory
HAVING COUNT(*) >= 2
ORDER BY median_price DESC
LIMIT 10;

SELECT
    subcategory,
    COUNT(rating) AS rated_products,
    ROUND(AVG(rating), 2) AS average_rating
FROM cosmetics_products_fixed
WHERE subcategory IS NOT NULL
GROUP BY subcategory
HAVING COUNT(rating) >= 5
ORDER BY average_rating DESC;

SELECT
    rating,
    COUNT(*) AS total_products
FROM cosmetics_products_fixed
WHERE rating IS NOT NULL
GROUP BY rating
ORDER BY rating DESC;

SELECT
    product_name,
    brand,
    website,
    rating,
    noofratings
FROM cosmetics_products_fixed
WHERE noofratings IS NOT NULL
ORDER BY noofratings DESC
LIMIT 15;

SELECT
    product_name,
    brand,
    website,
    rating,
    noofratings
FROM cosmetics_products_fixed
WHERE rating >= 4.5
  AND noofratings >= 100
ORDER BY rating DESC, noofratings DESC
LIMIT 20;

SELECT
    p.product_name,
    p.brand,
    p.category,
    p.price
FROM cosmetics_products_fixed AS p
JOIN (
    SELECT
        category,
        AVG(price) AS avg_category_price
    FROM cosmetics_products_fixed
    WHERE price IS NOT NULL
    GROUP BY category
) AS c
ON p.category = c.category
WHERE p.price > c.avg_category_price
ORDER BY p.price DESC
LIMIT 20;

WITH ranked_products AS (
    SELECT
        product_name,
        brand,
        category,
        price,
        DENSE_RANK() OVER (
            PARTITION BY category
            ORDER BY price DESC
        ) AS price_rank
    FROM cosmetics_products_fixed
    WHERE price IS NOT NULL
)
SELECT *
FROM ranked_products
WHERE price_rank <= 3
ORDER BY category, price_rank;

SELECT
    brand,
    ROUND(AVG(price), 2) AS average_price,
    CASE
        WHEN AVG(price) >= 5000 THEN 'Premium'
        WHEN AVG(price) >= 2000 THEN 'Mid-Range'
        ELSE 'Budget'
    END AS price_segment
FROM cosmetics_products_fixed
WHERE brand IS NOT NULL
  AND price IS NOT NULL
GROUP BY brand
HAVING COUNT(price) >= 5
ORDER BY average_price DESC;

SELECT
    website,
    COUNT(*) AS total_products,
    SUM(CASE WHEN price IS NULL THEN 1 ELSE 0 END) AS missing_prices,
    ROUND(
        SUM(CASE WHEN price IS NULL THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS missing_price_percentage
FROM cosmetics_products_fixed
GROUP BY website
ORDER BY missing_price_percentage DESC;

SELECT
    brand,
    ROUND(AVG(price), 2) AS average_price,
    CASE
        WHEN AVG(price) >= 5000 THEN 'Premium'
        WHEN AVG(price) >= 2000 THEN 'Mid-Range'
        ELSE 'Budget'
    END AS price_segment
FROM cosmetics_products_fixed
WHERE brand IS NOT NULL
  AND price IS NOT NULL
GROUP BY brand
HAVING COUNT(price) >= 5
ORDER BY average_price DESC;

SELECT
    website,
    COUNT(*) AS total_products,
    SUM(
        CASE
            WHEN price IS NULL THEN 1
            ELSE 0
        END
    ) AS missing_prices,
    ROUND(
        SUM(CASE WHEN price IS NULL THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS missing_price_percentage
FROM cosmetics_products_fixed
GROUP BY website
ORDER BY missing_price_percentage DESC;

SELECT
    brand,
    COUNT(noofratings) AS products_with_reviews,
    ROUND(AVG(noofratings), 0) AS average_reviews_per_product,
    SUM(noofratings) AS total_reviews
FROM cosmetics_products_fixed
WHERE brand IS NOT NULL
  AND noofratings IS NOT NULL
GROUP BY brand
HAVING COUNT(noofratings) >= 5
ORDER BY average_reviews_per_product DESC
LIMIT 15;

SELECT
    product_name,
    brand,
    category,
    website,
    price,
    rating,
    noofratings
FROM cosmetics_products_fixed
WHERE price IS NOT NULL
  AND rating IS NOT NULL
  AND price > 5000
  AND rating < 3.5
ORDER BY price DESC
LIMIT 20;

SELECT
    MIN(price) AS minimum_price,
    MAX(price) AS maximum_price,
    MIN(rating) AS minimum_rating,
    MAX(rating) AS maximum_rating,
    MIN(noofratings) AS minimum_reviews,
    MAX(noofratings) AS maximum_reviews
FROM cosmetics_products_fixed;
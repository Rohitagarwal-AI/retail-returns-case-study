-- SQLite-compatible queries.
-- A row represents one purchased item. Return rate = returned items / all items.

-- Return rate by category.
SELECT
    category,
    COUNT(*) AS items,
    SUM(returned) AS returned_items,
    ROUND(100.0 * SUM(returned) / COUNT(*), 2) AS return_rate_pct
FROM return_items
GROUP BY category
ORDER BY category;

-- Return rate by region.
SELECT
    region,
    COUNT(*) AS items,
    SUM(returned) AS returned_items,
    ROUND(100.0 * SUM(returned) / COUNT(*), 2) AS return_rate_pct
FROM return_items
GROUP BY region
ORDER BY region;

-- Reason mix among returned items. Reasons have no non-return denominator,
-- so this is a share of returns, not a return rate by reason.
SELECT
    return_reason,
    COUNT(*) AS returned_items,
    ROUND(
        100.0 * COUNT(*) / (SELECT COUNT(*) FROM return_items WHERE returned = 1),
        2
    ) AS share_of_returns_pct
FROM return_items
WHERE returned = 1
GROUP BY return_reason
ORDER BY return_reason;

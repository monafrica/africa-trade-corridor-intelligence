-- Country-level indicators for 2023.
-- NULL means data is unavailable, not zero.

SELECT
    country,
    year,
    ROUND(trade_pct_gdp, 1) AS trade_pct_gdp,
    ROUND(internet_users_pct, 1) AS internet_users_pct,
    ROUND(lpi_overall, 2) AS lpi_overall
FROM public.worldbank_indicators
WHERE year = 2023
ORDER BY country;

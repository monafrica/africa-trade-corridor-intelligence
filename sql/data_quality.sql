-- Count available indicator values by country, 2015–2023.
SELECT
    country,
    COUNT(*) AS years,
    COUNT(trade_pct_gdp) AS trade_values,
    COUNT(internet_users_pct) AS internet_values,
    COUNT(lpi_overall) AS lpi_values
FROM public.worldbank_indicators
GROUP BY country
ORDER BY country;

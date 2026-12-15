SELECT DISTINCT ON (country)
    country,
    year AS lpi_year,
    ROUND(lpi_overall, 2) AS lpi_score
FROM public.worldbank_indicators
WHERE lpi_overall IS NOT NULL
ORDER BY country, year DESC;

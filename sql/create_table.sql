-- PostgreSQL table for the World Bank dataset.
-- Run once in a new database before importing the CSV.

CREATE TABLE public.worldbank_indicators (
    iso3 TEXT,
    country TEXT,
    year INTEGER,
    trade_pct_gdp NUMERIC,
    internet_users_pct NUMERIC,
    lpi_overall NUMERIC
);

# PostgreSQL Analysis

These queries analyze selected World Bank country-level indicators
for 2015–2023.

## Setup

1. Create a PostgreSQL database.
2. Run [create_table.sql](create_table.sql).
3. Import [worldbank_indicators.csv](../data/worldbank_indicators.csv)
   into the table. Select CSV format and enable the header option.
4. Run the analysis queries below.

## Queries

- [Data quality](data_quality.sql): Count available values by country.
- [2023 comparison](country_comparison_2023.sql): Compare indicators
  for the five countries in 2023.
- [Latest LPI](latest_lpi.sql): Show each country's latest available
  Logistics Performance Index value within the dataset.

## Limitations

Missing values are not zero. The latest LPI values may be from different
years. Country-level indicators do not directly measure trade flows or
delays on individual corridors.

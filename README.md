# Project Overview

The goal of this project is to compare New York City yellow taxi trips, daily weather conditions, and daily S&P 500 index values. The analysis focuses on how adverse weather affects taxi traffic (number of trips, trip distance, and tips), and whether there is any observable relationship between stock market performance and the level of tipping.

# Technology Stack

Data storage is implemented in a PostgreSQL database. ETL processes are built with Pentaho Kettle, and data visualization and reporting are created in Microsoft Power BI.

# Data Sources (CSV from Kaggle)

    S&P 500 index daily values:
    https://www.kaggle.com/datasets/andrewmvd/sp-500-stocks?select=sp500_index.csv

    NYC yellow taxi trip data (2016-03):
    https://www.kaggle.com/datasets/elemento/nyc-yellow-taxi-trip-data?select=yellow_tripdata_2016-03.csv

    New York City weather data (2016):
    https://www.kaggle.com/datasets/mathijs/weather-data-in-new-york-city-2016

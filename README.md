# NSE Analytics Dashboard (13-06-26)

This project analyzes the latest National Stock Exchange (NSE) data, processes it, stores it in a SQL database, and visualizes it using a Power BI dashboard.

## Overview

The workflow of this project involves:
1. **Data Collection & Merging**: Fetching the latest data from various NSE indices (Nifty 50, Bank Nifty, Midcap, etc.) available as CSV files and filtering them into a master Excel file (`NSE13-06-26.xlsx`).
2. **Data Cleaning (`main.py`)**: 
   - Reads the master Excel data.
   - Cleans column names and handles missing values.
   - Removes duplicate stock entries.
   - Standardizes data types for percentage change columns.
   - Saves the cleaned dataset back to Excel.
3. **Database Loading (`load.py`)**: 
   - Connects to a PostgreSQL database using SQLAlchemy.
   - Loads the cleaned dataset into a database table named `nse_stocks`.
4. **Dashboard Visualization (`NSE13-06-26.pbix`)**: 
   - A Power BI dashboard connected to the processed data to visualize stock performance, market trends, and key metrics.

## Files Description

- `main.py`: Python script for data cleaning, deduplication, and preprocessing.
- `load.py`: Python script to load the cleaned data into PostgreSQL.
- `NSE13-06-26.xlsx`: The master dataset containing merged and cleaned stock data.
- `NSE13-06-26.pbix`: Power BI dashboard file.
- `*.csv`: Various raw data files for different market indices (`bank nifty.csv`, `largmidcap.csv`, `midcap.csv`, `multi.csv`, `nextnifty50.csv`, `nifty50.csv`, `nifty500.csv`).
- `bg.png`: Background image asset for the dashboard.

## Requirements

- Python 3.x
- `pandas`
- `numpy`
- `sqlalchemy`
- `openpyxl` (for reading/writing Excel files)
- PostgreSQL database
- Power BI Desktop

## Usage

1. **Preprocess Data**: Run `main.py` to clean and preprocess the raw data.
   ```bash
   python main.py
   ```
2. **Load Database**: Ensure your PostgreSQL database is running and credentials are set in `load.py`, then execute:
   ```bash
   python load.py
   ```
3. **View Dashboard**: Open `NSE13-06-26.pbix` in Power BI Desktop and refresh the data source to see the visualizations.

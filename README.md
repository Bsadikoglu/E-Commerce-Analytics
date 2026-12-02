# E-Commerce Analytics Dashboard

## Project Overview

An interactive e-commerce data analytics project designed to analyze sales performance, customer behavior, product performance, and revenue trends using real-world retail transaction data.

## Technologies Used

- Python
- Pandas
- Matplotlib
- SQLite
- SQL
- Jupyter Notebook
- Streamlit

## Dataset

Online Retail Dataset

- Original records: 541,909
- Cleaned positive sales records: 524,878
- Period: December 2010 – December 2011

## Project Features

- Data cleaning and preprocessing
- Sales and revenue analysis
- Country-based sales analysis
- Monthly revenue trends
- Product performance analysis
- Customer segmentation
- SQL database integration
- Interactive dashboard
- Country and date filters
- CSV export

## Key Findings

- Total sales revenue: £10,642,110.80
- Total orders: 19,960
- Identified customers: 4,338
- Total units sold: 5,572,420
- Highest revenue market: United Kingdom
- Highest revenue month: November 2011
- VIP customers represent approximately 6.32% of identified customers and generate 53.91% of identified-customer revenue.

## Customer Segmentation

| Segment | Total Spending |
|---|---|
| VIP | £5,000 or more |
| Regular | £1,000–£4,999.99 |
| Low Spending | Below £1,000 |

## Project Structure

- Sales_Analysis.ipynb — Data analysis
- app.py — Interactive dashboard
- ecommerce.db — SQLite database
- Online_Retail.csv — Source dataset

## Limitations

- Returns are excluded from revenue calculations.
- Customer analysis excludes missing customer IDs.
- December 2011 contains partial monthly data.
- Customer segmentation uses manually defined spending thresholds.
- Three known non-product codes are excluded from dashboard product analysis.

## Project Objective

To demonstrate practical skills in data analytics, SQL, data visualization, business intelligence, and interactive dashboard development.
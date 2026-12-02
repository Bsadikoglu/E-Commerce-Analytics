
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path
from database import create_database

st.set_page_config(
    page_title="E-Commerce Analytics",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    db_path = Path(__file__).parent / "ecommerce.db"
    with sqlite3.connect(db_path) as conn:
        data = pd.read_sql_query("SELECT * FROM sales", conn)

    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])
    return data
create_database()
df = load_data()

st.title("📊 E-Commerce Analytics Dashboard")
st.markdown("Sales and Customer Intelligence")

# Sidebar Filters

st.sidebar.header("🔎 Filters")

countries = sorted(df["Country"].unique())

selected_countries = st.sidebar.multiselect(
    "Select Countries",
    countries,
    default=[]
)

min_date = df["InvoiceDate"].min().date()
max_date = df["InvoiceDate"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered_df = df.copy()

if selected_countries:
    filtered_df = filtered_df[
        filtered_df["Country"].isin(selected_countries)
    ]

if len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        (filtered_df["InvoiceDate"].dt.date >= start_date) &
        (filtered_df["InvoiceDate"].dt.date <= end_date)
    ]

if filtered_df.empty:
    st.warning("No data found for the selected filters.")
    st.stop()

# Key Performance Indicators

total_revenue = filtered_df["Revenue"].sum()
total_orders = filtered_df["InvoiceNo"].nunique()
total_customers = filtered_df["CustomerID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"£{total_revenue / 1000000:.2f}M")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Total Customers", f"{total_customers:,}")
col4.metric("Units Sold", f"{total_quantity:,}")

st.caption(f"Exact Revenue: £{total_revenue:,.2f}")

st.divider()

# Dashboard Tabs

tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Sales Analysis",
    "📦 Product Analysis",
    "👥 Customer Analysis",
    "📋 Dataset"
])

# Sales Analysis

with tab1:

    st.subheader("Monthly Revenue Trend")

    monthly_sales = filtered_df.groupby("Month")["Revenue"].sum()

    st.line_chart(monthly_sales)

    st.subheader("Top 10 Countries by Revenue")

    country_sales = (
        filtered_df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    st.bar_chart(country_sales)

    st.caption(
        "December 2011 contains only the first 9 days."
    )

# Product Analysis

with tab2:

    product_df = filtered_df[
        ~filtered_df["StockCode"].isin(["DOT", "POST", "M"])
    ]

    product_analysis = product_df.groupby("StockCode").agg(
        Description=("Description", "first"),
        Quantity=("Quantity", "sum"),
        Revenue=("Revenue", "sum")
    ).reset_index()

    product_analysis["Product"] = (
        product_analysis["StockCode"].astype(str)
        + " - "
        + product_analysis["Description"].fillna("Unknown")
    )

    st.subheader("Top 10 Products by Quantity")

    top_quantity = product_analysis.nlargest(10, "Quantity")

    st.bar_chart(
        top_quantity.set_index("Product")["Quantity"],
        horizontal=True
    )

    st.subheader("Top 10 Products by Revenue")

    top_revenue = product_analysis.nlargest(10, "Revenue")

    st.bar_chart(
        top_revenue.set_index("Product")["Revenue"],
        horizontal=True
    )

    st.dataframe(
        top_revenue[
            ["StockCode", "Description", "Quantity", "Revenue"]
        ],
        hide_index=True
    )

# Customer Analysis

with tab3:

    customer_df = filtered_df.dropna(subset=["CustomerID"])

    customer_analysis = customer_df.groupby("CustomerID").agg(
        TotalSpending=("Revenue", "sum"),
        TotalOrders=("InvoiceNo", "nunique")
    )

    customer_analysis["AverageOrderValue"] = (
        customer_analysis["TotalSpending"]
        / customer_analysis["TotalOrders"]
    )

    def segment_customer(spending):
        if spending >= 5000:
            return "VIP"
        elif spending >= 1000:
            return "Regular"
        else:
            return "Low Spending"

    customer_analysis["Segment"] = (
        customer_analysis["TotalSpending"]
        .apply(segment_customer)
    )

    st.subheader("Customer Segmentation")

    segment_counts = customer_analysis["Segment"].value_counts()

    st.bar_chart(segment_counts)

    st.subheader("Revenue by Customer Segment")

    segment_revenue = (
        customer_analysis.groupby("Segment")["TotalSpending"].sum()
    )

    st.bar_chart(segment_revenue)

    st.subheader("Top 10 Customers")

    top_customers = (
        customer_analysis.sort_values(
            "TotalSpending", ascending=False
        ).head(10)
    )

    st.dataframe(top_customers.round(2))

# Dataset

with tab4:

    st.subheader("Filtered Dataset")

    st.write(f"Total Records: {len(filtered_df):,}")

    st.dataframe(filtered_df.head(1000))

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Data",
        data=csv,
        file_name="filtered_sales.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "E-Commerce Analytics | Python • Pandas • SQLite • Streamlit"
)

st.caption(
    "Positive sales only. Returns are excluded. "
    "Customer analysis excludes missing customer IDs. "
    "Customer segments depend on spending in the selected period. "
    "Product analysis excludes three known non-product codes."
)

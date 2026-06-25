import streamlit as st
import pandas as pd
import plotly.express as px

# ===================================
# PAGE CONFIG
# ===================================

st.set_page_config(
    page_title="Sales Order Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# ===================================
# LOAD DATA
# ===================================

@st.cache_data
def load_data():
    df = pd.read_csv("Sales_csv.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    return df

sales_df = load_data()

# ===================================
# TITLE
# ===================================

st.title("📊 Sales Order Analysis Dashboard")
st.markdown("### SAP ABAP on HANA Inspired Analytics Project")

# ===================================
# KPI SECTION
# ===================================

total_sales = sales_df["Sales"].sum()
total_profit = sales_df["Profit"].sum()
total_orders = sales_df["Order ID"].nunique()
total_customers = sales_df["Customer Name"].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Sales", f"${total_sales:,.0f}")

with col2:
    st.metric("Total Profit", f"${total_profit:,.0f}")

with col3:
    st.metric("Total Orders", total_orders)

with col4:
    st.metric("Total Customers", total_customers)

# ===================================
# SIDEBAR FILTER
# ===================================

st.sidebar.header("Filters")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=sales_df["Region"].unique(),
    default=sales_df["Region"].unique()
)

filtered_df = sales_df[
    sales_df["Region"].isin(selected_region)
]

# ===================================
# REGION SALES
# ===================================

st.subheader("Region Wise Sales")

region_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    title="Sales by Region"
)

st.plotly_chart(fig1, use_container_width=True)

# ===================================
# CATEGORY SALES
# ===================================

st.subheader("Category Wise Sales")

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

fig2 = px.pie(
    category_sales,
    names="Category",
    values="Sales",
    title="Sales Contribution by Category"
)

st.plotly_chart(fig2, use_container_width=True)

# ===================================
# TOP CUSTOMERS
# ===================================

st.subheader("Top 10 Customers")

top_customers = (
    filtered_df.groupby("Customer Name")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Sales", ascending=False)
    .head(10)
)

fig3 = px.bar(
    top_customers,
    x="Customer Name",
    y="Sales",
    title="Top Customers by Sales"
)

st.plotly_chart(fig3, use_container_width=True)

# ===================================
# MONTHLY SALES TREND
# ===================================

filtered_df["Month"] = (
    filtered_df["Order Date"]
    .dt.to_period("M")
    .astype(str)
)

monthly_sales = (
    filtered_df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)

st.subheader("Monthly Sales Trend")

fig4 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(fig4, use_container_width=True)

# ===================================
# SALES TABLE
# ===================================

st.subheader("Detailed Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ===================================
# DOWNLOAD BUTTON
# ===================================

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Report",
    data=csv,
    file_name="sales_report.csv",
    mime="text/csv"
)
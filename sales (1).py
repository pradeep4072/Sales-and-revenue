import pandas as pd
import plotly.express as px # type: ignore
import streamlit as st # type: ignore

# Load Excel file
df = pd.read_excel(
    r"C:\Users\Vignesh\OneDrive\Pictures\Desktop\sales and revenue project\Brandon Nichols Sales and Revenue.xlsx"
)

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("Sales & Revenue Analysis Dashboard")

# KPIs
total_sales = df["Sales"].sum()
total_orders = len(df)
total_customers = df["Customer Name"].nunique()
avg_sales = df["Sales"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Customers", total_customers)
col4.metric("Avg Sales", f"${avg_sales:,.2f}")

# Sidebar Filters
st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

# Sales Trend
sales_trend = filtered_df.groupby("Order Date")["Sales"].sum().reset_index()

fig1 = px.line(
    sales_trend,
    x="Order Date",
    y="Sales",
    title="Revenue Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# Sales by Category
cat_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()

fig2 = px.bar(
    cat_sales,
    x="Category",
    y="Sales",
    title="Sales by Category"
)

st.plotly_chart(fig2, use_container_width=True)

# Top Products
top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .nlargest(10)
    .reset_index()
)

fig3 = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Products"
)

st.plotly_chart(fig3, use_container_width=True)

# Sales by Region
region_sales = filtered_df.groupby("Region")["Sales"].sum().reset_index()

fig4 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    title="Sales by Region"
)

st.plotly_chart(fig4, use_container_width=True)

# Sales by Segment
segment_sales = filtered_df.groupby("Segment")["Sales"].sum().reset_index()

fig5 = px.pie(
    segment_sales,
    names="Segment",
    values="Sales",
    title="Sales by Segment"
)

st.plotly_chart(fig1, key="trend")
st.plotly_chart(fig2, key="category")
st.plotly_chart(fig3, key="products")
st.plotly_chart(fig4, key="region")
st.plotly_chart(fig5, key="segment")
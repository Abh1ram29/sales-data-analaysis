import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 ELECTRICAL GADGETS SALES")

df = pd.read_excel("sales_data.xlsx")
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# Sidebar Navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Sales Analysis", "Profit Analysis", "Product Analysis", "Data Table"]
)

# Filters
st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

product = st.sidebar.multiselect(
    "Product",
    df["Product"].unique(),
    default=df["Product"].unique()
)

df = df.query("Region == @region & Product == @product")

# DASHBOARD PAGE
if page == "Dashboard":

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order_ID"].count()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Sales", f"₹{total_sales:,.0f}")
    col2.metric("Total Profit", f"₹{total_profit:,.0f}")
    col3.metric("Total Orders", total_orders)

    chart_type = st.selectbox(
        "Select Chart Type",
        ["Bar", "Line", "Pie"]
    )

    sales_region = df.groupby("Region")["Sales"].sum().reset_index()

    if chart_type == "Bar":
        fig = px.bar(sales_region, x="Region", y="Sales", title="Sales by Region")

    elif chart_type == "Line":
        fig = px.line(sales_region, x="Region", y="Sales", title="Sales by Region")

    else:
        fig = px.pie(sales_region, names="Region", values="Sales", title="Sales by Region")

    st.plotly_chart(fig, use_container_width=True)


    # -------------------------------
    # NEW CHART: Sales by Product
    # -------------------------------

    st.subheader("Sales by Product")

    product_sales = df.groupby("Product")["Sales"].sum().reset_index()

    chart_type_product = st.selectbox(
        "Select Product Chart Type",
        ["Bar", "Line", "Pie"]
    )

    if chart_type_product == "Bar":
        fig_product = px.bar(product_sales, x="Product", y="Sales", title="Sales by Product")

    elif chart_type_product == "Line":
        fig_product = px.line(product_sales, x="Product", y="Sales", title="Sales by Product")

    else:
        fig_product = px.pie(product_sales, names="Product", values="Sales", title="Sales by Product")

    st.plotly_chart(fig_product, use_container_width=True)




# SALES ANALYSIS
elif page == "Sales Analysis":

    monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()

    fig = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )

    st.plotly_chart(fig, use_container_width=True)


# PROFIT ANALYSIS
elif page == "Profit Analysis":

    profit_region = df.groupby("Region")["Profit"].sum().reset_index()

    fig = px.bar(
        profit_region,
        x="Region",
        y="Profit",
        title="Profit by Region"
    )

    st.plotly_chart(fig, use_container_width=True)


# PRODUCT ANALYSIS
elif page == "Product Analysis":

    product_sales = df.groupby("Product")["Sales"].sum().reset_index()

    fig = px.bar(
        product_sales,
        x="Product",
        y="Sales",
        title="Product Sales Performance"
    )

    st.plotly_chart(fig, use_container_width=True)


# DATA TABLE
elif page == "Data Table":

    st.subheader("Sales Dataset")

    st.dataframe(df)

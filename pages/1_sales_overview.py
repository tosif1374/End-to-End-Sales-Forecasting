import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Sales Overview")

df = pd.read_csv("train.csv")

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    dayfirst=True
)

df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

# KPI

c1, c2, c3 = st.columns(3)

c1.metric(
    "Total Sales",
    f"${df['Sales'].sum():,.0f}"
)

c2.metric(
    "Orders",
    len(df)
)

c3.metric(
    "Average Order Value",
    f"${df['Sales'].mean():,.2f}"
)

st.divider()

# Yearly Sales

yearly = (
    df.groupby("Year")["Sales"]
    .sum()
    .reset_index()
)

fig = px.bar(
    yearly,
    x="Year",
    y="Sales",
    title="Total Sales by Year"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Monthly Trend

monthly = (
    df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)

fig2 = px.line(
    monthly,
    x="Month",
    y="Sales",
    title="Monthly Sales Trend"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# Filters

st.subheader("Sales by Region & Category")

region = st.selectbox(
    "Region",
    sorted(df["Region"].unique())
)

category = st.selectbox(
    "Category",
    sorted(df["Category"].unique())
)

filtered = df[
    (df["Region"] == region) &
    (df["Category"] == category)
]

sales = (
    filtered.groupby("Sub-Category")["Sales"]
    .sum()
    .reset_index()
)

fig3 = px.bar(
    sales,
    x="Sub-Category",
    y="Sales"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)
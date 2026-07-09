import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🚨 Anomaly Report")

df = pd.read_csv("train.csv")

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    dayfirst=True
)

weekly = (
    df.resample(
        "W",
        on="Order Date"
    )["Sales"]
    .sum()
    .reset_index()
)

mean = weekly["Sales"].mean()
std = weekly["Sales"].std()

weekly["Anomaly"] = (
    weekly["Sales"] >
    mean + 2 * std
)

fig = px.line(
    weekly,
    x="Order Date",
    y="Sales",
    title="Weekly Sales"
)

fig.add_scatter(
    x=weekly[
        weekly["Anomaly"]
    ]["Order Date"],
    y=weekly[
        weekly["Anomaly"]
    ]["Sales"],
    mode="markers",
    name="Anomaly"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.subheader("Detected Anomalies")

st.dataframe(
    weekly[
        weekly["Anomaly"]
    ]
)
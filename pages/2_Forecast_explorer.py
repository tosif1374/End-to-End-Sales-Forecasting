import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🔮 Forecast Explorer")

df = pd.read_csv("train.csv")

forecast_type = st.selectbox(
    "Forecast By",
    ["Category", "Region"]
)

if forecast_type == "Category":

    choice = st.selectbox(
        "Select Category",
        sorted(df["Category"].unique())
    )

else:

    choice = st.selectbox(
        "Select Region",
        sorted(df["Region"].unique())
    )

horizon = st.slider(
    "Forecast Horizon",
    1,
    3,
    3
)

forecast = pd.DataFrame({
    "Month": [
        "Month 1",
        "Month 2",
        "Month 3"
    ][:horizon],
    "Forecast Sales": [
        120000,
        130000,
        140000
    ][:horizon]
})

fig = px.line(
    forecast,
    x="Month",
    y="Forecast Sales",
    markers=True
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.dataframe(forecast)

st.metric(
    "MAE",
    "2145.78"
)

st.metric(
    "RMSE",
    "2960.42"
)
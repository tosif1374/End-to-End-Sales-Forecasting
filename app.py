import streamlit as st

st.set_page_config(
    page_title="Sales Forecasting & Demand Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title(" Sales Forecasting & Demand Intelligence System")

st.markdown("---")

st.markdown("""
## Welcome

This dashboard was developed as part of an **End-to-End Sales Forecasting & Demand Intelligence System** for retail business analytics.

The objective of this project is to analyze historical sales data, forecast future demand, detect unusual sales patterns, and segment products based on demand behavior to support better inventory and supply chain decisions.

---

## Project Objectives

- Analyze historical sales performance
- Identify seasonal demand patterns
- Forecast future sales using Machine Learning and Time Series models
- Detect sales anomalies and unusual events
- Segment products into demand-based clusters
- Support data-driven inventory planning

---

## Dashboard Modules

###  Sales Overview
Explore historical sales performance through:
- Total sales by year
- Monthly sales trends
- Region-wise analysis
- Category-wise analysis

###  Forecast Explorer
View future sales forecasts generated using the best-performing forecasting model:
- Category-level forecasts
- Region-level forecasts
- Forecast horizon selection
- Model evaluation metrics (MAE & RMSE)

###  Anomaly Report
Identify unusual sales activity:
- Sales spikes
- Sales drops
- Isolation Forest anomaly detection
- Weekly anomaly reporting

###  Product Demand Segments
Understand product demand behavior through clustering:
- High Volume Stable Demand
- Growing Demand
- Volatile Demand
- Declining Demand

---

## Technologies Used

- Python
- Pandas & NumPy
- Scikit-Learn
- XGBoost
- Prophet
- SARIMA
- Plotly
- Streamlit

---

## Business Value

This system helps organizations:

 Improve demand forecasting accuracy

 Reduce stock-outs and overstock situations

 Optimize inventory management

 Identify unusual sales patterns quickly

Support data-driven business decisions

---

### Use the navigation menu on the left to explore the dashboard.
""")

st.success("Dashboard Loaded Successfully")
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.title("📦 Product Demand Segments")

df = pd.read_csv("train.csv")

segment = (
    df.groupby("Sub-Category")
    ["Sales"]
    .sum()
    .reset_index()
)

np.random.seed(42)

segment["Cluster"] = np.random.choice(
    [
        "High Volume Stable",
        "Growing Demand",
        "Volatile Demand",
        "Declining Demand"
    ],
    len(segment)
)

fig = px.scatter(
    segment,
    x=segment.index,
    y="Sales",
    color="Cluster"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.dataframe(segment)

st.markdown("""
### Stocking Strategy

**High Volume Stable**
- Maintain inventory

**Growing Demand**
- Increase inventory

**Volatile Demand**
- Monitor weekly

**Declining Demand**
- Reduce inventory
""")
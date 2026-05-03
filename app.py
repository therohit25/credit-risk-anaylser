import streamlit as st
from src.pipelines.pipeline import run_pipeline
from src.analytics.sql_analysis import (
    sql_default_rate,
    sql_region_risk,
    sql_employment_risk,
    sql_high_risk,
    sql_top_risk_segment
)

# Page config
st.set_page_config(page_title="Credit Risk Dashboard", layout="wide")

# Run pipeline ONCE
df, kpis, insights, importance = run_pipeline()

st.title("💳 Credit Risk Intelligence Dashboard")

# 🔥 SQL KPIs
st.subheader("📊 SQL-Based KPIs")

sql_def = sql_default_rate().iloc[0]["default_rate"]
sql_high = sql_high_risk().iloc[0]["high_risk_pct"]

col1, col2 = st.columns(2)
col1.metric("Default Rate (SQL)", f"{sql_def:.2f}%")
col2.metric("High Risk % (SQL)", f"{sql_high:.2f}%")

# 📊 Python KPIs
st.subheader("📊 Python KPIs")

col1, col2, col3 = st.columns(3)
col1.metric("Default Rate", f"{kpis['default_rate']:.2f}%")
col2.metric("NPA Rate", f"{kpis['npa_rate']:.2f}%")
col3.metric("High Risk %", f"{kpis['high_risk_pct']:.2f}%")

# 📊 SQL Charts
st.subheader("🌍 Region Risk (SQL)")
st.bar_chart(sql_region_risk().set_index("region"))

st.subheader("💼 Employment Risk (SQL)")
st.bar_chart(sql_employment_risk().set_index("employment_type"))

# 🧠 Insights
st.subheader("🧠 Insights")
for i in insights:
    st.write("-", i)

top_seg = sql_top_risk_segment().iloc[0]

st.write(f"🔴 Highest risk segment: {top_seg['employment_type']} ({top_seg['avg_dpd']:.2f} DPD)")

# ⚠️ High Risk Customers
st.subheader("⚠️ High Risk Customers")
st.dataframe(df[df["dpd"] > 60])

# 🔥 Feature Importance
st.subheader("🔥 Feature Importance")
st.bar_chart(importance.set_index("feature"))
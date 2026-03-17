import streamlit as st
import pandas as pd
from analysis.incident_detector import analyze_failures
import plotly.express as px

st.title("🚨 Test Automation Dashboard")

df = pd.read_csv("reports/test_results.csv")

# CLEAN column names properly
df.columns = df.columns.str.strip().str.lower()

st.write("Columns detected:", df.columns)

st.subheader("📊 Test Results")
st.dataframe(df)

# Use lowercase safely
total = len(df)
passed = len(df[df["status"] == "PASS"])
failed = len(df[df["status"] == "FAIL"])

st.subheader("📈 KPI Metrics")
st.metric("Total Tests", total)
st.metric("Passed", passed)
st.metric("Failed", failed)

st.subheader("📊 Test Result Distribution")

status_counts = df["status"].value_counts()

fig = px.pie(
    values=status_counts.values,
    names=status_counts.index,
    title="Pass vs Fail Distribution"
)

st.plotly_chart(fig)

if failed > 0:
    st.error("⚠️ Critical: Some tests are failing!")
else:
    st.success("✅ All tests passed successfully!")

st.subheader("❌ Failed Tests")
st.dataframe(df[df["status"] == "FAIL"])

st.subheader("📈 Failure Trend")

# Convert time column
df["time"] = pd.to_datetime(df["time"])

# Sort by time
df = df.sort_values(by="time")

# Create numeric failure column
df["failure"] = df["status"].apply(lambda x: 1 if x == "fail" else 0)

trend = df.groupby("time")["failure"].sum().reset_index()

fig2 = px.line(trend, x="time", y="failure", title="Failures Over Time")

st.plotly_chart(fig2)

st.subheader("🧠 Incident Insights")

insights = analyze_failures(df)

if insights:
    for insight in insights:
        st.warning(insight)
else:
    st.success("✅ No major incidents detected")
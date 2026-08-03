import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Smart Retail Analytics Dashboard", layout="wide")

# Load Data
df = pd.read_csv("retail_data.csv")

# Sidebar
st.sidebar.title("🔍 Filters")

region = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

payment = st.sidebar.multiselect(
    "Select Payment Method",
    df["Payment_Method"].unique(),
    default=df["Payment_Method"].unique()
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category)) &
    (df["Payment_Method"].isin(payment))
]

# Title
st.title("🛒 Smart Retail Analytics Dashboard")
st.write("### Business Intelligence Dashboard")

# KPI Cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("💰 Total Revenue", f"₹{filtered_df['Revenue'].sum():,}")
c2.metric("🛍 Total Sales", int(filtered_df["Sales"].sum()))
c3.metric("📦 Inventory", int(filtered_df["Inventory"].sum()))
c4.metric("⭐ Avg Satisfaction", round(filtered_df["Customer_Satisfaction"].mean(),2))

# Monthly Trend
st.subheader("📈 Monthly Sales Trend")

line_fig = px.line(
    filtered_df,
    x="Month",
    y="Revenue",
    markers=True
)

st.plotly_chart(line_fig, use_container_width=True)

# Bar Charts
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Best Selling Categories")

    bar1 = px.bar(
        filtered_df,
        x="Category",
        y="Sales",
        color="Category"
    )

    st.plotly_chart(bar1, use_container_width=True)

with col2:
    st.subheader("🌍 Region Wise Revenue")

    bar2 = px.bar(
        filtered_df,
        x="Region",
        y="Revenue",
        color="Region"
    )

    st.plotly_chart(bar2, use_container_width=True)

# Pie Charts
col3, col4 = st.columns(2)

with col3:
    st.subheader("🥧 Payment Methods")

    pie1 = px.pie(
        filtered_df,
        names="Payment_Method",
        values="Revenue",
        hole=0.5
    )

    st.plotly_chart(pie1, use_container_width=True)

with col4:
    st.subheader("😊 Customer Feedback")

    pie2 = px.pie(
        filtered_df,
        names="Feedback",
        values="Customer_Satisfaction",
        hole=0.5
    )

    st.plotly_chart(pie2, use_container_width=True)

# Inventory Table
st.subheader("📦 Inventory Details")

st.dataframe(
    filtered_df[
        ["Month","Region","Category","Inventory","Feedback"]
    ],
    use_container_width=True
)

st.success("✅ Smart Retail Analytics Dashboard Loaded Successfully!")
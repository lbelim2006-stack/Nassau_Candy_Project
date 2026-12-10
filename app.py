
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Nassau Candy Dashboard",
    page_icon="🍬",
    layout="wide"
)

st.title("🍬 Nassau Candy Sales Dashboard")
st.write("Sales Performance Analysis")

# Load dataset
df = pd.read_csv("Nassau_Candy_Cleaned.csv")

# Dataset information
st.subheader("Business Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Total Columns", len(df.columns))

numeric_cols = df.select_dtypes(include="number").columns.tolist()

if numeric_cols:
    col3.metric("Numeric Fields", len(numeric_cols))
else:
    col3.metric("Numeric Fields", 0)

# Show dataset
st.subheader("Sales Data")
st.dataframe(df, use_container_width=True)

# Filters
st.sidebar.header("Dashboard Filters")

category_cols = df.select_dtypes(
    include=["object", "category"]
).columns.tolist()

filtered_df = df.copy()

if category_cols:
    selected_col = st.sidebar.selectbox(
        "Select Category",
        category_cols
    )

    values = sorted(
        filtered_df[selected_col].dropna().unique().tolist(),
        key=str
    )

    selected_values = st.sidebar.multiselect(
        "Choose Values",
        values,
        default=values
    )

    filtered_df = filtered_df[
        filtered_df[selected_col].isin(selected_values)
    ]

# Numeric analysis
st.subheader("Performance Analysis")

if numeric_cols:
    selected_metric = st.selectbox(
        "Select Metric",
        numeric_cols
    )

    st.metric(
        "Total " + selected_metric,
        round(filtered_df[selected_metric].sum(), 2)
    )

    st.bar_chart(filtered_df[selected_metric])

else:
    st.info("No numeric columns found in this dataset.")

st.subheader("Filtered Data")
st.dataframe(filtered_df, use_container_width=True)

st.success("Dashboard Loaded Successfully!")

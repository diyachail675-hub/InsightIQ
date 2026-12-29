
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# =====================================
# PAGE CONFIGURATION
# =====================================
st.set_page_config(
    page_title="InsightIQ | Dynamic Analytics",
    page_icon="📊",
    layout="wide"
)

# =====================================
# DARK BLUE THEME
# =====================================
st.markdown("""
<style>
.stApp {
    background-color: #071B33;
    color: #F1F5FF;
}
h1, h2, h3, h4, p, label, span {
    color: #EAF2FF;
}
[data-testid="stMetric"] {
    background-color: #102C4C;
    border: 1px solid #315477;
    padding: 18px;
    border-radius: 12px;
}
[data-testid="stMetricLabel"] {
    color: #AFC8E8 !important;
}
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}
[data-testid="stSidebar"] {
    background-color: #0D2948;
}
[data-testid="stSidebar"] * {
    color: #EAF2FF !important;
}
[data-testid="stFileUploader"] {
    background-color: #102C4C;
    padding: 15px;
    border-radius: 10px;
}
hr {
    border-color: #315477;
}
.block-container {
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

# =====================================
# TITLE
# =====================================
st.title("📊 InsightIQ")
st.subheader("Dynamic Business Intelligence & Analytics Platform")
st.caption("Upload your dataset and automatically discover meaningful insights.")
st.divider()

# =====================================
# FILE UPLOAD
# =====================================
uploaded_file = st.file_uploader(
    "Upload any CSV or Excel Dataset",
    type=["csv", "xlsx", "xls"]
)

if uploaded_file is None:

    st.info("Upload a dataset to start your analysis.")

    st.header("Platform Features")

    c1, c2, c3 = st.columns(3)
    c1.write("📁 Automatic Dataset Analysis")
    c2.write("📊 Interactive Visualizations")
    c3.write("🔍 Data Quality Inspection")

    c1, c2, c3 = st.columns(3)
    c1.write("📈 Numerical Analysis")
    c2.write("📋 Categorical Analysis")
    c3.write("💡 Business Insights")

    st.stop()

# =====================================
# READ DATASET
# =====================================
try:
    if uploaded_file.name.lower().endswith(".csv"):
        try:
            df = pd.read_csv(uploaded_file, encoding="utf-8")
        except UnicodeDecodeError:
            uploaded_file.seek(0)
            df = pd.read_csv(uploaded_file, encoding="cp1252")
    else:
        df = pd.read_excel(uploaded_file)

except Exception as e:
    st.error(f"Unable to read dataset: {e}")
    st.stop()

if df.empty:
    st.error("The uploaded dataset is empty.")
    st.stop()

df.columns = df.columns.astype(str).str.strip()

# Remove completely empty rows and columns
df = df.dropna(how="all").dropna(axis=1, how="all")

if df.empty or len(df.columns) == 0:
    st.error("No usable data found in this file.")
    st.stop()

# =====================================
# DATA TYPE DETECTION
# =====================================
numeric_cols = df.select_dtypes(
    include=np.number
).columns.tolist()

categorical_cols = df.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

datetime_cols = df.select_dtypes(
    include=["datetime", "datetimetz"]
).columns.tolist()

# =====================================
# DATASET OVERVIEW
# =====================================
st.success("Dataset uploaded and analysed successfully!")

st.header("📌 Dataset Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Rows", f"{df.shape[0]:,}")
c2.metric("Total Columns", f"{df.shape[1]:,}")
c3.metric("Duplicate Rows", f"{df.duplicated().sum():,}")
c4.metric("Missing Values", f"{df.isnull().sum().sum():,}")

st.divider()

# =====================================
# DATA PREVIEW
# =====================================
st.header("📋 Dataset Preview")

st.dataframe(
    df.head(10),
    use_container_width=True
)

# =====================================
# DATA QUALITY ANALYSIS
# =====================================
st.header("🔍 Data Quality Analysis")

missing_data = pd.DataFrame({
    "Column": df.columns,
    "Missing Values": df.isnull().sum().values,
    "Missing Percentage": (
        df.isnull().mean().values * 100
    ).round(2)
})

missing_data = missing_data.sort_values(
    "Missing Values", ascending=False
)

st.subheader("Missing Values by Column")
st.dataframe(missing_data, use_container_width=True)

# =====================================
# COLUMN INFORMATION
# =====================================
st.header("🧾 Column Information")

column_info = pd.DataFrame({
    "Column Name": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Non-Null Values": df.notnull().sum().values,
    "Unique Values": df.nunique().values
})

st.dataframe(column_info, use_container_width=True)

st.divider()

# =====================================
# NUMERICAL ANALYSIS
# =====================================
st.header("📈 Numerical Analysis")

if numeric_cols:

    st.subheader("Statistical Summary")

    st.dataframe(
        df[numeric_cols].describe().round(2),
        use_container_width=True
    )

    selected_num = st.selectbox(
        "Select numerical column for distribution",
        numeric_cols
    )

    fig = px.histogram(
        df,
        x=selected_num,
        title=f"Distribution of {selected_num}",
        color_discrete_sequence=["#48BFE3"],
        template="plotly_dark"
    )

    fig.update_layout(
        paper_bgcolor="#071B33",
        plot_bgcolor="#102C4C",
        font_color="#EAF2FF"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No numerical columns detected in this dataset.")

# =====================================
# CATEGORICAL ANALYSIS
# =====================================
st.header("📊 Categorical Analysis")

if categorical_cols:

    selected_cat = st.selectbox(
        "Select categorical column",
        categorical_cols
    )

    category_counts = (
        df[selected_cat]
        .fillna("Missing")
        .astype(str)
        .value_counts()
        .head(15)
        .reset_index()
    )

    category_counts.columns = ["Category", "Count"]

    fig = px.bar(
        category_counts,
        x="Category",
        y="Count",
        title=f"Top Categories in {selected_cat}",
        color="Count",
        color_continuous_scale="blues",
        template="plotly_dark"
    )

    fig.update_layout(
        paper_bgcolor="#071B33",
        plot_bgcolor="#102C4C",
        font_color="#EAF2FF"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No categorical columns detected in this dataset.")

# =====================================
# INTERACTIVE CUSTOM CHART
# =====================================
st.header("🎯 Create Your Own Chart")

if numeric_cols and categorical_cols:

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        x_column = st.selectbox(
            "Select Category Column",
            categorical_cols,
            key="custom_x"
        )

    with chart_col2:
        y_column = st.selectbox(
            "Select Numerical Column",
            numeric_cols,
            key="custom_y"
        )

    chart_data = (
        df.groupby(x_column, dropna=False)[y_column]
        .sum()
        .reset_index()
        .sort_values(y_column, ascending=False)
        .head(20)
    )

    chart_data[x_column] = (
        chart_data[x_column].fillna("Missing").astype(str)
    )

    custom_fig = px.bar(
        chart_data,
        x=x_column,
        y=y_column,
        color=y_column,
        title=f"{y_column} by {x_column}",
        template="plotly_dark",
        color_continuous_scale="blues"
    )

    custom_fig.update_layout(
        paper_bgcolor="#071B33",
        plot_bgcolor="#102C4C",
        font_color="#EAF2FF"
    )

    st.plotly_chart(custom_fig, use_container_width=True)

else:
    st.info("Custom category comparison requires both numerical and categorical columns.")

# =====================================
# SALES-SPECIFIC ANALYSIS
# =====================================
sales_columns = [
    "Sales", "Profit", "Order ID",
    "Category", "Region", "Order Date"
]

if all(col in df.columns for col in sales_columns):

    st.divider()
    st.header("💼 Sales Business Intelligence")

    sales_df = df.copy()

    sales_df["Sales"] = pd.to_numeric(
        sales_df["Sales"], errors="coerce"
    )
    sales_df["Profit"] = pd.to_numeric(
        sales_df["Profit"], errors="coerce"
    )
    sales_df["Order Date"] = pd.to_datetime(
        sales_df["Order Date"], errors="coerce"
    )

    sales_df = sales_df.dropna(
        subset=["Sales", "Profit", "Order Date"]
    )

    if not sales_df.empty:

        years = sorted(
            sales_df["Order Date"].dt.year.unique().tolist()
        )

        selected_years = st.multiselect(
            "Filter Sales by Year",
            years,
            default=years
        )

        sales_filtered = sales_df[
            sales_df["Order Date"].dt.year.isin(selected_years)
        ]

        if not sales_filtered.empty:

            a, b, c = st.columns(3)

            a.metric(
                "Total Sales",
                f"${sales_filtered['Sales'].sum():,.2f}"
            )
            b.metric(
                "Total Profit",
                f"${sales_filtered['Profit'].sum():,.2f}"
            )
            c.metric(
                "Total Orders",
                f"{sales_filtered['Order ID'].nunique():,}"
            )

            sales_category = sales_filtered.groupby(
                "Category", as_index=False
            )["Sales"].sum()

            sales_region = sales_filtered.groupby(
                "Region", as_index=False
            )["Sales"].sum()

            left, right = st.columns(2)

            with left:
                fig = px.pie(
                    sales_category,
                    names="Category",
                    values="Sales",
                    hole=0.45,
                    title="Sales by Category",
                    template="plotly_dark"
                )
                fig.update_layout(
                    paper_bgcolor="#071B33",
                    font_color="#EAF2FF"
                )
                st.plotly_chart(fig, use_container_width=True)

            with right:
                fig = px.bar(
                    sales_region,
                    x="Sales",
                    y="Region",
                    orientation="h",
                    title="Sales by Region",
                    template="plotly_dark"
                )
                fig.update_layout(
                    paper_bgcolor="#071B33",
                    plot_bgcolor="#102C4C",
                    font_color="#EAF2FF"
                )
                st.plotly_chart(fig, use_container_width=True)

            st.subheader("Sales Insights")

            st.info(
                "Highest Sales Category: "
                + str(sales_category.loc[
                    sales_category["Sales"].idxmax(), "Category"
                ])
            )

            st.info(
                "Highest Sales Region: "
                + str(sales_region.loc[
                    sales_region["Sales"].idxmax(), "Region"
                ])
            )

        else:
            st.warning("No sales records available for selected years.")

# =====================================
# FINAL MESSAGE
# =====================================
st.divider()

st.success(
    "InsightIQ analysis completed! "
    "Explore the charts and insights above."
)

st.caption(
    "InsightIQ | Dynamic Business Intelligence & Analytics Platform"
)

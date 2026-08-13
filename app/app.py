import streamlit as st
import pandas as pd
from pathlib import Path


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide"
)


# ==================================================
# LOAD DATA
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "sample_-_superstore.xls"
)

df = pd.read_excel(DATA_PATH)


# ==================================================
# DATA PREPARATION
# ==================================================

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])


# ==================================================
# HEADER
# ==================================================

st.title("📊 Sales Performance Dashboard")

st.write(
    "Interactive sales and profitability analysis "
    "based on the Superstore dataset."
)

st.divider()


# ==================================================
# SIDEBAR FILTERS
# ==================================================

st.sidebar.header("🔎 Filters")

# Region filter
regions = st.sidebar.multiselect(
    "Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

# Category filter
categories = st.sidebar.multiselect(
    "Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

# Segment filter
segments = st.sidebar.multiselect(
    "Segment",
    options=sorted(df["Segment"].unique()),
    default=sorted(df["Segment"].unique())
)


# ==================================================
# APPLY FILTERS
# ==================================================

filtered_df = df[
    df["Region"].isin(regions)
    & df["Category"].isin(categories)
    & df["Segment"].isin(segments)
].copy()


# ==================================================
# KPI CALCULATIONS
# ==================================================

total_sales = filtered_df["Sales"].sum()

total_profit = filtered_df["Profit"].sum()

total_quantity = filtered_df["Quantity"].sum()

total_orders = filtered_df["Order ID"].nunique()

total_customers = filtered_df["Customer ID"].nunique()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0
    else 0
)


# ==================================================
# KPI CARDS
# ==================================================

col1, col2, col3, col4, col5 = st.columns(5)

with col1:

    st.metric(
        "💰 Total Sales",
        f"${total_sales:,.2f}"
    )

with col2:

    st.metric(
        "📈 Total Profit",
        f"${total_profit:,.2f}"
    )

with col3:

    st.metric(
        "📦 Products Sold",
        f"{total_quantity:,}"
    )

with col4:

    st.metric(
        "🛒 Orders",
        f"{total_orders:,}"
    )

with col5:

    st.metric(
        "👥 Customers",
        f"{total_customers:,}"
    )


# ==================================================
# PROFIT MARGIN
# ==================================================

st.divider()

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Profit Margin",
        f"{profit_margin:.2f}%"
    )

with col2:

    average_order_value = (
        total_sales / total_orders
        if total_orders != 0
        else 0
    )

    st.metric(
        "Average Order Value",
        f"${average_order_value:,.2f}"
    )

with col3:

    average_profit_per_order = (
        total_profit / total_orders
        if total_orders != 0
        else 0
    )

    st.metric(
        "Average Profit / Order",
        f"${average_profit_per_order:,.2f}"
    )


# ==================================================
# MONTHLY PERFORMANCE
# ==================================================

st.divider()

st.header("📈 Monthly Performance")

monthly_performance = filtered_df.groupby(
    filtered_df["Order Date"].dt.to_period("M")
).agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
).reset_index()

monthly_performance["Order Date"] = (
    monthly_performance["Order Date"]
    .astype(str)
)


# ==================================================
# MONTHLY SALES
# ==================================================

st.subheader("Sales Trend")

st.line_chart(
    monthly_performance.set_index("Order Date")["Sales"]
)


# ==================================================
# MONTHLY PROFIT
# ==================================================

st.subheader("Profit Trend")

st.line_chart(
    monthly_performance.set_index("Order Date")["Profit"]
)


# ==================================================
# REGION & CATEGORY PERFORMANCE
# ==================================================

st.divider()

st.header("🌎 Sales Performance")


col1, col2 = st.columns(2)


# --------------------------------------------------
# REGION
# --------------------------------------------------

with col1:

    st.subheader("Sales by Region")

    region_performance = filtered_df.groupby(
        "Region"
    ).agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    ).sort_values(
        "Sales",
        ascending=False
    )

    st.bar_chart(
        region_performance["Sales"]
    )


# --------------------------------------------------
# CATEGORY
# --------------------------------------------------

with col2:

    st.subheader("Sales by Category")

    category_performance = filtered_df.groupby(
        "Category"
    ).agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    ).sort_values(
        "Sales",
        ascending=False
    )

    st.bar_chart(
        category_performance["Sales"]
    )


# ==================================================
# PROFIT BY SUB-CATEGORY
# ==================================================

st.divider()

st.header("💰 Profitability Analysis")

st.subheader("Profit by Sub-Category")


subcategory_performance = filtered_df.groupby(
    "Sub-Category"
).agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
).sort_values(
    "Profit",
    ascending=True
)


st.bar_chart(
    subcategory_performance["Profit"]
)


# ==================================================
# DISCOUNT ANALYSIS
# ==================================================

st.subheader("💸 Discount vs Profit Margin")


discount_analysis = filtered_df.groupby(
    "Discount"
).agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
)

discount_analysis["Profit_Margin"] = (
    discount_analysis["Profit"]
    / discount_analysis["Sales"]
    * 100
)


st.line_chart(
    discount_analysis["Profit_Margin"]
)


# ==================================================
# CUSTOMER PERFORMANCE
# ==================================================

st.divider()

st.header("👥 Customer Performance")


customer_performance = filtered_df.groupby(
    ["Customer ID", "Customer Name"]
).agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Quantity=("Quantity", "sum"),
    Orders=("Order ID", "nunique")
)


# --------------------------------------------------
# TOP CUSTOMERS BY SALES
# --------------------------------------------------

st.subheader("Top 10 Customers by Sales")


top_sales_customers = (
    customer_performance
    .sort_values("Sales", ascending=False)
    .head(10)
)


st.dataframe(
    top_sales_customers,
    use_container_width=True
)


# --------------------------------------------------
# TOP CUSTOMERS BY PROFIT
# --------------------------------------------------

st.subheader("Top 10 Customers by Profit")


top_profit_customers = (
    customer_performance
    .sort_values("Profit", ascending=False)
    .head(10)
)


st.dataframe(
    top_profit_customers,
    use_container_width=True
)


# ==================================================
# BUSINESS INSIGHTS
# ==================================================

st.divider()

st.header("🧠 Business Insights")


# --------------------------------------------------
# BEST REGION
# --------------------------------------------------

best_region = (
    region_performance["Sales"]
    .idxmax()
)

best_region_sales = (
    region_performance["Sales"]
    .max()
)


# --------------------------------------------------
# BEST CATEGORY
# --------------------------------------------------

best_category = (
    category_performance["Sales"]
    .idxmax()
)

best_category_sales = (
    category_performance["Sales"]
    .max()
)


# --------------------------------------------------
# WORST SUB-CATEGORY
# --------------------------------------------------

worst_subcategory = (
    subcategory_performance["Profit"]
    .idxmin()
)

worst_subcategory_profit = (
    subcategory_performance["Profit"]
    .min()
)


# --------------------------------------------------
# BEST SUB-CATEGORY
# --------------------------------------------------

best_subcategory = (
    subcategory_performance["Profit"]
    .idxmax()
)

best_subcategory_profit = (
    subcategory_performance["Profit"]
    .max()
)


# --------------------------------------------------
# DISCOUNT INSIGHT
# --------------------------------------------------

high_discount = discount_analysis[
    discount_analysis.index >= 0.30
]

if not high_discount.empty:

    high_discount_margin = (
        high_discount["Profit"].sum()
        / high_discount["Sales"].sum()
        * 100
    )

else:

    high_discount_margin = 0


# ==================================================
# DISPLAY INSIGHTS
# ==================================================

st.info(
    f"🌎 **Best performing region:** "
    f"{best_region} with "
    f"${best_region_sales:,.2f} in sales."
)


st.info(
    f"📦 **Best performing category:** "
    f"{best_category} with "
    f"${best_category_sales:,.2f} in sales."
)


if worst_subcategory_profit < 0:

    st.error(
        f"🔴 **Highest loss sub-category:** "
        f"{worst_subcategory} with a profit of "
        f"${worst_subcategory_profit:,.2f}."
    )

else:

    st.warning(
        f"⚠️ Lowest-profit sub-category: "
        f"{worst_subcategory}."
    )


st.success(
    f"🟢 **Most profitable sub-category:** "
    f"{best_subcategory} with "
    f"${best_subcategory_profit:,.2f} profit."
)


if high_discount_margin < 0:

    st.warning(
        f"💸 **High discount transactions "
        f"(≥30%) generate a negative overall "
        f"profit margin of "
        f"{high_discount_margin:.2f}%.**"
    )

else:

    st.info(
        f"💸 Transactions with discounts of "
        f"30% or higher have an overall profit "
        f"margin of {high_discount_margin:.2f}%."
    )


# ==================================================
# DATA EXPLORER
# ==================================================

st.divider()

st.header("🔎 Data Explorer")

with st.expander("View Filtered Dataset"):

    st.dataframe(
        filtered_df,
        use_container_width=True
    )
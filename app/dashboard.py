import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path

# --------------------------------------------------
# PROJECT PATH
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from src.analytics import calculate_kpis
from src.forecasting import (
    holt_forecast,
    holt_forecast_evaluation
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Data Analytics Platform",
    page_icon="📊",
    layout="wide"
)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("📊 AI Data Analytics Platform")

st.write(
    "Upload your sales dataset and explore your business performance."
)


# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload your sales CSV file",
    type=["csv"]
)


# ==================================================
# MAIN APPLICATION
# ==================================================

if uploaded_file is not None:

    # --------------------------------------------------
    # LOAD DATA
    # --------------------------------------------------

    df = pd.read_csv(uploaded_file)

    st.success("Dataset uploaded successfully!")

    # --------------------------------------------------
    # DATA PREPARATION
    # --------------------------------------------------

    df["Date"] = pd.to_datetime(df["Date"])


    # --------------------------------------------------
    # FILTERS
    # --------------------------------------------------

        # --------------------------------------------------
    # SIDEBAR FILTERS
    # --------------------------------------------------

    st.sidebar.header("🎛️ Dashboard Filters")

    # Region
    regions = ["All"] + sorted(
        df["Region"].dropna().unique().tolist()
    )

    selected_region = st.sidebar.selectbox(
        "🌎 Region",
        regions
    )

    # Category
    categories = ["All"] + sorted(
        df["Category"].dropna().unique().tolist()
    )

    selected_category = st.sidebar.selectbox(
        "📦 Category",
        categories
    )

    # Product
    products = ["All"] + sorted(
        df["Product"].dropna().unique().tolist()
    )

    selected_product = st.sidebar.selectbox(
        "🏷️ Product",
        products
    )

    # --------------------------------------------------
    # APPLY FILTERS
    # --------------------------------------------------

    filtered_df = df.copy()

    if selected_region != "All":

        filtered_df = filtered_df[
            filtered_df["Region"] == selected_region
        ]

    if selected_category != "All":

        filtered_df = filtered_df[
            filtered_df["Category"] == selected_category
        ]

    if selected_product != "All":

        filtered_df = filtered_df[
            filtered_df["Product"] == selected_product
        ]


    # --------------------------------------------------
    # CHECK FILTER RESULT
    # --------------------------------------------------

    if filtered_df.empty:

        st.warning(
            "No data matches the selected filters."
        )

        st.stop()


    # --------------------------------------------------
    # CALCULATE KPIs
    # --------------------------------------------------

    kpis = calculate_kpis(filtered_df)


    # ==================================================
    # BUSINESS OVERVIEW
    # ==================================================

        # ==================================================
    # BUSINESS OVERVIEW
    # ==================================================

    st.subheader("📊 Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="💰 Total Revenue",
            value=f"₹{kpis['total_revenue']:,.0f}"
        )

    with col2:
        st.metric(
            label="💵 Total Profit",
            value=f"₹{kpis['total_profit']:,.0f}"
        )

    with col3:
        st.metric(
            label="📦 Total Orders",
            value=f"{kpis['total_orders']:,}"
        )

    with col4:
        st.metric(
            label="📈 Profit Margin",
            value=f"{kpis['profit_margin']:.2f}%"
        )

    # ==================================================
    # BUSINESS HIGHLIGHTS
    # ==================================================

        # ==================================================
    # BUSINESS HIGHLIGHTS
    # ==================================================

    st.subheader("🏆 Business Highlights")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="🛒 Units Sold",
            value=f"{kpis['total_units']:,}"
        )

    with col2:
        st.metric(
            label="🥇 Top Product",
            value=kpis["top_product"]
        )

    with col3:
        st.metric(
            label="🌎 Top Region",
            value=kpis["top_region"]
        )


    # ==================================================
    # MONTHLY SALES
    # ==================================================

    st.subheader("📈 Monthly Sales Trend")

    monthly_sales = (
        filtered_df
        .groupby(
            filtered_df["Date"].dt.to_period("M")
        )["Sales"]
        .sum()
        .reset_index()
    )

    monthly_sales["Date"] = (
        monthly_sales["Date"].astype(str)
    )

    fig_monthly = px.line(
        monthly_sales,
        x="Date",
        y="Sales",
        markers=True,
        title="Monthly Revenue Trend",
        labels={
            "Date": "Month",
            "Sales": "Revenue"
        }
    )

    fig_monthly.update_traces(
        line_width=3,
        marker_size=7
    )

    fig_monthly.update_layout(
        height=450,
        hovermode="x unified",
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    fig_monthly.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue",
        hovermode="x unified"
    )

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )


    # ==================================================
    # PRODUCT + REGION
    # ==================================================

    col1, col2 = st.columns(2)


    # --------------------------------------------------
    # PRODUCT SALES
    # --------------------------------------------------

    with col1:

        st.subheader("🏆 Sales by Product")

        product_sales = (
            filtered_df
            .groupby("Product")["Sales"]
            .sum()
            .reset_index()
            .sort_values(
                "Sales",
                ascending=False
            )
        )

        fig_product = px.bar(
            product_sales,
            x="Sales",
            y="Product",
            orientation="h",
            title="Revenue by Product",
            labels={
                "Sales": "Revenue",
                "Product": "Product"
            }
        )

        fig_product.update_layout(
            height=450,
            margin=dict(
                l=20,
                r=20,
                t=60,
                b=20
            )
        )

        st.plotly_chart(
            fig_product,
            use_container_width=True
        )


    # --------------------------------------------------
    # REGION SALES
    # --------------------------------------------------

    with col2:

        st.subheader("🌎 Sales by Region")

        region_sales = (
            filtered_df
            .groupby("Region")["Sales"]
            .sum()
            .reset_index()
            .sort_values(
                "Sales",
                ascending=False
            )
        )

        fig_region = px.bar(
            region_sales,
            x="Region",
            y="Sales",
            title="Revenue by Region",
            labels={
                "Region": "Region",
                "Sales": "Revenue"
            }
        )

        fig_region.update_layout(
            height=450,
            margin=dict(
                l=20,
                r=20,
                t=60,
                b=20
            )
        )

        st.plotly_chart(
            fig_region,
            use_container_width=True
        )


    # ==================================================
    # PROFIT BY CATEGORY
    # ==================================================

    st.subheader("💰 Profit by Category")

    category_profit = (
        filtered_df
        .groupby("Category")["Profit"]
        .sum()
        .reset_index()
        .sort_values(
            "Profit",
            ascending=False
        )
    )

    fig_category = px.bar(
        category_profit,
        x="Category",
        y="Profit",
        title="Profit by Category",
        labels={
            "Category": "Category",
            "Profit": "Profit"
        }
    )

    fig_category.update_layout(
        height=450,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )


    # ==================================================
    # AI SALES FORECAST
    # ==================================================

    st.subheader("🔮 AI Sales Forecast")

    forecast_months = st.slider(
        "Forecast Horizon (Months)",
        min_value=1,
        max_value=12,
        value=3
    )

    monthly_sales_forecast, forecast = holt_forecast(
        filtered_df,
        months=forecast_months
    )


    # --------------------------------------------------
    # PREPARE FORECAST CHART
    # --------------------------------------------------

    historical_plot = monthly_sales_forecast.copy()

    forecast_plot = forecast.copy()

    historical_plot["Type"] = "Historical"

    forecast_plot["Type"] = "Forecast"

    forecast_chart_data = pd.concat(
        [
            historical_plot,
            forecast_plot
        ],
        ignore_index=True
    )


    # --------------------------------------------------
    # FORECAST CHART
    # --------------------------------------------------

    fig_forecast = px.line(
        forecast_chart_data,
        x="Date",
        y="Sales",
        color="Type",
        markers=True,
        title="Historical Sales vs AI Forecast",
        labels={
            "Date": "Month",
            "Sales": "Revenue",
            "Type": "Series"
        }
    )

    fig_forecast.update_traces(
        line_width=3,
        marker_size=7
    )

    fig_forecast.update_layout(
        height=500,
        hovermode="x unified",
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    st.plotly_chart(
        fig_forecast,
        use_container_width=True
    )


    # --------------------------------------------------
    # FORECAST TABLE
    # --------------------------------------------------

    st.subheader("🔮 Predicted Revenue")

    forecast_display = forecast.copy()

    forecast_display["Date"] = (
        forecast_display["Date"]
        .dt.strftime("%B %Y")
    )

    forecast_display["Sales"] = (
        forecast_display["Sales"]
        .round(2)
    )

    forecast_display = forecast_display.rename(
        columns={
            "Date": "Month",
            "Sales": "Predicted Revenue"
        }
    )

    st.dataframe(
        forecast_display,
        use_container_width=True,
        hide_index=True
    )

# ==================================================
# MODEL PERFORMANCE
# ==================================================

    st.subheader("🤖 Forecast Model Performance")

    evaluation = holt_forecast_evaluation(
        filtered_df,
        test_size=3
    )

    if evaluation is not None:

        st.caption(
            "Evaluation performed using the last 3 months "
            "as an unseen test set."
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "📏 MAE",
                f"₹{evaluation['mae']:,.0f}"
            )

        with col2:
            st.metric(
                "📐 RMSE",
                f"₹{evaluation['rmse']:,.0f}"
            )

        with col3:
            st.metric(
                "📊 R² Score",
                f"{evaluation['r2']:.2f}"
            )

        st.info(
            "Model: Holt Exponential Smoothing. "
            "Lower MAE and RMSE indicate smaller prediction errors."
        )

    else:

        st.warning(
            "Not enough historical data to evaluate the model."
        )

        # ==================================================
    # DATASET PREVIEW
    # ==================================================

    st.subheader("📋 Dataset Preview")

    st.dataframe(
        filtered_df.head(10),
        use_container_width=True,
        hide_index=True
    )

        # ==================================================
    # DOWNLOAD FORECAST
    # ==================================================

    st.subheader("📥 Download Forecast")

    download_data = forecast.copy()

    download_data["Date"] = (
        download_data["Date"].dt.strftime("%Y-%m-%d")
    )

    csv_data = download_data.to_csv(
        index=False
    )

    st.download_button(
        label="⬇️ Download Forecast CSV",
        data=csv_data,
        file_name="sales_forecast.csv",
        mime="text/csv"
    )
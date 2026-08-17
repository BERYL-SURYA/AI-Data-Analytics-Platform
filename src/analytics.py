def calculate_kpis(df):
    """
    Calculate key business performance indicators.
    """

    total_revenue = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order_ID"].nunique()
    total_units = df["Quantity"].sum()

    average_order_value = total_revenue / total_orders

    profit_margin = (
        total_profit / total_revenue
    ) * 100

    top_product = (
        df.groupby("Product")["Sales"]
        .sum()
        .idxmax()
    )

    top_region = (
        df.groupby("Region")["Sales"]
        .sum()
        .idxmax()
    )

    return {
        "total_revenue": total_revenue,
        "total_profit": total_profit,
        "total_orders": total_orders,
        "total_units": total_units,
        "average_order_value": average_order_value,
        "profit_margin": profit_margin,
        "top_product": top_product,
        "top_region": top_region
    }
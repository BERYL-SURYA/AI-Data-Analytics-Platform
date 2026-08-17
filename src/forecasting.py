import pandas as pd
from sklearn.linear_model import LinearRegression


def prepare_monthly_sales(df):
    """
    Convert transaction-level sales data
    into monthly sales totals.
    """

    df = df.copy()

    df["Date"] = pd.to_datetime(df["Date"])

    monthly_sales = (
        df.groupby(
            df["Date"].dt.to_period("M")
        )["Sales"]
        .sum()
        .reset_index()
    )

    monthly_sales["Date"] = (
        monthly_sales["Date"]
        .dt.to_timestamp()
    )

    return monthly_sales


def forecast_sales(df, months=3):
    """
    Forecast future monthly sales using
    linear regression.
    """

    monthly_sales = prepare_monthly_sales(df)

    # Create numerical time index
    monthly_sales["Month_Number"] = range(
        len(monthly_sales)
    )

    X = monthly_sales[
        ["Month_Number"]
    ]

    y = monthly_sales["Sales"]

    # Train model
    model = LinearRegression()

    model.fit(X, y)

    # Future months
    future_numbers = range(
        len(monthly_sales),
        len(monthly_sales) + months
    )

    future_X = pd.DataFrame({
        "Month_Number": list(future_numbers)
    })

    predictions = model.predict(
        future_X
    )

    # Generate future dates
    last_date = monthly_sales["Date"].max()

    future_dates = pd.date_range(
        start=last_date + pd.offsets.MonthBegin(1),
        periods=months,
        freq="MS"
    )

    forecast = pd.DataFrame({
        "Date": future_dates,
        "Sales": predictions
    })

    return monthly_sales, forecast

def evaluate_forecast_model(df, test_size=3):
    """
    Evaluate the forecasting model using the
    last few months as unseen test data.
    """

    monthly_sales = prepare_monthly_sales(df)

    # Need enough data for train + test
    if len(monthly_sales) <= test_size:
        return None

    # Create time feature
    monthly_sales["Month_Number"] = range(
        len(monthly_sales)
    )

    # Split chronologically
    train = monthly_sales.iloc[:-test_size]
    test = monthly_sales.iloc[-test_size:]

    X_train = train[["Month_Number"]]
    y_train = train["Sales"]

    X_test = test[["Month_Number"]]
    y_test = test["Sales"]

    # Train model
    model = LinearRegression()

    model.fit(
        X_train,
        y_train
    )

    # Predict test data
    predictions = model.predict(X_test)

    # Calculate errors
    from sklearn.metrics import (
        mean_absolute_error,
        mean_squared_error,
        r2_score
    )

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = mean_squared_error(
        y_test,
        predictions
    ) ** 0.5

    r2 = r2_score(
        y_test,
        predictions
    )

    return {
        "mae": mae,
        "rmse": rmse,
        "r2": r2
    }


def prepare_ml_features(df):
    """
    Create time-series features for machine learning.
    """

    monthly_sales = prepare_monthly_sales(df)

    monthly_sales["Month_Number"] = range(
        len(monthly_sales)
    )

    monthly_sales["Month"] = (
        monthly_sales["Date"].dt.month
    )

    # Previous month sales
    monthly_sales["Lag_1"] = (
        monthly_sales["Sales"].shift(1)
    )

    # Previous 2 months
    monthly_sales["Lag_2"] = (
        monthly_sales["Sales"].shift(2)
    )

    # Previous 3 months
    monthly_sales["Lag_3"] = (
        monthly_sales["Sales"].shift(3)
    )

    # 3-month rolling average
    monthly_sales["Rolling_Mean_3"] = (
        monthly_sales["Sales"]
        .shift(1)
        .rolling(3)
        .mean()
    )

    return monthly_sales


def improved_forecast_model(df, test_size=3):
    """
    Train and evaluate an improved sales forecasting model
    using lag and rolling-average features.
    """

    from sklearn.ensemble import RandomForestRegressor
    from sklearn.metrics import (
        mean_absolute_error,
        mean_squared_error,
        r2_score
    )

    data = prepare_ml_features(df)

    # Remove rows where lag features are unavailable
    data = data.dropna().reset_index(drop=True)

    # Make sure we have enough data
    if len(data) <= test_size:
        return None

    # Features
    features = [
        "Month_Number",
        "Month",
        "Lag_1",
        "Lag_2",
        "Lag_3",
        "Rolling_Mean_3"
    ]

    X = data[features]
    y = data["Sales"]

    # Chronological train/test split
    X_train = X.iloc[:-test_size]
    X_test = X.iloc[-test_size:]

    y_train = y.iloc[:-test_size]
    y_test = y.iloc[-test_size:]

    # Train Random Forest
    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )

    model.fit(
        X_train,
        y_train
    )

    # Predictions
    predictions = model.predict(X_test)

    # Metrics
    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = mean_squared_error(
        y_test,
        predictions
    ) ** 0.5

    r2 = r2_score(
        y_test,
        predictions
    )

    return {
        "mae": mae,
        "rmse": rmse,
        "r2": r2
    }


def compare_models(df, test_size=3):
    """
    Compare multiple forecasting models using
    chronological train/test evaluation.
    """

    from sklearn.linear_model import LinearRegression
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.metrics import (
        mean_absolute_error,
        mean_squared_error,
        r2_score
    )

    data = prepare_ml_features(df)

    data = data.dropna().reset_index(drop=True)

    if len(data) <= test_size:
        return None

    features = [
        "Month_Number",
        "Month",
        "Lag_1",
        "Lag_2",
        "Lag_3",
        "Rolling_Mean_3"
    ]

    X = data[features]
    y = data["Sales"]

    X_train = X.iloc[:-test_size]
    X_test = X.iloc[-test_size:]

    y_train = y.iloc[:-test_size]
    y_test = y.iloc[-test_size:]

    models = {
        "Linear Regression": LinearRegression(),

        "Random Forest": RandomForestRegressor(
            n_estimators=200,
            random_state=42
        )
    }

    results = []

    for name, model in models.items():

        model.fit(
            X_train,
            y_train
        )

        predictions = model.predict(
            X_test
        )

        mae = mean_absolute_error(
            y_test,
            predictions
        )

        rmse = mean_squared_error(
            y_test,
            predictions
        ) ** 0.5

        r2 = r2_score(
            y_test,
            predictions
        )

        results.append({
            "Model": name,
            "MAE": mae,
            "RMSE": rmse,
            "R2": r2
        })

    return pd.DataFrame(results)


def naive_forecast_evaluation(df, test_size=3):
    """
    Evaluate a naive forecasting baseline.

    The prediction for each month is the
    previous month's actual sales.
    """

    monthly_sales = prepare_monthly_sales(df)

    if len(monthly_sales) <= test_size:
        return None

    actual = monthly_sales["Sales"].iloc[-test_size:]

    predictions = (
        monthly_sales["Sales"]
        .shift(1)
        .iloc[-test_size:]
    )

    from sklearn.metrics import (
        mean_absolute_error,
        mean_squared_error,
        r2_score
    )

    mae = mean_absolute_error(
        actual,
        predictions
    )

    rmse = mean_squared_error(
        actual,
        predictions
    ) ** 0.5

    r2 = r2_score(
        actual,
        predictions
    )

    return {
        "mae": mae,
        "rmse": rmse,
        "r2": r2
    }

def holt_forecast_evaluation(df, test_size=3):
    """
    Evaluate Holt's Exponential Smoothing model
    using a chronological train/test split.
    """

    from statsmodels.tsa.holtwinters import Holt
    from sklearn.metrics import (
        mean_absolute_error,
        mean_squared_error,
        r2_score
    )

    monthly_sales = prepare_monthly_sales(df)

    if len(monthly_sales) <= test_size:
        return None

    train = monthly_sales.iloc[:-test_size]
    test = monthly_sales.iloc[-test_size:]

    train_values = train["Sales"].values
    actual = test["Sales"].values

    # Train Holt's model
    model = Holt(
        train_values,
        initialization_method="estimated"
    )

    fitted_model = model.fit(
        optimized=True
    )

    # Forecast test period
    predictions = fitted_model.forecast(
        test_size
    )

    mae = mean_absolute_error(
        actual,
        predictions
    )

    rmse = mean_squared_error(
        actual,
        predictions
    ) ** 0.5

    r2 = r2_score(
        actual,
        predictions
    )

    return {
        "mae": mae,
        "rmse": rmse,
        "r2": r2
    }

def holt_forecast(df, months=3):
    """
    Generate future monthly sales forecasts
    using Holt's Exponential Smoothing.
    """

    from statsmodels.tsa.holtwinters import Holt

    monthly_sales = prepare_monthly_sales(df)

    if len(monthly_sales) < 4:
        return monthly_sales, pd.DataFrame()

    sales_values = monthly_sales["Sales"].values

    model = Holt(
        sales_values,
        initialization_method="estimated"
    )

    fitted_model = model.fit(
        optimized=True
    )

    predictions = fitted_model.forecast(
        months
    )

    last_date = monthly_sales["Date"].max()

    future_dates = pd.date_range(
        start=last_date + pd.offsets.MonthBegin(1),
        periods=months,
        freq="MS"
    )

    forecast = pd.DataFrame({
        "Date": future_dates,
        "Sales": predictions
    })

    return monthly_sales, forecast
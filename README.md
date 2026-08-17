# 📊 AI Data Analytics Platform


> 🚀 **Live Demo:** https://ai-data-analytics-berylsurya.streamlit.app/


> 💻 **GitHub:** https://github.com/BERYL-SURYA/AI-Data-Analytics-Platform



# 📊 AI Data Analytics Platform

> 🚀 **Live Demo:** https://ai-data-analytics-berylsurya.streamlit.app/

> 💻 **GitHub:** https://github.com/BERYL-SURYA/AI-Data-Analytics-Platform

An interactive business analytics platform built with Python, Pandas, Plotly, Streamlit, and machine learning.
An interactive business analytics platform built with Python, Pandas, Plotly, Streamlit, and machine learning.

The application allows users to upload sales data, explore business KPIs, interactively filter the dataset, visualize sales performance, generate revenue forecasts, evaluate forecasting performance, and download predictions.

---

## 🚀 Features

### 📂 CSV Data Upload
Upload a sales CSV dataset directly through the web application.

### 📊 Business KPI Dashboard
Automatically calculates:

- Total Revenue
- Total Profit
- Total Orders
- Units Sold
- Average Order Value
- Profit Margin
- Top Product
- Top Region

### 🎛️ Interactive Filtering

Analyze the dataset using:

- Region
- Category
- Product

All KPIs and visualizations update dynamically based on the selected filters.

### 📈 Interactive Visualizations

The dashboard provides:

- Monthly Revenue Trend
- Revenue by Product
- Revenue by Region
- Profit by Category

Charts are built using Plotly.

### 🔮 Sales Forecasting

The application uses Holt Exponential Smoothing to forecast future monthly revenue.

Users can select a forecast horizon between:

- 1 month
- 12 months

### 🤖 Model Evaluation

The forecasting model is evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

The evaluation uses a chronological holdout period to test forecasting performance.

### 📥 Forecast Export

Users can download future revenue predictions as a CSV file.

---

## 🏗️ Project Architecture

```text
AI-Data-Analytics-Platform
│
├── app/
│   └── dashboard.py
│
├── data/
│   └── sales_data.csv
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── src/
│   ├── __init__.py
│   ├── analytics.py
│   └── forecasting.py
│
├── requirements.txt
├── README.md
└── .gitignore
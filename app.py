# ==========================================================
# AI Portfolio Optimizer
# ==========================================================

import streamlit as st
import numpy as np
import pandas as pd
import yfinance as yf
import plotly.express as px

from scipy.optimize import minimize

# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title="AI Portfolio Optimizer",
    page_icon="📈",
    layout="wide"
)

st.title("📈 AI Portfolio Optimizer")
st.markdown(
    "Optimize your investment portfolio using **Modern Portfolio Theory** and **SLSQP Optimization**."
)

# ----------------------------------------------------------
# Sidebar
# ----------------------------------------------------------

st.sidebar.header("Portfolio Settings")

stocks = st.sidebar.multiselect(
    "Select Stocks",
    [
        "RELIANCE.NS",
        "TCS.NS",
        "INFY.NS",
        "ICICIBANK.NS",
        "HDFCBANK.NS",
        "LT.NS",
        "ITC.NS",
        "BHARTIARTL.NS"
    ],
    default=[
        "RELIANCE.NS",
        "TCS.NS",
        "INFY.NS",
        "ICICIBANK.NS"
    ]
)

start_date = st.sidebar.date_input(
    "Start Date",
    pd.to_datetime("2021-01-01")
)

end_date = st.sidebar.date_input(
    "End Date",
    pd.to_datetime("2026-01-01")
)

risk_free_rate = st.sidebar.slider(
    "Risk-Free Rate",
    0.00,
    0.15,
    0.07,
    0.01
)

optimization_method = st.sidebar.radio(
    "Optimization Method",
    [
        "Maximum Sharpe Ratio",
        "Minimum Volatility"
    ]
)

optimize = st.sidebar.button("🚀 Optimize Portfolio")

# ----------------------------------------------------------
# Download Data & Optimize
# ----------------------------------------------------------

if optimize:

    if len(stocks) < 2:
        st.error("Please select at least two stocks.")
        st.stop()

    with st.spinner("Downloading stock data..."):

        close_prices = yf.download(
            stocks,
            start=start_date,
            end=end_date,
            auto_adjust=True,
            progress=False
        )["Close"]

    close_prices = close_prices.dropna()

    daily_returns = close_prices.pct_change().dropna()

    annual_returns = daily_returns.mean() * 252

    annual_covariance = daily_returns.cov() * 252

    # ----------------------------------------------------------
    # Portfolio Functions
    # ----------------------------------------------------------

    def portfolio_return(weights):
        return np.sum(weights * annual_returns)

    def portfolio_risk(weights):
        return np.sqrt(
            np.dot(
                weights.T,
                np.dot(annual_covariance, weights)
            )
        )

    def negative_sharpe(weights):
        return -(
            (portfolio_return(weights) - risk_free_rate)
            / portfolio_risk(weights)
        )

    def minimum_volatility(weights):
        return portfolio_risk(weights)

    # ----------------------------------------------------------
    # Constraints & Bounds
    # ----------------------------------------------------------

    constraints = ({
        "type": "eq",
        "fun": lambda weights: np.sum(weights) - 1
    })

    bounds = tuple(
        (0, 1) for _ in range(len(stocks))
    )

    initial_weights = np.array(
        [1 / len(stocks)] * len(stocks)
    )

    # ----------------------------------------------------------
    # Optimize Portfolio
    # ----------------------------------------------------------

    if optimization_method == "Maximum Sharpe Ratio":

        result = minimize(
            negative_sharpe,
            initial_weights,
            method="SLSQP",
            bounds=bounds,
            constraints=constraints
        )

    else:

        result = minimize(
            minimum_volatility,
            initial_weights,
            method="SLSQP",
            bounds=bounds,
            constraints=constraints
        )

    # ----------------------------------------------------------
    # Optimized Portfolio
    # ----------------------------------------------------------

    optimal_weights = result.x

    optimized_return = portfolio_return(optimal_weights)
    optimized_risk = portfolio_risk(optimal_weights)
    optimized_sharpe = (optimized_return - risk_free_rate) / optimized_risk

    # ----------------------------------------------------------
    # Equal Weight Portfolio
    # ----------------------------------------------------------

    equal_weights = np.array(
        [1 / len(stocks)] * len(stocks)
    )

    equal_return = portfolio_return(equal_weights)
    equal_risk = portfolio_risk(equal_weights)
    equal_sharpe = (equal_return - risk_free_rate) / equal_risk

    # ----------------------------------------------------------
    # Portfolio Summary
    # ----------------------------------------------------------

    st.header("📊 Portfolio Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Expected Return", f"{optimized_return:.2%}")

    with col2:
        st.metric("Portfolio Risk", f"{optimized_risk:.2%}")

    with col3:
        st.metric("Sharpe Ratio", f"{optimized_sharpe:.2f}")

    # ----------------------------------------------------------
    # Portfolio Comparison
    # ----------------------------------------------------------

    comparison = pd.DataFrame({
        "Metric": [
            "Expected Return",
            "Portfolio Risk",
            "Sharpe Ratio"
        ],
        "Equal Weight": [
            equal_return,
            equal_risk,
            equal_sharpe
        ],
        "Optimized": [
            optimized_return,
            optimized_risk,
            optimized_sharpe
        ]
    })

    st.subheader("📋 Equal vs Optimized Portfolio")
    st.dataframe(comparison)

    # ----------------------------------------------------------
    # Portfolio Allocation
    # ----------------------------------------------------------

    allocation = pd.DataFrame({
        "Stock": stocks,
        "Allocation (%)": np.round(optimal_weights * 100, 2)
    })

    allocation = allocation.sort_values(
        by="Allocation (%)",
        ascending=False
    )

    st.subheader("📋 Optimal Portfolio Allocation")
    st.dataframe(allocation, use_container_width=True)

    # ----------------------------------------------------------
    # Allocation Pie Chart
    # ----------------------------------------------------------

    st.subheader("🥧 Portfolio Allocation")

    fig = px.pie(
        allocation,
        names="Stock",
        values="Allocation (%)",
        hole=0.4,
        title="Optimal Portfolio Allocation"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("👈 Select your stocks and click **Optimize Portfolio** to begin.")
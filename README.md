# 📈 AI Portfolio Optimizer

An AI-powered **Portfolio Optimization Web Application** built using **Streamlit**, **Modern Portfolio Theory (MPT)**, and **Sequential Least Squares Programming (SLSQP)**. The application helps investors construct an optimal portfolio by maximizing the Sharpe Ratio or minimizing portfolio volatility using live stock market data.

## 🌐 Live Demo

**Streamlit App:**  
https://ai-portfolio-optimizer-gdoz67pqyaui95oxgndszv.streamlit.app/

**GitHub Repository:**  
https://github.com/SHIVANG577/AI-Portfolio-Optimizer

---

# ✨ Features

- 📈 Live stock market data using Yahoo Finance
- 🇮🇳 Supports Indian NSE-listed stocks
- 📅 Custom date range selection
- ⚖️ Portfolio optimization using SLSQP
- 📊 Maximum Sharpe Ratio Optimization
- 🛡️ Minimum Volatility Optimization
- 📈 Historical stock price visualization
- 🔥 Correlation Heatmap
- 🥧 Interactive Portfolio Allocation Chart
- 📋 Recommended Portfolio Allocation Table
- 📊 Portfolio Summary
  - Expected Annual Return
  - Portfolio Risk (Volatility)
  - Sharpe Ratio
- 📑 Equal Weight vs Optimized Portfolio Comparison

---

# 📊 Optimization Methods

## 1. Maximum Sharpe Ratio

Finds the portfolio with the highest risk-adjusted return.

\[
Sharpe = \frac{R_p - R_f}{\sigma_p}
\]

where:

- \(R_p\) = Portfolio Return
- \(R_f\) = Risk-Free Rate
- \(\sigma_p\) = Portfolio Risk

---

## 2. Minimum Volatility

Constructs the portfolio with the lowest possible annual volatility while satisfying all portfolio constraints.

---

# 🛠 Tech Stack

- Python
- Streamlit
- NumPy
- Pandas
- SciPy
- Plotly
- Matplotlib
- yFinance

---

# 📂 Project Structure

```text
AI-Portfolio-Optimizer
│
├── images/
│   ├── Dashboard.png
│   └── result.png
│
├── app.py
├── train.ipynb
├── requirements.txt
├── README.md
├── .gitignore
└── .venv
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/SHIVANG577/AI-Portfolio-Optimizer.git
```

Go to the project

```bash
cd AI-Portfolio-Optimizer
```

Create a virtual environment

```bash
conda create -p .venv python=3.12
conda activate ./.venv
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 📷 Screenshots

## Dashboard

<p align="center">
<img src="images/Dashboard.png" width="900">
</p>

---

## Portfolio Allocation

<p align="center">
<img src="images/result.png" width="900">
</p>

---

# 🎯 Future Improvements

- Efficient Frontier Visualization
- Monte Carlo Portfolio Simulation
- Value at Risk (VaR)
- Sortino Ratio
- Portfolio Beta
- Jensen's Alpha
- Portfolio Rebalancing Suggestions
- PDF Portfolio Report Generation
- Sector-wise Diversification Analysis

---

# 👨‍💻 Developer

**Shivang Kumar**

Civil Engineering Undergraduate  
Indian Institute of Technology (IIT) Ropar

GitHub: https://github.com/SHIVANG577

---

⭐ If you found this project useful, consider giving the repository a **Star**.

# Global Market Correlation & Cluster Radar 📈🤖

This project performs a cross-market analysis between **BIST 30 (Istanbul)** and **WS30 (Wall Street)** high-volume assets. It leverages statistical correlation and Unsupervised Machine Learning (K-Means Clustering) to identify hidden patterns between Turkish and US financial markets.

## 🎯 Project Overview
In a globalized economy, local markets do not move in isolation. This tool investigates:
* **Sectoral Synergies:** Do tech giants like Microsoft (MSFT) and ASELSAN (ASELS.IS) share similar movement patterns?
* **Currency Impact:** How does the USD/TRY exchange rate correlate with blue-chip stocks?
* **Market Behavior:** Grouping assets based on mathematical behavior rather than just their industry labels.

## 🛠️ Tech Stack
* **Python:** Core programming logic.
* **yfinance:** Real-time financial data extraction.
* **Pandas:** Data manipulation and time-series analysis.
* **Scikit-Learn:** Machine Learning implementation (StandardScaler & KMeans).
* **Seaborn & Matplotlib:** Advanced data visualization.

## 📊 Key Visualizations

### 1. Correlation Heatmap
The heatmap shows the strength of the relationship between assets. A value closer to **1.0** indicates a strong positive correlation, while negative values suggest inverse movements.

![Correlation Heatmap](correlation_heatmap.png)

### 2. Machine Learning Clustering
Using the **K-Means algorithm**, assets are grouped into clusters based on their volatility and daily return characteristics. This helps in understanding risk diversification.

![Cluster Analysis](cluster_analysis.png)

## 🚀 How to Run
1. Clone the repository:
   ```bash

   git clone [https://github.com/kubilayc/Cross-Market-Correlation-ML](https://github.com/kubilayc/Cross-Market-Correlation-ML)

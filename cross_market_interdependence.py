import yfinance as yf
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

symbols = [
    "ASELS.IS", "MSFT", 
    "THYAO.IS", "AAL", 
    "AKBNK.IS", "JPM", 
    "BIMAS.IS", "AMZN", 
    "USDTRY=X"
]

data = yf.download(symbols, period="1y")['Close']
returns = data.pct_change().dropna()

corr_matrix = returns.corr()

plt.figure(figsize=(12, 10))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, fmt=".2f")
plt.title("BIST 30 vs Global Markets: High-Volume Correlation Radar")
plt.savefig('correlation_heatmap.png')
plt.show()

scaler = StandardScaler()
scaled_returns = scaler.fit_transform(returns.T)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
clusters = kmeans.fit_predict(scaled_returns)

cluster_df = pd.DataFrame({'Asset': symbols, 'Cluster': clusters})
print(cluster_df.sort_values(by="Cluster"))

plt.figure(figsize=(10, 6))
plt.scatter(scaled_returns[:, 0], scaled_returns[:, 1], c=clusters, cmap='viridis', s=100)
for i, txt in enumerate(symbols):
    plt.annotate(txt, (scaled_returns[i, 0], scaled_returns[i, 1]), fontsize=12)
plt.title("Asset Clustering based on Price Movement Patterns")
plt.grid(True)
plt.savefig('cluster_analysis.png')
plt.show()
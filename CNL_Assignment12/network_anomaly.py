
import pandas as pd
from sklearn.ensemble import IsolationForest

# Simulated network traffic
data = {
    "packet_size": [500, 520, 510, 530, 515, 525, 540, 5000, 5200, 4800],
    "packet_count": [10, 11, 10, 12, 11, 10, 12, 100, 110, 95]
}

df = pd.DataFrame(data)

print("Network Traffic:")
print(df)

# Anomaly detection
model = IsolationForest(
    contamination=0.2,
    random_state=42
)

df["Result"] = model.fit_predict(
    df[["packet_size", "packet_count"]]
)

# Display result
df["Result"] = df["Result"].map({
    1: "Normal",
    -1: "Anomaly"
})

print("\nAnomaly Detection Result:")
print(df)

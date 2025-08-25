import pandas as pd
from sklearn.ensemble import IsolationForest

# Sample log (timestamp,user,action,ip)
data = [
    ("2025-08-24 10:00", "alice", "login_success", "192.168.1.10"),
    ("2025-08-24 10:05", "bob", "login_fail", "192.168.1.15"),
    ("2025-08-24 10:07", "bob", "login_fail", "192.168.1.15"),
    ("2025-08-24 10:09", "bob", "login_fail", "192.168.1.15"),
    ("2025-08-24 10:15", "charlie", "login_success", "10.0.0.5"),
    ("2025-08-24 02:00", "david", "login_success", "203.0.113.50"), # akses jam aneh
]

df = pd.DataFrame(data, columns=["time","user","action","ip"])

# Feature extraction
df["hour"] = pd.to_datetime(df["time"]).dt.hour
df["fail"] = df["action"].apply(lambda x: 1 if "fail" in x else 0)
df["success"] = df["action"].apply(lambda x: 1 if "success" in x else 0)

# Encode user/ip sederhana (panjang string)
df["user_len"] = df["user"].apply(len)
df["ip_val"] = df["ip"].apply(lambda x: sum([int(p) for p in x.split(".")]))

features = df[["hour","fail","success","user_len","ip_val"]]

# Train anomaly detector
model = IsolationForest(contamination=0.2, random_state=42)
df["anomaly"] = model.fit_predict(features)

print("🔎 Hasil Threat Hunting")
for i,row in df.iterrows():
    tag = "⚠ Suspicious" if row["anomaly"] == -1 else "✅ Normal"
    print(f"{row['time']} | {row['user']} | {row['action']} | {row['ip']} → {tag}")

import pandas as pd

cert = pd.read_csv("data/raw/cert_user_features.csv")
logon = pd.read_csv("data/raw/logon.csv")

logon["user_code"] = logon["user"].str.split("/").str[-1]

print("CERT Sample Users")
print(cert["user"].head(20).tolist())

print("\nLOGON Sample Users")
print(logon["user_code"].head(20).tolist())
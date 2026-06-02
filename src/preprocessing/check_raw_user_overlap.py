import pandas as pd

logon = pd.read_csv("data/raw/logon.csv")
device = pd.read_csv("data/raw/device.csv")

http = pd.read_csv(
    "data/raw/http.csv",
    header=None,
    names=["id","date","user","pc","url"]
)

logon_users = set(logon["user"].str.split("/").str[-1].unique())
device_users = set(device["user"].str.split("/").str[-1].unique())
http_users = set(http["user"].str.split("/").str[-1].unique())

print("LOGON USERS :", len(logon_users))
print("DEVICE USERS:", len(device_users))
print("HTTP USERS  :", len(http_users))

print("\nLogon ∩ Device =", len(logon_users & device_users))
print("Logon ∩ HTTP   =", len(logon_users & http_users))
print("Device ∩ HTTP  =", len(device_users & http_users))
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/raw")

datasets = {
    "CERT": DATA_PATH / "cert_user_features.csv",
    "LOGON": DATA_PATH / "logon.csv",
    "DEVICE": DATA_PATH / "device.csv",
}

# HTTP needs special handling because it has no header
http_df = pd.read_csv(
    DATA_PATH / "http.csv",
    header=None,
    names=["id", "date", "user", "pc", "url"]
)

datasets_loaded = {
    "HTTP": http_df
}

for name, path in datasets.items():
    df = pd.read_csv(path)
    datasets_loaded[name] = df

print("\n" + "=" * 60)
print("AI GUARD DATA QUALITY REPORT")
print("=" * 60)

for name, df in datasets_loaded.items():

    print(f"\nDATASET : {name}")
    print("-" * 40)

    print(f"Rows      : {len(df)}")
    print(f"Columns   : {len(df.columns)}")

    print("\nColumn Names:")
    print(list(df.columns))

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nData Types:")
    print(df.dtypes)

    memory_mb = df.memory_usage(deep=True).sum() / (1024 * 1024)

    print(f"\nMemory Usage : {memory_mb:.2f} MB")

print("\n")
print("=" * 60)
print("CHECK COMPLETE")
print("=" * 60)
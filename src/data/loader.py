from pathlib import Path
import pandas as pd

RAW_DATA = Path("data/raw")


def verify_datasets():
    files = [
        "cert_user_features.csv",
        "logon.csv",
        "device.csv",
        "http.csv"
    ]

    print("\n========== DATASET CHECK ==========\n")

    for file in files:
        file_path = RAW_DATA / file

        if not file_path.exists():
            print(f"[MISSING] {file}")
            continue

        df = pd.read_csv(file_path)

        print(f"\nFile: {file}")
        print(f"Shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")

    ldap_path = RAW_DATA / "LDAP"

    if ldap_path.exists():
        ldap_files = list(ldap_path.glob("*.csv"))
        print(f"\nLDAP files found: {len(ldap_files)}")
    else:
        print("\nLDAP folder missing")


if __name__ == "__main__":
    verify_datasets()
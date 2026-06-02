from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw")


def load_logon():
    return pd.read_csv(
        RAW_PATH / "logon.csv"
    )


def load_device():
    return pd.read_csv(
        RAW_PATH / "device.csv"
    )


def load_http():
    return pd.read_csv(
        RAW_PATH / "http.csv",
        header=None,
        names=[
            "id",
            "date",
            "user",
            "pc",
            "url"
        ]
    )


def load_cert_features():
    return pd.read_csv(
        RAW_PATH / "cert_user_features.csv"
    )


if __name__ == "__main__":

    logon = load_logon()
    device = load_device()
    http = load_http()
    cert = load_cert_features()

    print("\nLOGON")
    print(logon.head())

    print("\nDEVICE")
    print(device.head())

    print("\nHTTP")
    print(http.head())

    print("\nCERT")
    print(cert.head())
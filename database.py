import pandas as pd
import sqlite3
import zipfile
import urllib.request
import io
from pathlib import Path

BASE_DIR = Path(__file__).parent

def create_database():

    db_path = BASE_DIR / "ecommerce.db"

    if db_path.exists():
        return

    csv_path = BASE_DIR / "Online_Retail.csv"

    if csv_path.exists():
        df = pd.read_csv(csv_path, encoding="latin1")

        df["InvoiceDate"] = pd.to_datetime(
            df["InvoiceDate"],
            format="%m/%d/%y %H:%M"
        )

    else:
        url = (
            "https://archive.ics.uci.edu/static/"
            "public/352/online+retail.zip"
        )

        with urllib.request.urlopen(url) as response:
            archive = zipfile.ZipFile(
                io.BytesIO(response.read())
            )

            filename = next(
                name for name in archive.namelist()
                if name.endswith(".xlsx")
            )

            df = pd.read_excel(
                archive.open(filename),
                engine="openpyxl"
            )

    df = df.drop_duplicates()

    df = df[
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    ].copy()

    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    df["Month"] = (
        df["InvoiceDate"].dt.to_period("M").astype(str)
    )

    with sqlite3.connect(db_path) as conn:
        df.to_sql(
            "sales",
            conn,
            if_exists="replace",
            index=False
        )
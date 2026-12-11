import os
import logging
import pandas as pd
from sqlalchemy import create_engine, URL
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def extract(file_path: str) -> pd.DataFrame:
    logging.info(f"EXTRACT: Reading raw CSV from '{file_path}'...")
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"CSV file not found at {file_path}")

    df = pd.read_csv(file_path)
    logging.info(f"EXTRACT COMPLETE: Loaded {len(df)} rows and {len(df.columns)} columns.")
    return df


def transform(df: pd.DataFrame) -> pd.DataFrame:
    logging.info("TRANSFORM: Starting data cleaning and transformation...")
    initial_rows = len(df)

    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    df = df.drop_duplicates().copy()
    logging.info(f"Removed {initial_rows - len(df)} duplicate row(s).")

    df = df.dropna(subset=["order_id"])

    text_cols = ["customer_name", "city", "category"]
    for col in text_cols:
        df[col] = df[col].fillna("Unknown").astype(str).str.strip().str.title()

    df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")
    df = df.dropna(subset=["order_date"])

    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0).astype(int)
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    df["unit_price"] = df["unit_price"].fillna(
        df.groupby("category")["unit_price"].transform("median")
    )
    df["unit_price"] = df["unit_price"].fillna(df["unit_price"].median()).round(2)

    df = df[df["quantity"] > 0].copy()

    df["total_amount"] = (df["quantity"] * df["unit_price"]).round(2)
    df["etl_loaded_at"] = pd.Timestamp.now()

    logging.info(f"TRANSFORM COMPLETE: {len(df)} clean rows ready for database load.")
    return df


def load(df: pd.DataFrame, table_name: str) -> None:
    logging.info(f"LOAD: Connecting to PostgreSQL and writing to '{table_name}'...")
    load_dotenv()

    connection_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME"),
    )
    engine = create_engine(connection_url)

    with engine.begin() as connection:
        df.to_sql(
            name=table_name,
            con=connection,
            if_exists="replace",
            index=False
        )

    logging.info(f"LOAD COMPLETE: Successfully loaded {len(df)} rows into '{table_name}'.")


if __name__ == "__main__":
    RAW_CSV_PATH = "data/raw_sales.csv"
    TARGET_TABLE = "clean_sales"

    raw_df = extract(RAW_CSV_PATH)
    clean_df = transform(raw_df)
    load(clean_df, TARGET_TABLE)
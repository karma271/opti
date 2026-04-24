from pathlib import Path

import polars as pl


def read_data(path: Path):
    try:
        print(f"[INFO] Reading data from {path}")
        return pl.read_csv(path)
    except Exception as e:
        print(f"[ERROR] Error reading data from {path}")
        raise e


if __name__ == "__main__":
    DATA_DIR = Path("data")
    SB_DATA = DATA_DIR / "sb_stores.csv"

    print(SB_DATA)

    df = read_data(SB_DATA)

    print(df)

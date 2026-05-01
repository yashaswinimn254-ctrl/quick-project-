from pathlib import Path

import pandas as pd


def preprocess_orders(input_path: Path, output_path: Path) -> pd.DataFrame:
    df = pd.read_csv(input_path)

    datetime_cols = ["order_time", "pickup_time", "delivery_time"]
    for col in datetime_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    df = df.dropna(subset=datetime_cols).copy()

    df["delivery_time_minutes"] = (
        (df["delivery_time"] - df["order_time"]).dt.total_seconds() / 60
    ).round(2)
    df["pickup_delay"] = (
        (df["pickup_time"] - df["order_time"]).dt.total_seconds() / 60
    ).round(2)
    df["delivery_delay"] = (
        (df["delivery_time"] - df["pickup_time"]).dt.total_seconds() / 60
    ).round(2)
    df["is_sla_met"] = (df["delivery_time_minutes"] <= 10).astype(int)
    df["hour"] = df["order_time"].dt.hour

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    return df


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    input_path = project_root / "data" / "orders.csv"
    output_path = project_root / "data" / "processed_orders.csv"

    if not input_path.exists():
        raise FileNotFoundError(
            f"Input file not found: {input_path}. Run data_generator.py first."
        )

    processed = preprocess_orders(input_path, output_path)
    print(f"Processed {len(processed)} rows at {output_path}")


if __name__ == "__main__":
    main()

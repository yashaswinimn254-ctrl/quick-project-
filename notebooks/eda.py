from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def run_eda(processed_path: Path) -> None:
    df = pd.read_csv(processed_path)

    sla_pct = df["is_sla_met"].mean() * 100
    print(f"SLA met percentage: {sla_pct:.2f}%")

    sns.set_style("whitegrid")

    plt.figure(figsize=(8, 5))
    sns.histplot(df["delivery_time_minutes"], bins=25, kde=True, color="teal")
    plt.title("Delivery Time Distribution")
    plt.xlabel("Delivery Time (minutes)")
    plt.ylabel("Number of Orders")
    plt.tight_layout()
    plt.show()

    sla_by_hour = df.groupby("hour", as_index=False)["is_sla_met"].mean()
    sla_by_hour["is_sla_met"] = sla_by_hour["is_sla_met"] * 100

    plt.figure(figsize=(10, 5))
    sns.lineplot(data=sla_by_hour, x="hour", y="is_sla_met", marker="o")
    plt.title("SLA by Hour")
    plt.xlabel("Hour of Day")
    plt.ylabel("SLA Met (%)")
    plt.tight_layout()
    plt.show()

    sla_by_location = df.groupby("location", as_index=False)["is_sla_met"].mean()
    sla_by_location["is_sla_met"] = sla_by_location["is_sla_met"] * 100

    plt.figure(figsize=(8, 5))
    sns.barplot(data=sla_by_location, x="location", y="is_sla_met", palette="viridis")
    plt.title("SLA by Location")
    plt.xlabel("Location")
    plt.ylabel("SLA Met (%)")
    plt.tight_layout()
    plt.show()


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    processed_path = project_root / "data" / "processed_orders.csv"

    if not processed_path.exists():
        raise FileNotFoundError(
            f"Processed file not found: {processed_path}. Run preprocessing.py first."
        )

    run_eda(processed_path)


if __name__ == "__main__":
    main()

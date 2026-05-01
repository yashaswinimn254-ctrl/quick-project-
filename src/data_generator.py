from datetime import timedelta
from pathlib import Path

import numpy as np
import pandas as pd


def generate_orders(n_rows: int = 1000, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    locations = ["Indiranagar", "Whitefield", "BTM"]
    traffic_levels = ["low", "medium", "high"]

    # Generate random order timestamps over one week.
    start_time = pd.Timestamp("2026-01-01 08:00:00")
    end_time = pd.Timestamp("2026-01-08 23:00:00")
    total_seconds = int((end_time - start_time).total_seconds())
    offsets = rng.integers(0, total_seconds, size=n_rows)
    order_times = [start_time + timedelta(seconds=int(offset)) for offset in offsets]

    distances = rng.uniform(0.8, 8.0, size=n_rows).round(2)
    traffic = rng.choice(traffic_levels, size=n_rows, p=[0.35, 0.4, 0.25])
    locations_sampled = rng.choice(locations, size=n_rows, p=[0.4, 0.35, 0.25])

    pickup_delay = []
    delivery_duration = []
    pickup_times = []
    delivery_times = []

    traffic_factor = {"low": 1.0, "medium": 1.35, "high": 1.8}

    for i in range(n_rows):
        pickup_minutes = max(1, int(rng.normal(2.2, 0.9)))
        trip_minutes = max(
            2,
            int(
                distances[i] * 1.1 * traffic_factor[traffic[i]]
                + rng.normal(1.8, 1.0)
            ),
        )

        pickup_delay.append(pickup_minutes)
        delivery_duration.append(trip_minutes)

        pickup_time = order_times[i] + timedelta(minutes=pickup_minutes)
        delivery_time = pickup_time + timedelta(minutes=trip_minutes)
        pickup_times.append(pickup_time)
        delivery_times.append(delivery_time)

    orders = pd.DataFrame(
        {
            "order_id": [f"ORD{i:05d}" for i in range(1, n_rows + 1)],
            "order_time": order_times,
            "pickup_time": pickup_times,
            "delivery_time": delivery_times,
            "location": locations_sampled,
            "distance_km": distances,
            "traffic": traffic,
        }
    )

    return orders.sort_values("order_time").reset_index(drop=True)


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    output_dir = project_root / "data"
    output_dir.mkdir(parents=True, exist_ok=True)

    orders = generate_orders(n_rows=1000, seed=42)
    output_path = output_dir / "orders.csv"
    orders.to_csv(output_path, index=False)

    print(f"Generated {len(orders)} rows at {output_path}")


if __name__ == "__main__":
    main()

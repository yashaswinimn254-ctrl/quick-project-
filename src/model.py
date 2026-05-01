from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


def train_model(data_path: Path) -> float:
    df = pd.read_csv(data_path)

    features = ["location", "distance_km", "traffic", "pickup_delay", "hour"]
    target = "is_sla_met"

    model_df = df[features + [target]].dropna().copy()
    X = pd.get_dummies(model_df[features], drop_first=True)
    y = model_df[target].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    return accuracy


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    data_path = project_root / "data" / "processed_orders.csv"

    if not data_path.exists():
        raise FileNotFoundError(
            f"Processed file not found: {data_path}. Run preprocessing.py first."
        )

    accuracy = train_model(data_path)
    print(f"Model accuracy: {accuracy:.4f}")


if __name__ == "__main__":
    main()

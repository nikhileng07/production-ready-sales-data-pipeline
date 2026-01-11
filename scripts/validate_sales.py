import pandas as pd
import os
import sys

RAW_BASE = "data/raw/sales"
REJECTED_BASE = "data/rejected/sales"

def validate(execution_date):
    input_dir = f"{RAW_BASE}/{execution_date}"
    rejected_dir = f"{REJECTED_BASE}/{execution_date}"

    os.makedirs(rejected_dir, exist_ok=True)

    for file in os.listdir(input_dir):
        if not file.endswith(".csv"):
            continue

        df = pd.read_csv(os.path.join(input_dir, file))

        bad = df[
            (df["order_id"].isna()) |
            (df["quantity"] <= 0) |
            (df["unit_price"] <= 0)
        ]

        good = df.drop(bad.index)

        if not bad.empty:
            bad.to_csv(
                os.path.join(rejected_dir, f"rejected_{file}"),
                index=False
            )

        good.to_csv(
            os.path.join(input_dir, f"clean_{file}"),
            index=False
        )

        print(f"[VALIDATED] {file}")

if __name__ == "__main__":
    execution_date = os.environ.get("EXECUTION_DATE")
    if not execution_date:
        sys.exit("EXECUTION_DATE not set")

    validate(execution_date)

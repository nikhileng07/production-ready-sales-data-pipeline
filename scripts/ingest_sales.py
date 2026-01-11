import os
import shutil
import sys

RAW_BASE = "sales_batch_pipeline/data/raw/sales"

def ingest(execution_date):
    src = f"sales_batch_pipeline/external_producers/sales/{execution_date}"
    dest = f"{RAW_BASE}/{execution_date}"

    os.makedirs(dest, exist_ok=True)

    for file in os.listdir(src):
        shutil.copy(
            os.path.join(src, file),
            os.path.join(dest, file)
        )

    print(f"[INGESTION SUCCESS] Date: {execution_date}")

if __name__ == "__main__":
    execution_date = os.environ.get("EXECUTION_DATE")
    if not execution_date:
        sys.exit("EXECUTION_DATE not set")
    ingest(execution_date)

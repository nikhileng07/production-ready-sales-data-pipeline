import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lit

spark = SparkSession.builder \
    .appName("SalesBatchTransformation") \
    .getOrCreate()

execution_date = os.environ.get("EXECUTION_DATE")

if not execution_date:
    raise Exception("EXECUTION_DATE not set")

input_path = f"data/raw/sales/{execution_date}/clean_*.csv"
output_path = "data/processed/sales"

df = spark.read.option("header", True).csv(input_path)

df = df.withColumn("quantity", col("quantity").cast("int")) \
       .withColumn("unit_price", col("unit_price").cast("double")) \
       .withColumn("total_amount", col("quantity") * col("unit_price")) \
       .withColumn("ingestion_date", lit(execution_date))

df.write \
  .mode("overwrite") \
  .partitionBy("order_date", "producer_id") \
  .parquet(output_path)

print("[SPARK SUCCESS] Parquet data written")

spark.stop()

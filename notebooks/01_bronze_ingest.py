from pyspark.sql.functions import current_timestamp, lit

base_path = "/FileStore/customer_360"
raw_path = f"{base_path}/data"
bronze_path = f"{base_path}/bronze"

customers_raw = (
    spark.read.option("header", True).option("inferSchema", True)
    .csv(f"{raw_path}/customers.csv")
)

products_raw = (
    spark.read.option("header", True).option("inferSchema", True)
    .csv(f"{raw_path}/products.csv")
)

orders_raw = (
    spark.read.option("header", True).option("inferSchema", True)
    .csv(f"{raw_path}/orders.csv")
)

def add_bronze_metadata(df, source_name):
    return df.withColumn("ingested_at", current_timestamp()).withColumn("source", lit(source_name))

customers_bronze = add_bronze_metadata(customers_raw, "customers_csv")
products_bronze  = add_bronze_metadata(products_raw, "products_csv")
orders_bronze    = add_bronze_metadata(orders_raw, "orders_csv")

customers_bronze.write.format("delta").mode("overwrite").save(f"{bronze_path}/customers")
products_bronze.write.format("delta").mode("overwrite").save(f"{bronze_path}/products")
orders_bronze.write.format("delta").mode("overwrite").save(f"{bronze_path}/orders")

import logging
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, upper, current_timestamp
from schema import customer_schema, product_schema

# Configure Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    logger.info("Initializing Spark Session for Retail ETL Pipeline...")
    spark = SparkSession.builder \
        .appName("RetailMultiSourceETL Pipeline") \
        .getOrCreate()

    # Define File Paths
    raw_customers_path = "data/raw/customers.json"
    raw_products_path = "data/raw/products.json"
    output_parquet_path = "data/output/retail_transformed_parquet"

    # 1. Read Raw Customer Data with Explicit Schema
    logger.info("Reading raw customers dataset...")
    df_customers = spark.read \
        .schema(customer_schema) \
        .option("multiline", "true") \
        .json(raw_customers_path)

    # 2. Read Raw Product Data with Explicit Schema
    logger.info("Reading raw products dataset...")
    df_products = spark.read \
        .schema(product_schema) \
        .option("multiline", "true") \
        .json(raw_products_path)

    # 3. Data Transformations & Column Standardizations
    logger.info("Applying data transformations and cleansing...")
    df_customers_clean = df_customers \
        .withColumn("city", upper(col("city"))) \
        .withColumn("state", upper(col("state"))) \
        .withColumnRenamed("customer_id", "cust_id")

    df_products_clean = df_products \
        .withColumn("product_category", upper(col("product_category"))) \
        .withColumnRenamed("product_id", "prod_id")

    # 4. Perform Relational Join
    logger.info("Joining datasets...")
    # Join logic based on your schema attributes
    final_df = df_customers_clean.crossJoin(df_products_clean) \
        .withColumn("processed_at", current_timestamp())

    # 5. Output in High-Performance Parquet Format
    logger.info(f"Writing transformed data to Parquet target: {output_parquet_path}")
    final_df.write \
        .mode("overwrite") \
        .parquet(output_parquet_path)

    logger.info("Retail ETL Job Completed Successfully!")
    spark.stop()

if __name__ == "__main__":
    main()
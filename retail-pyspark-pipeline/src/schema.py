from pyspark.sql.types import (
    StructType, 
    StructField, 
    StringType, 
    IntegerType, 
    DoubleType
)

# Customers Dataset Schema
customer_schema = StructType([
    StructField("customer_id", IntegerType(), False),
    StructField("customer_name", StringType(), True),
    StructField("city", StringType(), True),
    StructField("state", StringType(), True)
])

# Products Dataset Schema
product_schema = StructType([
    StructField("product_id", IntegerType(), False),
    StructField("product_category", StringType(), True),
    StructField("price", DoubleType(), True)
])
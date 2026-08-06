\# Multi-Source Retail PySpark ETL Pipeline



A production-ready PySpark ETL pipeline designed to ingest, cleanse, transform, and aggregate semi-structured retail data across multiple sources into optimized columnar storage.



\---



\## Architecture Overview



```text

\[ Raw JSON Sources ] ──> \[ Schema Validation ] ──> \[ PySpark ETL Engine ] ──> \[ Parquet Target Layer ]

(customers \& products)   (Explicit StructType)   (Cleansing \& Joins)        (Optimized Analytics Storage)


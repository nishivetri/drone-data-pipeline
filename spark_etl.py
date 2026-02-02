from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("DroneETL").getOrCreate()

gps = spark.read.csv("data/drone_gps.csv", header=True, inferSchema=True)
sensor = spark.read.csv("data/drone_sensor.csv", header=True, inferSchema=True)

gps_clean = gps.dropDuplicates().dropna(subset=["latitude", "longitude"])
sensor_clean = sensor.dropDuplicates()

joined_df = gps_clean.join(sensor_clean, ["drone_id", "timestamp"], "inner")

validated_df = joined_df.filter(col("battery") > 20)

validated_df.write.mode("overwrite").parquet("output/processed_data")

spark.stop()

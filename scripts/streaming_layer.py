import os
import time
import json
from pyspark.sql import SparkSession

# ENV FIX (WAJIB di Windows)
os.environ["HADOOP_HOME"] = "C:\\hadoop"
os.environ["PYSPARK_PYTHON"] = "python"
os.environ["PYSPARK_DRIVER_PYTHON"] = "python"

# Spark session
spark = SparkSession.builder \
    .appName("StreamingPipeline") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

input_folder = "stream_data"
output_folder = "data/serving"

os.makedirs(output_folder, exist_ok=True)

processed_files = set()

print("Streaming pipeline started...")

while True:
    files = os.listdir(input_folder)

    for file in files:
        if file.endswith(".json") and file not in processed_files:

            file_path = os.path.join(input_folder, file)

            print(f"Processing {file}")

            # baca pakai spark
            df = spark.read.json(file_path)
            df.show()

            # convert ke pandas biar aman (no Hadoop error)
            pdf = df.toPandas()

            output_file = os.path.join(output_folder, "stream_output.json")

            # simpan manual (append)
            with open(output_file, "a") as f:
                for record in pdf.to_dict(orient="records"):
                    json.dump(record, f)
                    f.write("\n")

            processed_files.add(file)

    time.sleep(5)
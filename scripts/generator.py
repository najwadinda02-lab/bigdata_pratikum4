import json
import time
import random
from datetime import datetime
import os

output_folder = "stream_data"
os.makedirs(output_folder, exist_ok=True)

cities = ["Jakarta", "Bandung", "Surabaya", "Medan", "Bali"]
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphone"]

transaction_id = 1

print("Generator started...")

while True:
    data = {
        "transaction_id": transaction_id,
        "city": random.choice(cities),
        "product": random.choice(products),
        "price": random.randint(100, 2000),
        "quantity": random.randint(1, 5),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    filename = f"{output_folder}/transaction_{transaction_id}.json"

    with open(filename, "w") as f:
        json.dump(data, f)

    # tampilkan ke terminal (biar mirip modul)
    print(f"Generated: {data}")

    transaction_id += 1
    time.sleep(3)
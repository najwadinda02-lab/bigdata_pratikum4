import json
import random
import time
from datetime import datetime
import os

# daftar kota
cities = ["Jakarta", "Bandung", "Surabaya", "Medan", "Bali"]

# daftar produk
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphone"]

# memastikan folder stream_data ada
os.makedirs("../stream_data", exist_ok=True)

transaction_id = 1

while True:

    transaction = {
        "transaction_id": transaction_id,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "city": random.choice(cities),
        "product": random.choice(products),
        "price": random.randint(100, 2000),
        "quantity": random.randint(1, 5)
    }

    file_name = f"stream_data/transaction_{transaction_id}.json"

    with open(file_name, "w") as f:
        json.dump(transaction, f)

    print(f"Generated {file_name}")

    transaction_id += 1

    time.sleep(3)
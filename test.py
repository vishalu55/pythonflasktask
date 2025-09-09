import requests

BASE = "http://127.0.0.1:5000"

# 1. Add some data
for i in [26, 50, 80,90]:
    res = requests.post(f"{BASE}/api/data", json={"value": i})
    print(res.json())

# 2. Get all data
res = requests.get(f"{BASE}/api/data")
print("Data in DB:", res.json())

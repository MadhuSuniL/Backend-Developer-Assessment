# Generate 500 customer records with South Indian names and save as JSON

import json
import random
from datetime import datetime, timedelta

first_names = [
    "Arjun","Ravi","Kiran","Suresh","Vijay","Anil","Mahesh","Prakash","Naveen","Sanjay",
    "Rahul","Deepak","Ashok","Manoj","Ramesh","Ganesh","Srikanth","Karthik","Venkatesh","Harsha",
    "Ananya","Kavya","Divya","Pooja","Sneha","Aishwarya","Meena","Lakshmi","Sowmya","Bhavya",
    "Keerthi","Shreya","Nandini","Priya","Swathi","Padma","Srilatha","Uma","Radha","Geetha"
]

last_names = [
    "Reddy","Naidu","Iyer","Iyengar","Rao","Sharma","Pillai","Menon","Shetty","Gowda",
    "Acharya","Bhat","Hegde","Kulkarni","Desai","Joshi","Patil","Kumar","Das","Chandra"
]

addresses = ["Bangalore", "Hyderabad", "Chennai", "Coimbatore", "Kochi", "Mysuru", "Trivandrum", "Vizag"]

data = []
base_date = datetime(2020, 1, 1)

for i in range(1, 501):
    first = random.choice(first_names)
    last = random.choice(last_names)
    dob = datetime(1975, 1, 1) + timedelta(days=random.randint(0, 15000))
    created = base_date + timedelta(days=random.randint(0, 1500))

    data.append({
        "customer_id": str(i),
        "first_name": first,
        "last_name": last,
        "email": f"{first.lower()}.{last.lower()}{i}@example.com",
        "phone": str(random.randint(6000000000, 9999999999)),
        "address": random.choice(addresses),
        "date_of_birth": dob.strftime("%Y-%m-%d"),
        "account_balance": round(random.uniform(100.0, 500000.0), 2),
        "created_at": created.strftime("%Y-%m-%dT%H:%M:%S")
    })

file_path = "customers.json"
with open(file_path, "w") as f:
    json.dump(data, f, indent=2)

file_path

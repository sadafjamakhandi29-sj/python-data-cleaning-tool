data = [
    {"name": " Rahul ", "age": "21", "city": "bangalore"},
    {"name": "priya", "age": None, "city": "Mumbai"},
    {"name": "  Amit", "age": "25", "city": "DELHI"},
    {"name": "", "age": "30", "city": "Pune"},
    {"name": "Sneha ", "age": "22", "city": "bangalore"},
]

cleaned = []

for row in data:
    name = row["name"].strip().title()
    if name == "":
        continue
    age = int(row["age"]) if row["age"] is not None else 0
    city = row["city"].strip().title()
    cleaned.append({"name": name, "age": age, "city": city})

print("Cleaned Data:")
for r in cleaned:
    print(r)

print("\n--- Report ---")
print("Total records:", len(cleaned))
ages = [r["age"] for r in cleaned if r["age"] > 0]
print("Average age:", sum(ages) / len(ages))

cities = {}
for r in cleaned:
    cities[r["city"]] = cities.get(r["city"], 0) + 1
print("City wise count:", cities)

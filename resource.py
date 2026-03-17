resources = [
    {"name": "R1", "capacity": 10, "cost": 5},
    {"name": "R2", "capacity": 8, "cost": 3},
    {"name": "R3", "capacity": 15, "cost": 7}
]

tasks = [
    {"user": "U1", "requirement": 7},
    {"user": "U2", "requirement": 10},
    {"user": "U3", "requirement": 5}
]

resources.sort(key=lambda x: x["cost"])

allocation = []
total_cost = 0

for task in tasks:
    req = task["requirement"]
    for res in resources:
        if res["capacity"] > 0 and req > 0:
            allocated = min(res["capacity"], req)
            
            allocation.append((task["user"], res["name"], allocated))
            
            res["capacity"] -= allocated
            req -= allocated
            
            total_cost += allocated * res["cost"]

print("Final Allocation:")
for a in allocation:
    print(f"User {a[0]} -> Resource {a[1]} : {a[2]} units")

print("Total Minimum Cost:", total_cost)

# Save to file
with open("cloud_resource_allocation_output.txt", "w") as f:
    f.write("Final Allocation:\n")
    for a in allocation:
        f.write(f"User {a[0]} -> Resource {a[1]} : {a[2]} units\n")
    f.write(f"\nTotal Cost: {total_cost}")
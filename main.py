import json
import math
import csv


# -----------------------------------
# Calculate Euclidean Distance
# -----------------------------------
def calculate_distance(point1, point2):

    x1, y1 = point1
    x2, y2 = point2

    return math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )


# -----------------------------------
# Load JSON File
# -----------------------------------
with open("base_case.json", "r") as file:
    data = json.load(file)


# -----------------------------------
# Extract Data
# -----------------------------------
warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]


# -----------------------------------
# Normalize Warehouses
# -----------------------------------
warehouse_map = {}

if isinstance(warehouses, list):

    for warehouse in warehouses:
        warehouse_map[warehouse["id"]] = warehouse["location"]

else:
    warehouse_map = warehouses


# -----------------------------------
# Normalize Agents
# -----------------------------------
agent_map = {}

if isinstance(agents, list):

    for agent in agents:
        agent_map[agent["id"]] = agent["location"]

else:
    agent_map = agents


# -----------------------------------
# Initialize Report
# -----------------------------------
report = {}

for agent_id in agent_map:

    report[agent_id] = {
        "packages_delivered": 0,
        "total_distance": 0,
        "efficiency": 0
    }


# -----------------------------------
# Process Packages
# -----------------------------------
for package in packages:

    # Handle different JSON structures
    if "warehouse_id" in package:
        warehouse_id = package["warehouse_id"]
    else:
        warehouse_id = package["warehouse"]

    destination = package["destination"]

    warehouse_location = warehouse_map[warehouse_id]

    nearest_agent = None
    minimum_distance = float("inf")

    # Find nearest agent
    for agent_id, agent_location in agent_map.items():

        distance_to_warehouse = calculate_distance(
            agent_location,
            warehouse_location
        )

        if distance_to_warehouse < minimum_distance:

            minimum_distance = distance_to_warehouse
            nearest_agent = agent_id

    # Warehouse to destination distance
    warehouse_to_destination = calculate_distance(
        warehouse_location,
        destination
    )

    total_trip_distance = (
        minimum_distance +
        warehouse_to_destination
    )

    # Update report
    report[nearest_agent]["packages_delivered"] += 1

    report[nearest_agent]["total_distance"] += round(
        total_trip_distance,
        2
    )


# -----------------------------------
# Calculate Efficiency
# -----------------------------------
best_agent = None
best_efficiency = float("inf")

for agent_id, details in report.items():

    delivered = details["packages_delivered"]
    distance = details["total_distance"]

    if delivered > 0:

        efficiency = round(
            distance / delivered,
            2
        )

        report[agent_id]["efficiency"] = efficiency

        if efficiency < best_efficiency:

            best_efficiency = efficiency
            best_agent = agent_id


# -----------------------------------
# Add Best Agent
# -----------------------------------
report["best_agent"] = best_agent


# -----------------------------------
# Save JSON Report
# -----------------------------------
with open("report.json", "w") as file:

    json.dump(report, file, indent=4)


# -----------------------------------
# Bonus Feature - Export CSV
# -----------------------------------
with open("report.csv", "w", newline="") as csv_file:

    writer = csv.writer(csv_file)

    writer.writerow([
        "Agent ID",
        "Packages Delivered",
        "Total Distance",
        "Efficiency"
    ])

    for agent_id, details in report.items():

        if agent_id != "best_agent":

            writer.writerow([
                agent_id,
                details["packages_delivered"],
                details["total_distance"],
                details["efficiency"]
            ])


print("Report generated successfully!")
print("CSV report generated successfully!")
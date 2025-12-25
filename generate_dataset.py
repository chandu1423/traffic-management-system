import csv
import random
import string

locations = [
    ("India", "Telangana", "Hyderabad", "TS"),
    ("India", "Telangana", "Warangal", "TS"),
    ("India", "Andhra Pradesh", "Vijayawada", "AP"),
    ("India", "Karnataka", "Bangalore", "KA"),
    ("India", "Maharashtra", "Mumbai", "MH"),
    ("India", "Tamil Nadu", "Chennai", "TN")
]

junctions = ["Junction-1", "Junction-2", "Junction-3"]
time_slots = ["Morning", "Normal", "Evening", "Peak"]

def random_plate(state_code):
    district_code = random.randint(10, 99)
    letters = ''.join(random.choices(string.ascii_uppercase, k=2))
    number = random.randint(1000, 9999)
    return f"{state_code}-{district_code}-{letters}-{number}"

with open("traffic_dataset.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "country", "state", "district", "junction",
        "bikes", "bikes_plate", "cars", "cars_plate",
        "buses", "buses_plate", "trucks", "trucks_plate", "time_slot"
    ])
    for loc in locations:
        for j in junctions:
            bikes = random.randint(5, 30)
            cars = random.randint(5, 20)
            buses = random.randint(1, 5)
            trucks = random.randint(1, 5)
            time = random.choice(time_slots)
            writer.writerow([
                loc[0], loc[1], loc[2], j,
                bikes, ','.join([random_plate(loc[3]) for _ in range(bikes)]),
                cars, ','.join([random_plate(loc[3]) for _ in range(cars)]),
                buses, ','.join([random_plate(loc[3]) for _ in range(buses)]),
                trucks, ','.join([random_plate(loc[3]) for _ in range(trucks)]),
                time
            ])
print("Dataset generated successfully.")
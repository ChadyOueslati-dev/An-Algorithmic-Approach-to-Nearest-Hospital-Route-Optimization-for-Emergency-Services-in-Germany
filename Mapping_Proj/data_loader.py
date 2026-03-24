import csv


def load_csv(file_path):
    data = []
    with open(file_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data


def load_all_data():
    locations = load_csv("data/fulda_locations.csv")
    hospitals = load_csv("data/fulda_hospitals.csv")
    scenarios = load_csv("data/fulda_scenarios.csv")

    for item in locations:
        item["latitude"] = float(item["latitude"])
        item["longitude"] = float(item["longitude"])

    for item in hospitals:
        item["latitude"] = float(item["latitude"])
        item["longitude"] = float(item["longitude"])

    for item in scenarios:
        item["latitude"] = float(item["latitude"])
        item["longitude"] = float(item["longitude"])
        item["scenario"] = int(item["scenario"])

    return locations, hospitals, scenarios


if __name__ == "__main__":
    locations, hospitals, scenarios = load_all_data()

    print("Locations:")
    for item in locations:
        print(item)

    print("\nHospitals:")
    for item in hospitals:
        print(item)

    print("\nScenarios:")
    for item in scenarios:
        print(item)
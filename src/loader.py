import csv

def load_accelerometer_data(file_path):
    data = {
        "x": [],
        "y": [],
        "z": []
    }

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data["x"].append(float(row["x"]))
            data["y"].append(float(row["y"]))
            data["z"].append(float(row["z"]))

    return data
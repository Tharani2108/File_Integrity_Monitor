import hashlib
import json
import os

file_path = "MonitorFolder/test.txt"
baseline_file = "baseline.json"

# Generate current hash
with open(file_path, "rb") as file:
    file_content = file.read()

current_hash = hashlib.sha256(file_content).hexdigest()

# Check if baseline exists and is not empty
if not os.path.exists(baseline_file) or os.path.getsize(baseline_file) == 0:

    baseline_data = {
        "test.txt": current_hash
    }

    with open(baseline_file, "w") as file:
        json.dump(baseline_data, file, indent=4)

    print("Baseline not found.")
    print("Creating baseline...")
    print("Baseline created successfully!")

else:

    with open(baseline_file, "r") as file:
        baseline_data = json.load(file)

    stored_hash = baseline_data["test.txt"]

    if current_hash == stored_hash:
        print("File Integrity Maintained")
    else:
        print("WARNING!")
        print("File has been modified")
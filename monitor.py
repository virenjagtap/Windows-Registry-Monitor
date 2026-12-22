import winreg
import json
import os

DATA_FOLDER = "data"
BASELINE_FILE = os.path.join(DATA_FOLDER, "baseline.json")

os.makedirs(DATA_FOLDER, exist_ok=True)

def read_registry():

    registry_path = (
        r"Software\Microsoft\Windows\CurrentVersion\Run"
    )

    result = {}

    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            registry_path
        )

        i = 0

        while True:
            try:
                name, value, _ = winreg.EnumValue(key, i)
                result[name] = str(value)
                i += 1

            except OSError:
                break

        winreg.CloseKey(key)

    except FileNotFoundError:
        print("Registry key not found.")

    return result


def create_baseline():

    data = read_registry()

    with open(BASELINE_FILE, "w") as file:
        json.dump(data, file, indent=4)

    print("Registry baseline created successfully!")
    print(data)


if __name__ == "__main__":
    create_baseline()
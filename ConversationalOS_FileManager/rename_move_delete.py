import os
import shutil
from datetime import datetime

source_folder = r"test_files"
destination_folder = r"organized"

os.makedirs(destination_folder, exist_ok=True)

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    if os.path.isdir(file_path):
        continue

    name, ext = os.path.splitext(filename)
    new_name = f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{ext}"
    new_path = os.path.join(source_folder, new_name)

    os.rename(file_path, new_path)
    print(f"Renamed: {filename} → {new_name}")

    if ext.lower() in [".jpg", ".png"]:
        shutil.move(new_path, destination_folder)
        print(f"Moved {new_name} → {destination_folder}")
    elif ext.lower() in [".tmp", ".log"]:
        os.remove(new_path)
        print(f"Deleted: {new_name}")

print("✅ Task completed successfully!")

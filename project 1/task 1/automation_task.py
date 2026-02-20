import os
import shutil

source_folder = r"D:\python internship\project 1\task 1\source"
destination_folder = r"D:\python internship\project 1\task 1\destination"

if not os.path.exists(destination_folder):
    os.mkdir(destination_folder)

for file in os.listdir(source_folder):

    if file.endswith(".jpeg"):
        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        shutil.move(source_path, destination_path)

print("All JPG files moved successfully")

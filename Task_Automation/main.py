# Move .jpg files from one folder to another.

import os
import shutil

source_folder = "source_images"
destination_folder = "organized_images"

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

moved_files = 0

for filename in os.listdir(source_folder):

    if filename.lower().endswith((".jpg", ".jpeg")):

        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)

    
        shutil.move(source_path, destination_path)

        moved_files += 1


print(f"Total JPG files moved: {moved_files}")
print("File organization completed!")

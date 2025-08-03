import os
from PIL import Image

# Define source and destination folders
source_folder = r'E:\New folder\IIITDMJ\Project_Thesis\DataSet_11'  # Replace with your source folder path
destination_folder = r'E:\New folder\IIITDMJ\Project_Thesis\DataSet_11_BW'  # Replace with your destination folder path

# Create destination folder if it doesn't exist
os.makedirs(destination_folder, exist_ok=True)

# Supported image extensions
image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif')

# Process each file in the source folder
for filename in os.listdir(source_folder):
    if filename.lower().endswith(image_extensions):
        src_path = os.path.join(source_folder, filename)
        dest_path = os.path.join(destination_folder, filename)

        try:
            # Open image
            image = Image.open(src_path)

            # Convert to black & white (grayscale)
            bw_image = image.convert('L')  # 'L' mode = 8-bit pixels, black and white

            # Save to destination
            bw_image.save(dest_path)

            print(f"Converted and saved: {filename}")
        except Exception as e:
            print(f"Failed to process {filename}: {e}")

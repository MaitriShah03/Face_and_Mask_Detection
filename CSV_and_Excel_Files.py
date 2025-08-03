import os
import pandas as pd

# Folder paths
original_folder = r'E:\New folder\IIITDMJ\Project_Thesis\DataSet_11'
bw_folder = r'E:\New folder\IIITDMJ\Project_Thesis\DataSet_11_BW'

# Common output folder (Project_Thesis)
output_folder = r'E:\New folder\IIITDMJ\Project_Thesis'

# Output file paths inside Project_Thesis folder
original_csv = os.path.join(output_folder, 'image_info_RGB.csv')
original_excel = os.path.join(output_folder, 'image_info_RGB.xlsx')

bw_csv = os.path.join(output_folder, 'image_info_BW.csv')
bw_excel = os.path.join(output_folder, 'image_info_BW.xlsx')

comparison_csv = os.path.join(output_folder, 'image_size_comparison.csv')
comparison_excel = os.path.join(output_folder, 'image_size_comparison.xlsx')

# Supported image extensions
valid_exts = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')

# Function to extract metadata from a folder
def extract_image_info(folder_path):
    data = {}
    for file in os.listdir(folder_path):
        if file.lower().endswith(valid_exts):
            parts = file.split('_')
            if len(parts) >= 5:
                try:
                    ID = parts[0]
                    TYPE = parts[1]
                    USERID = parts[2]
                    GENDER = parts[3]
                    AGE = parts[4].split('.')[0]
                    SIZE = round(os.path.getsize(os.path.join(folder_path, file)) / 1024, 2)
                    data[file] = {
                        'ID': ID,
                        'TYPE': TYPE,
                        'USERID': USERID,
                        'GENDER': GENDER,
                        'AGE': AGE,
                        'FILENAME': file,
                        'SIZE(KB)': SIZE
                    }
                except Exception as e:
                    print(f"Error processing file {file}: {e}")
            else:
                print(f"Skipped invalid filename: {file}")
    return data

# Extract info
rgb_info = extract_image_info(original_folder)
bw_info = extract_image_info(bw_folder)

# Convert RGB and BW info to DataFrames and save separately
df_rgb = pd.DataFrame(rgb_info.values())
df_bw = pd.DataFrame(bw_info.values())

df_rgb.to_csv(original_csv, index=False)
df_rgb.to_excel(original_excel, index=False)
print(f"✅ RGB CSV saved to: {original_csv}")
print(f"✅ RGB Excel saved to: {original_excel}")

df_bw.to_csv(bw_csv, index=False)
df_bw.to_excel(bw_excel, index=False)
print(f"✅ BW CSV saved to: {bw_csv}")
print(f"✅ BW Excel saved to: {bw_excel}")

# Create comparison data
comparison_data = []
for filename in rgb_info:
    if filename in bw_info:
        rgb = rgb_info[filename]
        bw = bw_info[filename]

        rgb_size = rgb['SIZE(KB)']
        bw_size = bw['SIZE(KB)']
        size_diff = round(rgb_size - bw_size, 2)
        reduction_percent = round((size_diff / rgb_size) * 100, 2) if rgb_size else 0

        comparison_data.append({
            'ID': rgb['ID'],
            'TYPE': rgb['TYPE'],
            'USERID': rgb['USERID'],
            'GENDER': rgb['GENDER'],
            'AGE': rgb['AGE'],
            'FILENAME': filename,
            'RGB_SIZE(KB)': rgb_size,
            'BW_SIZE(KB)': bw_size,
            'SIZE_REDUCTION(KB)': size_diff,
            'SIZE_REDUCTION(%)': reduction_percent
        })

# Save comparison
df_comparison = pd.DataFrame(comparison_data)
df_comparison.to_csv(comparison_csv, index=False)
df_comparison.to_excel(comparison_excel, index=False)

print(f"✅ Comparison CSV saved to: {comparison_csv}")
print(f"✅ Comparison Excel saved to: {comparison_excel}")

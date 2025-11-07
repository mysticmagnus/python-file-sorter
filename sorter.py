import os
import shutil

# --- CONFIGURATION ---
# We define our source folder and our mapping here.
SOURCE_FOLDER = os.path.join(os.getcwd(), 'TEST_FILES_TO_SORT')

# This dictionary maps extensions to folder names.
# You can add more e.g., '.png': 'Images'
DEST_DIRS_MAP = {
    '.csv': 'Data',
    '.xlsx': 'Data',
    '.log': 'Logs',
    '.txt': 'Text',
    '.ini': 'Configs',
    '.bmp': 'Images',
    '.jpg': 'Images',
    '.png': 'Images',
}

# This is where any files we don't know about will go.
UNKNOWN_DIR = 'Other'
# ---------------------

def sort_files():
    """
    Sorts files in the SOURCE_FOLDER based on the DEST_DIRS_MAP.
    """
    print(f"Sorting files in: {SOURCE_FOLDER}\n")

    for filename in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, filename)

        # Skip if it's not a file (e.g., it's a directory).
        if not os.path.isfile(file_path):
            continue

        # Get the file extension.
        file_name, file_extension = os.path.splitext(filename)
        file_extension = file_extension.lower()

        # Find the destination folder from our map.
        dest_folder_name = DEST_DIRS_MAP.get(file_extension, UNKNOWN_DIR)

        # Create the full path for the destination folder.
        dest_folder_path = os.path.join(SOURCE_FOLDER, dest_folder_name)

        # Create the destination folder if it doesn't exist.
        # 'exist_ok=True' prevents the program from crashing if the folder already exists.
        os.makedirs(dest_folder_path, exist_ok=True)

        # Construct the full destination path for the file.
        dest_file_path = os.path.join(dest_folder_path, filename)

        # Finally, move the file.
        try:
            shutil.move(file_path, dest_file_path)
            print(f"Moved {filename} to {dest_file_path}/")
        except Exception as e:
            print(f"Failed to move {filename}. Error: {e}")

# This standard Python "if" statement ensures our sort_files() function
# only runs when we execute this script directly.
if __name__ == "__main__":
    sort_files()
    print("\nFile sorting complete.")

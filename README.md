# Python File Sorter

This is a simple Python script to automatically sort files in a directory into subfolders based on their file extension.

## Features

* Sorts files based on a configurable map (e.g., `.log` -> `Logs/`).
* Creates destination folders if they don't exist.
* Moves all unknown file types to an "Other" folder.

## How to Use

1.  Place the files you want to sort in the `TEST_FILES_TO_SORT` folder.
2.  Customize the `DEST_DIRS_MAP` dictionary in `sorter.py` to match your needs.
3.  Run the script from your terminal:

    ```bash
    python sorter.py
    ```
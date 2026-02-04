!/bin/bash

read -p "Enter the file path to check: " file_path

if [ -f "$file_path" ]; then
    echo "File '$file_path' exists."
else
    echo "File '$file_path' does not exist."
fi

import os
import hashlib

def calculate_checksum(file_path):
    md5_hash = hashlib.md5()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            md5_hash.update(byte_block)
    return md5_hash.hexdigest()

def find_duplicate_files(directory):
    files = {}
    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            file_checksum = calculate_checksum(file_path)
            if file_checksum in files:
                files[file_checksum].append(file_path)
            else:
                files[file_checksum] = [file_path]
    return files

def print_duplicate_files(files):
    for file_checksum, file_paths in files.items():
        if len(file_paths) > 1:
            print(f"Duplicate files with checksum {file_checksum}:")
            for file_path in file_paths:
                print(file_path)

def main():
    directory = input("Enter the directory path: ")
    files = find_duplicate_files(directory)
    print_duplicate_files(files)

if __name__ == "__main__":
    main()

def get_file_size(file_path):
    return os.path.getsize(file_path)

def get_file_name(file_path):
    return os.path.basename(file_path)

def get_file_extension(file_path):
    return os.path.splitext(file_path)[1]

def is_file_hidden(file_path):
    return os.path.basename(file_path).startswith(".")

def get_file_creation_time(file_path):
    return os.path.getctime(file_path)

def get_file_modification_time(file_path):
    return os.path.getmtime(file_path)

def get_file_access_time(file_path):
    return os.path.getatime(file_path)
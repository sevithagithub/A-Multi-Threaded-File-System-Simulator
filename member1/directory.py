# member1/directory.py
from member2.file import File

class Directory:
    def __init__(self, name):
        self.name = name
        self.files = []
        self.subdirectories = []

    def create_directory(self, path):
        parts = path.split('/')
        current_dir = self

        for part in parts:
            if part:
                found = False
                for subdir in current_dir.subdirectories:
                    if subdir.name == part:
                        current_dir = subdir
                        found = True
                        break
                if not found:
                    new_dir = Directory(part)
                    current_dir.subdirectories.append(new_dir)
                    current_dir = new_dir
                    print(f"Directory '{part}' created.")

    def add_file(self, path, file):
        parts = path.split('/')
        current_dir = self

        for part in parts:
            if part:
                found = False
                for subdir in current_dir.subdirectories:
                    if subdir.name == part:
                        current_dir = subdir
                        found = True
                        break
                if not found:
                    print(f"Directory '{part}' not found.")
                    return

        current_dir.files.append(file)
        print(f"File '{file.name}' added to '{path}'.")

    def delete_file(self, path, file_name):
        parts = path.split('/')
        current_dir = self

        for part in parts:
            if part:
                found = False
                for subdir in current_dir.subdirectories:
                    if subdir.name == part:
                        current_dir = subdir
                        found = True
                        break
                if not found:
                    print(f"Directory '{part}' not found.")
                    return

        for file in current_dir.files:
            if file.name == file_name:
                current_dir.files.remove(file)
                print(f"File '{file_name}' deleted from '{path}'.")
                return
        print(f"File '{file_name}' not found in '{path}'.")

    def list_directory(self, path):
        parts = path.split('/')
        current_dir = self

        for part in parts:
            if part:
                found = False
                for subdir in current_dir.subdirectories:
                    if subdir.name == part:
                        current_dir = subdir
                        found = True
                        break
                if not found:
                    print(f"Directory '{part}' not found.")
                    return

        print(f"Contents of '{path}':")
        for file in current_dir.files:
            print(f"  File: {file.name} (Size: {file.size})")
        for subdir in current_dir.subdirectories:
            print(f"  Directory: {subdir.name}")
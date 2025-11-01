import os

class File:
    def __init__(self, path):
        self.path = path

    def write(self, data):
        with open(self.path, 'w') as f:
            f.write(data)

    def read(self):
        with open(self.path, 'r') as f:
            return f.read()

class Directory:
    def __init__(self, path):
        self.path = path

    def create(self):
        os.makedirs(self.path, exist_ok=True)

    def list_files(self):
        files = []
        for dirpath, dirnames, filenames in os.walk(self.path):
            for filename in filenames:
                full_path = os.path.join(dirpath, filename)
                size = os.path.getsize(full_path)  
                files.append((full_path, size))  
        return files

    def delete(self):
        if os.path.exists(self.path):
            os.rmdir(self.path)

class FileSystem:
    def __init__(self, root):
        self.root = Directory(root)

    def create_directory(self, path):
        directory = Directory(os.path.join(self.root.path, path))  
        directory.create()

    def add_file(self, relative_file_path, data):
       
        file_path = os.path.join(self.root.path, relative_file_path)
        directory_path = os.path.dirname(file_path)
        
        
        directory = Directory(directory_path)
        directory.create()
        
        file = File(file_path)
        file.write(data)

    def list_files(self, path):
        directory = Directory(path)
        return directory.list_files()

    def delete_file(self, file_path):
        if os.path.exists(file_path):
            os.remove(file_path)

if __name__ == '__main__':
    root_path = input("Enter root directory path: ")
    fs = FileSystem(root_path)

    while True:
        command = input("Enter command (create_dir, add_file, delete_file, list, exit): ")
        
        if command == "create_dir":
            dir_path = input("Enter directory path: ")
            fs.create_directory(dir_path)
            print(f"Directory '{dir_path}' created.")

        elif command == "add_file":
            file_path = input("Enter file path (relative to root, include file name and extension): ")  # Specify relative path with file name
            data = input("Enter data to write to file: ")
            fs.add_file(file_path, data)
            print(f"File '{file_path}' added.")

        elif command == "delete_file":
            file_path = input("Enter file path to delete (relative to root): ")
            fs.delete_file(os.path.join(root_path, file_path))  
            print(f"File '{file_path}' deleted.")

        elif command == "list":
            files = fs.list_files(root_path)
            print("Listing files:")
            for file, size in files:
                print(f"{file} - Size: {size} bytes")  

        elif command == "exit":
            print("Exiting the program.")
            break

        else:
            print("Invalid command. Please try again.")
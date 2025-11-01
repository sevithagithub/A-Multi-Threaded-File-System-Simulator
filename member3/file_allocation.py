# member3/file_allocation.py
class FileAllocation:
    def __init__(self):
        self.storage = {}

    def contiguous_allocation(self, file, size):
        """Allocate a contiguous block of space for a file."""
        block_number = len(self.storage) + 1  
        self.storage[block_number] = {
            "file": file,
            "size": size,
            "allocation_method": "contiguous"
        }
        file.allocation_status = f"Allocated at block {block_number} (contiguous)"
        print(f"File '{file.name}' allocated contiguously at block {block_number}.")

    def linked_allocation(self, file, size):
        """Allocate space for a file using linked allocation."""
        block_numbers = [len(self.storage) + i + 1 for i in range(size)]
        for block in block_numbers:
            self.storage[block] = {
                "file": file,
                "size": 1,  # Each block is 1 unit
                "allocation_method": "linked"
            }
        file.allocation_status = f"Allocated in blocks {block_numbers} (linked)"
        print(f"File '{file.name}' allocated using linked allocation in blocks {block_numbers}.")

    def indexed_allocation(self, file, size):
        """Allocate space for a file using indexed allocation."""
        index_block = len(self.storage) + 1
        block_numbers = [index_block] + [len(self.storage) + i + 2 for i in range(size)]
        for block in block_numbers[1:]:
            self.storage[block] = {
                "file": file,
                "size": 1,  # Each block is 1 unit
                "allocation_method": "indexed"
            }
        file.allocation_status = f"Allocated with index block {index_block} and data blocks {block_numbers[1:]} (indexed)"
        print(f"File '{file.name}' allocated using indexed allocation with index block {index_block}.")

    def deallocate(self, file):
        """Deallocate the storage for a file."""
        for block in list(self.storage.keys()):
            if self.storage[block]["file"] == file:
                del self.storage[block]
        file.allocation_status = None
        print(f"File '{file.name}' deallocated.")
# member2/file.py
class File:
    def __init__(self, name, size):
        self.name = name
        self.size = size
        self.allocation_status = None  

    def get_info(self):
        """Retrieve file information."""
        return {
            "name": self.name,
            "size": self.size,
            "allocation_status": self.allocation_status
        }
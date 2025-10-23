from datetime import datetime

class Amenity:
    def __init__(self, id, name, description, created_at, updated_at):
        self.id = id
        self.name = name
        self.description = description
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
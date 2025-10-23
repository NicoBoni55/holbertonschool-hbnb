from datetime import datetime

class City:
    def __init__(self, id, name, country_code, created_at, updated_at):
        self.id = id
        self.name = name
        self.country_code = country_code
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
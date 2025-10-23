import uuid
from datetime import datetime

class User:
    def __init__(self, id, email, password, first_name, last_name, created_at, updated_at):
        self.id = id
        self.email = email
        self.password = password
        self.first_name = first_name
        self.last_name = last_name
        self.created_at = created_at or datetime.now()
        self.upadted_at = updated_at or datetime.now()
    
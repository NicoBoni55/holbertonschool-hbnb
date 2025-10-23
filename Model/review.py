from datetime import datetime

class Review:
    def __init__(self, id, user_id, place_id, rating, comment, created_at, updated_at):
        self.id = id 
        self.user_id = user_id
        self.place_id = place_id
        self.rating = rating
        self.comment = comment
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()

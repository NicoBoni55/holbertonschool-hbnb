from datetime import datetime

class Place:
    def __init__(self, id, name, description, address, city_id, latitude, longitude, host_id, number_of_rooms, bathrooms, price_per_night, max_guests, created_at, updated_at):
        self.id = id
        self.name = name
        self.description = description
        self.address = address
        self.city_id = city_id
        self.latitude = latitude
        self.longitude = latitude
        self.host_id = host_id
        self.number_of_rooms = number_of_rooms
        self.bathrooms = bathrooms
        self.price_per_night = price_per_night
        self.max_guests = max_guests
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
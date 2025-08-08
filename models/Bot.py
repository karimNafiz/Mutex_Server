

class Bot:

    def __init__(self, id, name, age, status, location):
        self.id = id
        self.name = name
        self.age = age
        self.status = status
        self.location = location


    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "status": self.status,
            "location": self.location
        }


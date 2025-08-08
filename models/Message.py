

class Message:

    def __init__(self, id, user_message, bot_response, bot_id):
        self.id = id
        self.user_message = user_message
        self.bot_response = bot_response
        self.bot_id = bot_id


    def to_dict(self):
        return{
            "id": self.id,
            "user_message" : self.user_message,
            "bot_response" : self.bot_response,
            "bot_id" : self.bot_id
        }






class Message:

    def __init__(self, id, user_message, bot_response, sent_time, bot_id):
        self.id = id
        self.user_message = user_message
        self.bot_response = bot_response
        self.sent_time = sent_time
        self.bot_id = bot_id


    def to_dict(self):
        return{
            "id": self.id,
            "user_message" : self.user_message,
            "bot_response" : self.bot_response,
            "sent_time" : self.sent_time,
            "bot_id" : self.bot_id
        }





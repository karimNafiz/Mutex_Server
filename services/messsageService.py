from helpers.db import fetch_db, query_db
from models.Message import Message

class MessageService:

    def get_messages(bot_id):
        rows = fetch_db("SELECT * FROM messages WHERE bot_id = ?", (int(bot_id),))
        print(rows[0])
        result = map(lambda row: Message(*row), rows)
        return result

    def add_message(message):
        data = (message.user_message, message.bot_response, message.bot_id)
        query_db("INSERT INTO messages (user_message, bot_response, bot_id) VALUES (?, ?, ?)", data)
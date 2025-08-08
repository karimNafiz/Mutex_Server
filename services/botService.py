from helpers.db import fetch_db, query_db
from models.Bot import Bot

class BotService:

    def add_bot(bot):
        data = (bot.name, bot.age, bot.location, bot.status)
        query_db("INSERT INTO bots (name, age, location, status) VALUES (?, ?, ?, ?)", data)

    def update_bot(bot):
        pass

    def remove_bot(bot_id):
        pass

    def get_bot(bot_id):
        pass

    def get_all_bots():
        rows = fetch_db("SELECT * from bots")
        result = map(lambda row: Bot(*row), rows)
        return list(result)
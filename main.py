from flask import Flask, request
from helpers.db import create_db
from controllers.botController import BotController
from controllers.messageController import MessageController
from models.Bot import Bot
from services.botService import BotService

app = Flask(__name__)

create_db()


bot = Bot(-1, "reza", 40, 1, "Tehran")
BotService.add_bot(bot)


# Bots
###########################################################
app.add_url_rule("/bots", view_func=BotController.get, methods=['GET'])


# Message
###########################################################
@app.route('/message/<int:bot_id>')
def get_messages(bot_id):
    return MessageController.get(bot_id)

@app.route('/message', methods=['POST'])
def create_message():
    data = request.get_json()
    bot_id = data.get("bot_id")
    user_message = data.get("user_message")
    return MessageController.post(bot_id, user_message)
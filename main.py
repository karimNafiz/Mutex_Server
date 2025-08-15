from flask import Flask, request
from helpers.db import create_db
from services.botService import BotService
from services.messsageService import MessageService
from models.Bot import Bot
from models.Message import Message
from controllers.botController import BotController
from controllers.messageController import MessageController

app = Flask(__name__)




create_db()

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
    # we are basically returning a string fuck karim
    return MessageController.post(bot_id, user_message)




# # test for adding a few bots
# def add_bots():
#     bot1 = Bot(1, "karim", 23 ,1, "montreal")
#     bot2 = Bot(2 , "amir", 24, 1, "india")
#     bot3 = Bot(3, "sassan", 19, 1 , "bangladesh")
    
#     BotService.add_bot(bot1)
#     BotService.add_bot(bot2)
#     BotService.add_bot(bot3)
# # for testing adding a few messages
# def add_messages():
#     # messages from bot 1
#     message1 = Message(1 , "hello how are you doing", "doing well what about you",1)
#     message2 = Message(2 , "everything well", "drink coffee and do not disturb me",1)
#     # messages from bot 2 
#     message3 = Message(3 , "i need help with planning the party", "sure no problem",2)
#     message4 = Message(4 , "are the fire works ready ", "not yet",2)
    
#     MessageService.add_message(message1)
#     MessageService.add_message(message2)
#     MessageService.add_message(message3)
#     MessageService.add_message(message4)
# print('shit ran')
# add_bots()
# add_messages()

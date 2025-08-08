from flask import jsonify
from services.messsageService import MessageService
from models.Message import Message


class MessageController:

    def get(id):
        messages = MessageService.get_messages(id)
        mess_dict = [mess.to_dict() for mess in messages]  
        return jsonify(mess_dict)


    def post(bot_id, user_message):
        
        # Todo
        # Connect to LLM
        mes = Message(-1, user_message, "Fuck Karim", bot_id)
        MessageService.add_message(mes)
        return "Fuck Karim"
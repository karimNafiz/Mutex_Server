from flask import jsonify
from services.botService import *

class BotController:
    def get():
        bots = BotService.get_all_bots()
        bots_dict = [bot.to_dict() for bot in bots]  
        return jsonify(bots_dict)



import os
import eel
import keyboard
from engine.fetures import *
from engine.command import *
import threading
# from auto_chat_loop import auto_chat_loop

# @eel.expose
# def startAutoChatLoop():
#     threading.Thread(target=auto_chat_loop).start()

def start():
    eel.init("www")
    
    playAssistantSound()

    os.system('start msedge.exe --app="http://localhost:8000/index.html"')


    eel.start('index.html', mode=None, host='localhost', block=True)
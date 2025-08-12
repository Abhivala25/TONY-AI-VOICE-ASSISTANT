import os
import re
from shlex import quote
import sqlite3
import struct
import subprocess
import time
import webbrowser
from playsound import playsound
import eel
import pyaudio
import pyautogui
from engine.command import speak
from engine.config import ASSISTANT_NAME
import pywhatkit as kit
import pvporcupine


from engine.helper import extract_yt_term, remove_words

conn = sqlite3.connect("tony.db")
cursor = conn.cursor()


#playing assistant sound
@eel.expose 
#take playing asssistant sound function
def playAssistantSound():
    music_path="www\\assets\\audio\\start_voice.mp3"
    playsound(music_path)
    
@eel.expose   
def playSound1():
    start_voice1="www\\assets\\audio\\start_sound.mp3"
    playsound(start_voice1)
    
def openCommand(query):
    query = query.replace(ASSISTANT_NAME, "")
    query = query.replace("Opening", "")
    query = query.lower().replace("open", "").strip() 

    app_name = query.strip()

    app_name = app_name.replace(" ", "")

    if app_name != "":
    
        try:
            cursor.execute(
                'SELECT path FROM sys_command WHERE name IN (?)', (app_name,))
            results = cursor.fetchall()

            if len(results) != 0:
                speak("Opening "+query)
                os.startfile(results[0][0])

            elif len(results) == 0: 
                cursor.execute(
                'SELECT url FROM web_command WHERE name IN (?)', (app_name,))
                results = cursor.fetchall()
                
                if len(results) != 0:
                    speak("Opening "+query)
                    webbrowser.open(results[0][0])

                else:
                    speak("Opening "+query)
                    try:
                        os.system('start '+query)
                    except:
                        speak("not found")
        except:
            speak("some thing went wrong")

        
        
        
        
          
        
def PlayYoutube(query):
    search_term = extract_yt_term(query)
    speak("Playing " + search_term + " on YouTube") 
    kit.playonyt(search_term) 
    


def hotword():
    porcupine=None
    paud=None
    audio_stream=None
    try:
       
        # pre trained keywords    
        keyword_path = os.path.join(os.path.dirname(__file__), "hey_tony_windows.ppn")

        # pre trained keywords    
        porcupine = pvporcupine.create(
        access_key="RwrcUuU/YswINFivlu+UFGB1MVGkDzX+eTcsvBrQR66x2Q+ueobCoA==",  # Paste the freshly copied key here
        keyword_paths=["hey_tony_windows.ppn"])
         
        paud=pyaudio.PyAudio()
        audio_stream=paud.open(rate=porcupine.sample_rate,channels=1,format=pyaudio.paInt16,input=True,frames_per_buffer=porcupine.frame_length)
        
        # loop for streaming
        while True:
            keyword=audio_stream.read(porcupine.frame_length)
            keyword=struct.unpack_from("h"*porcupine.frame_length,keyword)

            # processing keyword comes from mic 
            keyword_index=porcupine.process(keyword)

            # checking first keyword detetcted for not
            if keyword_index>=0:
                print("hotword detected")

                # pressing shorcut key win+j
                import pyautogui as autogui
                autogui.keyDown("win")
                autogui.press("j")
                time.sleep(2)
                autogui.keyUp("win")
                
    except:
        if porcupine is not None:
            porcupine.delete()
        if audio_stream is not None:
            audio_stream.close()
        if paud is not None:
            paud.terminate()
hotword()



# find contacts
def findContact(query):
    
    
    words_to_remove = [ASSISTANT_NAME, 'make', 'a', 'to', 'phone', 'call', 'send', 'message', 'wahtsapp', 'video']
    query = remove_words(query, words_to_remove)

    try:
        query = query.strip().lower()
        cursor.execute("SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?", ('%' + query + '%', query + '%'))
        results = cursor.fetchall()
        print(results[0][0])
        mobile_number_str = str(results[0][0])
        if not mobile_number_str.startswith('+91'):
            mobile_number_str = '+91' + mobile_number_str

        return mobile_number_str, query
    except:
        speak('not exist in contacts')
        return 0, 0
    
    
    
def whatsApp(mobile_no, message, flag, name):
    
    if flag == 'message':
        target_tab = 12
        jarvis_message = "message send successfully to "+name

    elif flag == 'call':
        target_tab = 7
        message = ''
        jarvis_message = "calling to "+name

    else:
        target_tab = 6
        message = ''
        jarvis_message = "staring video call with "+name

    # Encode the message for URL
    encoded_message = quote(message)

    # Construct the URL
    whatsapp_url = f"whatsapp://send?phone={mobile_no}&text={encoded_message}"

    # Construct the full command
    full_command = f'start "" "{whatsapp_url}"'

    # Open WhatsApp with the constructed URL using cmd.exe
    subprocess.run(full_command, shell=True)
    time.sleep(5)
    #subprocess.run(full_command, shell=True)
    
    pyautogui.hotkey('ctrl', 'f')

    for i in range(1, target_tab):
        pyautogui.hotkey('tab')
        time.sleep(0.1)
    pyautogui.hotkey('enter')
    time.sleep(1)               # ✅ wait for WhatsApp to focus
    pyautogui.press('enter')    # ✅ this sends the message

    speak(jarvis_message)
    
    
# android automation

def makeCall(name, mobileNo):
    from engine.helper import get_device_id
    import os

    device_id = get_device_id()
    if not device_id:
        speak("No connected device found")
        return

    mobileNo = mobileNo.replace(" ", "")
    speak("Calling " + name)

    # ADB CALL with specific device
    command = f'adb -s {device_id} shell am start -a android.intent.action.CALL -d tel:{mobileNo}'
    os.system(command)

    
    
# to send message
def sendMessage(message, mobileNo, name):
    from engine.helper import replace_spaces_with_percent_s, goback, keyEvent, tapEvents, adbInput
    message = replace_spaces_with_percent_s(message)
    mobileNo = replace_spaces_with_percent_s(mobileNo)
    speak("sending message")
    goback(4)
    time.sleep(1)
    keyEvent(3)
    # open sms app
    tapEvents(362, 2198)
    #start chat
    tapEvents(914, 2128)
    # search mobile no
    adbInput(mobileNo)
    #tap on name
    tapEvents(980, 2202)
    # tap on input
    tapEvents(332, 2204)
    #message
    adbInput(message)
    #send
    tapEvents(990, 1501)
    speak("message send successfully to "+name)

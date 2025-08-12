import pyttsx3
import speech_recognition as sr
import eel
# from engine.gemini_ai import get_gemini_response
# from engine.command import takecommand

def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', 174)  
    eel.DisplayMessage(text)   
    #print(voices)
    engine.say(text)
    eel.receiverText(text)
    engine.runAndWait()
    
    
# @eel.expose
# def takecommand():
#     r = sr.Recognizer()
    
#     with sr.Microphone() as source:
#         print('listening..')
#         eel.DisplayMessage('listening..')
#         r.pause_threshold = 1
#         r.adjust_for_ambient_noise(source)
        
#         audio = r.listen(source, 10, 6)
        
#         try:
#             print('recognizing')
#             eel.DisplayMessage('recognizing..')
#             query = r.recognize_google(audio, language='en-in')
#             print(f"user said: {query}")
#             eel.DisplayMessage(query)
#             speak(query)
#         except Exception as e:
#             return ""
#         return query.lower()

r = sr.Recognizer()



def takecommand():
    eel.DisplayMessage("listening..")
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source, 10, 6)
    eel.DisplayMessage("recognizing..")

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        eel.DisplayMessage(query)
        #speak(query)
        
        return query  # ✅ Return the recognized text
    except Exception as e:
        print("Error:", e)
        eel.DisplayMessage("Sorry, could not recognize your voice.")
        return ""  # ✅ Avoid returning None

@eel.expose       
def allCommands(message=1):
    
    if message == 1:
        query = takecommand()
        print(query)
        eel.senderText(query)
    else:
        query = message
        eel.senderText(query)
    query = query.lower()
    # # print(query)
    # # query = query.lower()
    
    try:
        # query = takecommand()
        # print(query)
       
        
        if "open" in query:
            from engine.fetures import openCommand
            openCommand(query)
        elif "on youtube" in query:
            from engine.fetures import PlayYoutube
            PlayYoutube(query)
            
            
        #### 10. create whatsapp command in command.py

        elif "send message" in query or "phone call" in query or "call to" in query or "video call" in query:
            from engine.fetures import findContact, whatsApp, makeCall, sendMessage
            contact_no, name = findContact(query)
            if(contact_no != 0):
                speak("Which mode you want to use whatsapp or mobile")
                preferance = takecommand()
                print(preferance)

                if "mobile" in preferance:
                    if "send message" in query or "send sms" in query: 
                        speak("what message to send")
                        message = takecommand()
                        sendMessage(message, contact_no, name)
                    elif "phone call" in query:
                        makeCall(name, contact_no)
                    else:
                        speak("please try again")
                elif "whatsapp" in preferance:
                    message = ""
                    if "send message" in query:
                        message = 'message'
                        speak("what message to send")
                        query = takecommand()
                                        
                    elif "phone call" in query:
                        message = 'call'
                    else:
                        message = 'video call'
                                        
                    whatsApp(contact_no, query, message, name)

        else:
            from engine.perplexity_api import get_perplexity_response
            eel.DisplayMessage("Thinking...")
            response = get_perplexity_response(query)

            if response:
                speak(response)
            else:
                speak("Sorry, I didn’t get that.")
            
            
    except:
        print("error!!")
        
    eel.ShowHood()
    
    


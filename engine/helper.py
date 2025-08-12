import os
import re
import subprocess
import time


def extract_yt_term(command):
    #capture song name
    pattern = r'(?:play\s)?(.+?)\s+on\s+youtube'
    #use research match
    match = re.search(pattern, command, re.IGNORECASE)
    #if match found
    return match.group(1).strip() if match else None


#### 6. Make Helper Function to remove unwanted words from query
def remove_words(input_string, words_to_remove):
    # Split the input string into words
    words = input_string.split()

    # Remove unwanted words
    filtered_words = [word for word in words if word.lower() not in words_to_remove]

    # Join the remaining words back into a string
    result_string = ' '.join(filtered_words)

    return result_string
# 🔧 Get the first connected ADB device
def get_device_id():
    output = subprocess.getoutput("adb devices")
    lines = output.strip().split('\n')[1:]
    devices = [line.split('\t')[0] for line in lines if 'device' in line]
    return devices[0] if devices else None

# 🔧 Key event like back/home/accept/reject call
def keyEvent(key_code):
    device_id = get_device_id()
    if device_id:
        command = f'adb -s {device_id} shell input keyevent {key_code}'
        os.system(command)
        time.sleep(1)

# 🔧 Tap screen at (x, y)
def tapEvents(x, y):
    device_id = get_device_id()
    if device_id:
        command = f'adb -s {device_id} shell input tap {x} {y}'
        os.system(command)
        time.sleep(1)

# 🔧 Input text to focused field
def adbInput(message):
    device_id = get_device_id()
    if device_id:
        command = f'adb -s {device_id} shell input text "{message}"'
        os.system(command)
        time.sleep(1)

# 🔧 Press back multiple times
def goback(key_code):
    for _ in range(6):
        keyEvent(key_code)

# 🔧 Replace spaces with '%s' (optional formatting)
def replace_spaces_with_percent_s(input_string):
    return input_string.replace(' ', '%s')



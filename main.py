import os
import speech_recognition as sr
import webbrowser 
from time import ctime
from datetime import datetime
import pygame 
import random
from gtts import gTTS
import glob

r = sr.Recognizer()
phrases = {
    "en": {
        "introduction": "Hello, I am your voice assistant.",
        "greeting": "How can I help you",
        "not_understand": "Sorry I did not get that",
        "search_question": "What do you want to search for",
        "location_question": "What is location",
        "goodbye": "Good bay",
        "found": "This is what I have found"
    },
    "ja": {
        "introduction": "こんにちは、私はあなたの音声アシスタントです。",
        "greeting": "どうお手伝いできますか？",
        "not_understand": "すみません、よく聞き取れませんでした",
        "search_question": "何を検索したいですか？",
        "location_question": "場所はどこですか？",
        "goodbye": "さようなら",
        "found": "これが私の見つけたものです"
    },
    "am": {
        "introduction": "ሰላም፣ እኔ የእርስዎ ድምፅ ረዳት ነኝ።",
        "greeting": "እንዴት ልርዳዎት?",
        "not_understand": "ይቅርታ አልተረዳሁም",
        "search_question": "ምን መፈለጊያ ነው?",
        "location_question": "ቦታ ምንድን ነው?",
        "goodbye": "ደህና ሁን",
        "found": "ያ እኔ ሰርቻለሁ ነው"
    }
}



def append_process_errors(log_path="rcogniz.log"):
    log_fd = os.open(log_path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    os.dup2(log_fd, 2)
    os.close(log_fd)



def cleanup_voice_temp_files(pattern="voice_*.mp3"):
    for file_path in glob.glob(pattern):
        try:
            os.remove(file_path)
        except OSError:
            pass

def recored_audio(ask = False):
    if ask:
        speak(ask, lang)
    with sr.Microphone() as source:
        audio = r.listen(source)
        voice_data = " "
        try:
            voice_data = r.recognize_google(audio)
            speak(voice_data, lang)
        except sr.UnknownValueError:
            speak(phrases[lang]["not_understand"], lang)
        except sr.RequestError as error:
            speak(f"Speech service error: {error}", lang)
            
        return voice_data
    
def speak(audio_string, lang=False):
    tts = gTTS(text=audio_string, lang=lang)
    name = random.randint(1, 10000) 
    audio_file = str(name) + ".mp3"
    tts.save(audio_file)
    pygame.mixer.init()
    pygame.mixer.music.load(audio_file)
    pygame.mixer.music.play()
    print(audio_string)
    os.remove(audio_file)
        
        
    
def respond(voice_data):
    voice_data = (voice_data or "").lower().strip()
    if "what time is it" in voice_data:
        speak(ctime(), lang)
        return
    elif "who are you" in voice_data or "what is your name" in voice_data:
        speak(phrases[lang]["introduction"], lang)
        return
    elif "search" in voice_data:
        search = recored_audio(phrases[lang]["search_question"])
        url = 'https://google.com/search?q=' + search
        webbrowser.get().open(url)
        speak(phrases[lang]["found"] + search, lang)
        return
    elif "find" in voice_data or "location" in voice_data:
        location = recored_audio(phrases[lang]["location_question"])
        url = 'https://google.nl/maps/place/' + location + "/"
        webbrowser.get().open(url)
        speak(phrases[lang]["found"] + location, lang)
        return
    elif "exit" in voice_data:
        speak(phrases[lang]["goodbye"], lang)
        exit()
    else:
        speak(phrases[lang]["not_understand"], lang)
        return
        


cleanup_voice_temp_files()

append_process_errors()


print("choose language en, am, ja")

lang = input()
keep_alive = 1


speak(phrases[lang]["greeting"], lang)
while keep_alive == 1:
    try:
        voice_data = recored_audio()
        respond(voice_data)
    except KeyboardInterrupt:
        break
    except Exception as error:
        print(f"Loop error: {error}")
    
 
from ast import Break
import datetime
from pickle import TRUE
import time
from click import command
import speech_recognition as sr
import pyttsx3 as h
import pyaudio
import pywhatkit as py
from flask import Flask
import pyjokes
import webbrowser as web
import os
import wikipedia


listener = sr.Recognizer()
engine = h.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate',160)
engine.say('hi , i am max ,  at  your  service')
engine.runAndWait()
def take_command():
    try:
        with sr.Microphone()as source:
            print('trying to recognize....')
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            if 'max' in command:
                command = command.replace('max', '')
            print(command)
    except:
        pass
    return command

def all():
    command = take_command()
    if 'hello' in command:
        h.speak("hi sir , i am your personal assistant")
        print("hi sir , i am your personal assistant")

    elif 'what you doing' in command:
        h.speak("enjoying life , what about you sir")
        print("Enjoying life , what about you sir")

    elif 'hi' in command:
        h.speak("i'm fine and you sir")
        print("i'm fine and you sir")

    elif 'name' in command:
        h.speak("i am max")
        print("i am max")

    elif 'give' in command:
        h.speak("get the hell out of here , i am just kidding , no offense")
        print("get the hell out of here , i am just kidding , no offense")  

    elif 'play' in command:
        song = command.replace('play', '')
        h.speak("playing" + song)
        py.playonyt(song)
        exit()

    elif 'time' in command:
        time = datetime.datetime.now().strftime("%I:%M:%S %p")
        print(time)
        h.speak('current time is' + time)

    elif 'joke' in command:
        h.speak(pyjokes.get_joke())

    elif 'open' in command:
        you = command.replace('open', '')
        h.speak("opening"+ you)
        print(you)
        web.open('https://www.youtube.com/')
        exit()

    elif "Wikipedia" in command:
        h.speak("Checking the wikipedia ")
        wiki = command.replace("wikipedia", '')
        result = wikipedia.summary(wiki, sentences=4)
        h.speak("According to wikipedia")
        h.speak(result)
        print(result)
    
    elif 'bye' in command:
        h.speak("bye sir , see u later")
        print("bye sir , see u later")
        exit()

    else:
        h.speak("please repeat it one more time again") 
        print("pls repeat it one time again")
    

while True:
    all()



























































































































































# packages:-

import speech_recognition as sr                                 # used for recognizing user speechA
import pyttsx3                                                  # used for converting text into speech
import pywhatkit                                                # used in many concepts like opening youtube and etc
import datetime                                                 # used for current date and timing
import wikipedia                                                # used for direct access to wikipedia
import pyjokes                                                  # used for telling jokes
import cv2                                                      # used for accessing camera
from bs4 import BeautifulSoup                                   # used for weather forecasting
import requests                                                 # used for url request
import subprocess                                               # used for accessing internal programs
import re

# Alexa features

listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice' , voices[1].id)                     # use voices[1] for female voice and voices[0] for male voice
engine.setProperty("rate",160)



friend = pyttsx3.init()
friend.say("hey im alexa. how can i help you?")                # used for starting introduction
friend.runAndWait()


def talk(text):                                                # used for text to speech
  engine.say(text)
  engine.runAndWait()



def take_command():                       # to listen user commands / instructions and work on it, if and only if when user uses the term 'alexa'

    try:
        with sr.Microphone() as source:
            print('listening....')
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'alexa ' in command:
                command = command.replace('alexa',' ')
                talk(command)

    except:
        pass
    return command


def run_alexa():                                       # if else loop for taking actions on user commands
    command = take_command()
    print(command)

    if 'play' in command:
        song = command.replace('play', '')
        talk('playing' + song)
        pywhatkit.playonyt(song)


    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        print(time)
        talk('current time is' + time)


    elif 'who is' in command:
        person = command.replace('who is' , '')
        info = wikipedia.summary(person , 10)
        print(info)
        talk(info)


    elif 'google' in command:
        searched = command.replace('google' , '')
        pywhatkit.search(searched)

    elif 'camera' in command:

        friend = pyttsx3.init()
        friend.say("to captured photo press spacebar and to exit press esc")
        friend.runAndWait()

        cam = cv2.VideoCapture(0)
        cv2.namedWindow("test")
        img_counter = 0
        while True:
            ret,frame = cam.read()

            if not ret:
                print("failed to grab frame")
                break

            k = cv2.waitKey(1)

            if k%256 == 27:
                print("cam close")
                break

            elif k%256 == 32:
                img_name = "opencv_frame_{}.png".format(img_counter)
                cv2.imwrite(img_name,frame)
                print("captured")
                img_counter+=1

            cv2.imshow("press spacebar",frame)

        cam.release()

    elif 'joke' in command:
        talk('ok listen' + pyjokes.get_joke())

    elif 'calculator' in command:
        subprocess.call('calc.exe')

    elif 'weather' in command:
        pattern = re.compile(r"(?<=in\s)(\w+\s?)+", re.IGNORECASE)
        result = re.search(pattern, command)

        if result:
            location = result.group()

        else:
            location = 'Rasayani'

        find = "weather in "+ location+" now"
        url = f"https://www.google.com/search?q={find}"

        req=requests.get(url)
        soup=BeautifulSoup(req.text, "html.parser")

        weather = soup.find("div", class_="BNeawe").text
        print(weather)





    else:
        talk('can you please repeat again ?')




run_alexa()
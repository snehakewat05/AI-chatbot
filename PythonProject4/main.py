import pyttsx3
import datetime
import time
import webbrowser
import wikipedia
import os
import speech_recognition as sr
engine=pyttsx3.init()
def speak(text):
    engine.setProperty('rate',170)
    voices=engine.getProperty('voices')
    engine.setProperty('voice',voices[2].id)
    engine.say(text)
    engine.runAndWait()

def word_to_num(word):
    numbers = {
        "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4,
        "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
        "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
        "fourteen": 14, "fifteen": 15, "sixteen": 16,
        "seventeen": 17, "eighteen": 18, "nineteen": 19,
        "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50
    }

    word = word.lower().strip()
    if word.isdigit():
        return int(word)
    return numbers.get(word, None)

def takeCommand():
    r=sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        command=r.recognize_google(audio,language='en-in')
        print(f"you said: {command}")
        return command
    except sr.UnknownValueError:
        speak("Sorry, I couldn't understand that.")
        return "None"
    except sr.RequestError:
        speak("Sorry, there's a network error.")
        return "None"
def greet():
    hour=datetime.datetime.now().hour
    if 0<=hour<=12:
        speak("Good Morning")
    elif 12<hour<=18:
        speak("Good Afternoon")
    else:
        speak("Good Evening")
#Start testing here
greet()
speak("How can I help you today")
while True:
    command=takeCommand().lower()
    if command=="none":
        continue
    elif 'open google' in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif 'open youtube' in command:
        speak("Opening Youtube")
        webbrowser.open("https://www.youtube.com")
    elif 'what time' in command:
        strtime=datetime.datetime.now().strftime("%I:%M %p")
        speak(f"Currently the time is{strtime}")
    elif 'take note' in command:
        speak("Speak what to write...")
        note=takeCommand()
        with open('notes.txt','a') as f:
            f.write(f"{note}\n")
        speak("Noted!")
        open('notes.txt','r')

    elif 'wikipedia' in command:
        speak("Searching in Wikipedia")
        command=command.replace("wikipedia","")
        try:
            result=wikipedia.summary(command,sentences=2)
            speak("According to wikipedia")
            speak(result)
        except wikipedia.exceptions.DisambiguationError as e:
            speak("The term is too broad. Can you be more specific?")
        except wikipedia.exceptions.PageError:
            speak("I couldn’t find anything on that.")
    elif 'add to my to do list' in command:
        speak("What task do you want me to add")
        task=takeCommand()
        if task.lower()!='none':
            with open("todo.txt","a") as f:
                f.write(f"{task}\n")
                speak("The task has been added")
        else:
            speak("I didn't get it")

    elif 'set reminder' in command:
        speak("What to remind you about")
        reminder=takeCommand()
        speak("how many minutes later?")
        delayt=takeCommand()
        delay=word_to_num(delayt)

        try:
            delay_min=delay
            delay_sec=delay_min*60
            speak(f"Okay I will remind you to{reminder} in {delay_min} minutes")
            time.sleep(delay_sec)
            speak(f"REMINDER! {reminder}")
        except ValueError:
            speak("Sorry, I could not get the time")

    elif 'show my tasks' in command or 'show my to do list' in command:
        try:
            with open("todo.txt","r") as f:
                tasks=f.readlines()
            if tasks:
                speak("Here are your tasks")
                for task in tasks:
                    speak(task.strip())
            else:
                speak("to-do list is empty")
        except FileNotFoundError:
            speak("You don't have any tasks yet")
    elif "stop" in command:
        speak("Okay, stopping now. Goodbye!")
        break
    else:
        speak("Sorry, I didn't understood")





#for changing the accent of the speaker bot
# voices = engine.getProperty('voices')
# for index, voice in enumerate(voices):
#     print(f"Voice {index}: {voice.name}")
#     print(f" - ID: {voice.id}")
#     print(f" - Lang: {voice.languages}")
#     print()

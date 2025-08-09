# ai_engine.py (Web-Compatible & Improved)
import re
import datetime
import time
import webbrowser
import wikipedia
import os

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

def process_command(command):
    command = command.lower().strip()
    print(f"🔍 Received command: {command}")

    if 'open google' in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    elif 'open youtube' in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    elif 'what time' in command:
        strtime = datetime.datetime.now().strftime("%I:%M %p")
        return f"Currently the time is {strtime}"

    elif 'take note' in command or 'note that' in command:
        note = command.replace("take note", "").replace("note that", "").strip()
        if note:
            with open("notes.txt", "a") as f:
                f.write(f"{note}\n")
            return "Noted!"
        else:
            return "Please tell me what to note."

    elif 'add to my to do list' in command or 'add task' in command:
        task = command.replace("add to my to do list", "").replace("add task", "").strip()
        if task:
            with open("todo.txt", "a") as f:
                f.write(f"{task}\n")
            return "The task has been added"
        else:
            return "I didn't get the task."

    elif 'wikipedia' in command:
        query = command.replace("wikipedia", "").strip()
        if not query:
            return "Please tell me what to search on Wikipedia."
        try:
            result = wikipedia.summary(query, sentences=2)
            return f"According to Wikipedia: {result}"
        except wikipedia.exceptions.DisambiguationError:
            return "The term is too broad. Can you be more specific?"
        except wikipedia.exceptions.PageError:
            return "I couldn’t find anything on that."

    elif 'set reminder' in command:
        # e.g., "set reminder to drink water in 2 minutes"
        match = re.search(r"reminder to (.+) in (\d+) (second|seconds|minute|minutes)", command)
        if match:
            task = match.group(1).strip()
            delay = int(match.group(2))
            unit = match.group(3)

            seconds = delay * 60 if "minute" in unit else delay

            # Pass message to browser to trigger JS timer
            return f"REMINDER::{seconds}::{task}"
        else:
            return "Please say something like 'set reminder to take medicine in 2 minutes'"

    elif 'show my tasks' in command or 'show to do list' in command:
        try:
            with open("todo.txt", "r") as f:
                tasks = f.readlines()
            if tasks:
                response = "Here are your tasks:\n" + "".join(tasks)
                return response
            else:
                return "Your to-do list is empty."
        except FileNotFoundError:
            return "You don't have any tasks yet."

    elif "stop" in command:
        return "Okay, stopping now. Goodbye!"

    else:
        return "Sorry, I didn't understand that. Please try again."

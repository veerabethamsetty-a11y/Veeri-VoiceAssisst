import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os

engine = pyttsx3.init()

def speak(text):
    print("AI:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio).lower()
        print("You said:", command)
        return command
    except:
        return ""

speak("Jarvis AI is now online")

while True:

    command = listen()

    # 🌐 Google open / search
    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "search" in command:
        speak("Searching Google")
        query = command.replace("search", "")
        webbrowser.open(f"https://www.google.com/search?q={query}")

    # ▶️ YouTube
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "play" in command and "youtube" in command:
        speak("Searching YouTube")
        query = command.replace("play", "").replace("youtube", "")
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

    # 🖥️ Apps
    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "open calculator" in command:
        speak("Opening Calculator")
        os.system("calc")

    elif "open chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    # 🕒 Time / Date
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"Time is {current_time}")

    elif "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today is {today}")

    # ❌ Exit
    elif "stop" in command:
        speak("Goodbye Veera")
        break

    elif command != "":
        speak("I did not understand that command")
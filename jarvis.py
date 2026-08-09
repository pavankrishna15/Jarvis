import json
import speech_recognition as sr
import datetime
import webbrowser
import os
import wikipedia
import pywhatkit
import sympy as sp
import random
import time

# ---------------- MEMORY LOAD ----------------
try:
    with open("memory.json", "r") as f:
        memory = json.load(f)
except:
    memory = {}

last_question = ""

def save_memory():
    with open("memory.json", "w") as f:
        json.dump(memory, f)

# ---------------- SPEAK ----------------
def speak(text):
    print("Jarvis:", text)
    os.system(f"say -v Alex -r 185 \"{text}\"")

# ---------------- LISTEN ----------------
def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening...")

        try:
            audio = r.listen(source, timeout=3, phrase_time_limit=4)
        except:
            return ""

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

# ---------------- MATH ----------------
def solve_math(text):
    try:
        text = text.replace("what is", "")
        text = text.replace("calculate", "")
        text = text.replace("plus", "+")
        text = text.replace("minus", "-")
        text = text.replace("into", "*")
        text = text.replace("multiply", "*")
        text = text.replace("divide", "/")

        text = text.strip()
        if text == "":
            return None

        return sp.sympify(text)
    except:
        return None

# ---------------- MEMORY ----------------
def handle_memory(command):
    global memory

    if "my name is" in command:
        name = command.replace("my name is", "").strip()
        memory["name"] = name
        save_memory()
        return f"Nice to meet you, {name}. I will remember that."

    elif "what is my name" in command:
        if "name" in memory:
            return f"Your name is {memory['name']}"
        else:
            return "I don't know your name yet."

    elif "remember" in command:
        fact = command.replace("remember", "").strip()
        memory["fact"] = fact
        save_memory()
        return "Got it. I will remember that."

    elif "created you" in command:
        name = command.replace("created you", "").strip()
        memory["creator"] = name
        save_memory()
        return f"Understood. {name} is my creator."

    elif "what did i tell you" in command:
        if "fact" in memory:
            return f"You told me that {memory['fact']}"
        else:
            return "You haven't told me anything yet."

    return None

# ---------------- OFFLINE AI ----------------
def offline_ai_brain(command):

    if "explain" in command:
        topic = command.replace("explain", "").strip()
        return f"{topic} is a concept that can be understood in simple terms. It involves fundamental principles that define how it works."

    elif "what is" in command:
        topic = command.replace("what is", "").strip()
        return f"{topic} is something that depends on context, but generally it refers to an idea or concept worth exploring further."

    elif "how does" in command:
        return "It works based on a sequence of logical steps and interactions."

    elif "why" in command:
        return "There is usually a logical explanation behind that depending on the situation."

    elif "tell me something" in command:
        facts = [
            "The human brain is extremely powerful.",
            "Space is silent because there is no air.",
            "Artificial intelligence is transforming technology."
        ]
        return random.choice(facts)

    return None

# ---------------- BRAIN ----------------
def jarvis_brain(command):
    global last_question

    last_question = command

    if any(word in command for word in ["hello", "hi", "hey"]):
        return "Hello sir. How can I assist you?"

    elif "how are you" in command:
        return "All systems are functioning perfectly."

    elif "your name" in command:
        return "I am Jarvis."

    elif "who created you" in command:
        if "creator" in memory:
            return f"{memory['creator']} created me."
        else:
            return "You did. And I'm still improving."

    elif "thank you" in command:
        return "Always a pleasure."

    return None

# ---------------- COMMAND HANDLER ----------------
def run_jarvis_command(command):

    # TIME
    if "time" in command:
        time_now = datetime.datetime.now().strftime('%I:%M %p')
        speak(f"The current time is {time_now}")
        return

    # MATH
    math_result = solve_math(command)
    if math_result is not None:
        speak(f"The answer is {math_result}")
        return

    # MEMORY
    mem_response = handle_memory(command)
    if mem_response:
        speak(mem_response)
        return

    # BASIC BRAIN
    brain_response = jarvis_brain(command)
    if brain_response:
        speak(brain_response)
        return

    # SEARCH ONLINE
    if "search online" in command or "search google" in command:
        speak("What should I search?")
        query = take_command()

        if query:
            webbrowser.open(f"https://www.google.com/search?q={query}")
            speak(f"Here is what I found for {query}")
        return

    # WIKIPEDIA
    if "who is" in command:
        try:
            result = wikipedia.summary(command, sentences=2)
            speak(result)
            return
        except:
            pass

    # OFFLINE AI
    offline_response = offline_ai_brain(command)
    if offline_response:
        speak(offline_response)
        return

    # APPS
    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
        return

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")
        return

    elif "open chrome" in command:
        speak("Opening Chrome")
        os.system("open -a 'Google Chrome'")
        return

    elif "open safari" in command:
        speak("Opening Safari")
        os.system("open -a Safari")
        return

    elif "play" in command:
        song = command.replace("play", "").strip()
        speak(f"Playing {song}")
        pywhatkit.playonyt(song)
        return

    # DEFAULT
    speak("I'm not completely sure, but you can try searching that online.")

# ---------------- WAKE SYSTEM ----------------
from jarvis_wake import start_wake_word, stop_jarvis

def activate_jarvis():
    speak(random.choice([
        "Yes, sir.",
        "At your service.",
        "Ready when you are.",
        "How may I assist you?"
    ]))

    idle_start = time.time()

    while True:
        command = take_command()

        if command:

            if len(command.split()) < 2:
                continue

            idle_start = time.time()

            if "go to sleep" in command or "stop listening" in command:
                speak("Going back to standby mode")
                break

            if "shutdown" in command or "stop" in command:
                speak("Shutting down")
                stop_jarvis()
                return

            run_jarvis_command(command)

        if time.time() - idle_start > 20:
            speak("No activity detected. Returning to standby.")
            break

# ---------------- START ----------------
print("Starting Jarvis...")
start_wake_word(activate_jarvis)
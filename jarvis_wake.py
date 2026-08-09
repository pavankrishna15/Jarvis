import speech_recognition as sr

running = True

def stop_jarvis():
    global running
    running = False

def start_wake_word(callback):
    global running
    recognizer = sr.Recognizer()

    while running:
        with sr.Microphone() as source:
            print("Waiting for wake word...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)

            try:
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=3)
            except sr.WaitTimeoutError:
                continue

        try:
            text = recognizer.recognize_google(audio).lower()
            print("Heard:", text)

            if "hey jarvis" in text:
                callback()

        except:
            pass

    print("Jarvis fully stopped.")
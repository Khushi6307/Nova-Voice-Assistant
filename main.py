import speech_recognition as sr
import pyttsx3
import webbrowser
import time
import pywhatkit as pwk
 

def create_engine():
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    for voice in voices:
        if "zira" in voice.name.lower() or "female" in voice.name.lower():
            engine.setProperty('voice', voice.id)
            break
    engine.setProperty('rate', 170)
    return engine


 
def speak(text):
    print(f"Nova : {text}")  # text ko lega and speak
    engine = create_engine()    # ← fresh engine everytime
    engine.say(text)
    engine.runAndWait()

# ─── Speech Recognition ───────────────────────────────────────────────────────

recognizer = sr.Recognizer()

# ─── Commands ────────────────────────────────────────────────────────────────

def processCommand(c):
    print(f"Command: {c}")

    try:
    
        if "open youtube" in c.lower():
            speak("Opening YouTube!")
            webbrowser.open("https://youtube.com")

        elif "open facebook" in c.lower():
            speak("Opening Facebook!")
            webbrowser.open("https://facebook.com")

        elif "open linkedin" in c.lower():
            speak("Opening LinkedIn!")
            webbrowser.open("https://linkedin.com")

        elif "open google" in c.lower():
            speak("Opening Google!")
            webbrowser.open("https://google.com")

        elif c.lower().startswith("play"):
            
            song = c.lower().split("play ")[1]
            speak(f"Playing {song} for you!")
            pwk.playonyt(song)

        elif "how are you" in c.lower() or "how r u" in c.lower():
            speak("I am doing great! What about you?")

        elif "your name" in c.lower():
            speak("My name is Radha!")

        elif "time" in c.lower():
            import datetime
            time_now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"Current time is {time_now}")

        elif "bye" in c.lower() or "stop" in c.lower():
            speak("GoodBye! Take care!")
            exit()

        else:
            speak("Sorry, Didn't hear anything, trying again....")

    except sr.WaitTimeoutError:
        print("Didn't hear anything, trying again...")
        
        
    except sr.UnknownValueError:
        print("Sorry, couldn't understand the audio.")


 
# ─── Main ────────────────────────────────────────────────────────────────────


if __name__ == "__main__":

    speak("Hello! I am Nova, your personal voice assistant. How may I help you?")
 
    while True:

        print("Recognizing....")
        
        try:
            with sr.Microphone() as source:
                recognizer.energy_threshold = 300
                recognizer.adjust_for_ambient_noise(source, duration=1)
                print("Listening...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)

            word = recognizer.recognize_google(audio)
            print(f"Heard: {word}")         

            if "nova" in word.lower():     
                print("Wake word detected!") 
                speak("Yes, I'm listening!")
                time.sleep(1.5)
               

                # Listen for a command

                with sr.Microphone() as source:
                    print("Nova Active..")

                    try:

                        audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
                        command = recognizer.recognize_google(audio)
                        processCommand(command)

                    except sr.WaitTimeoutError:
                        print("Didn't hear anything, trying again...")
                        continue
        
                    except sr.UnknownValueError:
                        print("Sorry, couldn't understand the audio.")

        except sr.WaitTimeoutError:
            print("Didn't hear anything, trying again...")
            continue
        
        except sr.UnknownValueError:
            print("Sorry, couldn't understand the audio.")
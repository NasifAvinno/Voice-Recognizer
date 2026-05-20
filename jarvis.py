import speech_recognition as sr
import pyttsx3
import time
import webbrowser
import musicLib
import requests
import os

try:
    import google.generativeai as genai
except ModuleNotFoundError:
    genai = None

try:
    from gtts import gTTS
except ModuleNotFoundError:
    gTTS = None

try:
    import pygame
except ModuleNotFoundError:
    pygame = None

# recognizing the speech
recognizer = sr.Recognizer()

# will take a text and speak it out
def speak_old(text):
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 180)

        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)

        engine.say(str(text))
        engine.runAndWait()
        engine.stop()

    except Exception as e:
        print("TTS Error:", e)

def speak(text):
    try:
        if gTTS is None or pygame is None:
            speak_old(text)
            return

        tts = gTTS(text=str(text), lang='en')
        tts.save("temp.mp3")

        if not pygame.mixer.get_init():
            pygame.mixer.init()

        pygame.mixer.music.load("temp.mp3")
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

        pygame.mixer.music.unload()

        try:
            os.remove("temp.mp3")
        except:
            pass

    except Exception as e:
        print("TTS Error:", e)
        speak_old(text)



# AI part

def aiProcess(command):
    try:
        prompt = f"""
You are JARVIS, a smart voice assistant like Alexa.
Keep answers short and clear.

User: {command}
Jarvis:
"""

        response = model.generate_content(prompt)

        return response.text.strip()

    except Exception as e:
        print("AI Error:", e)
        return "Sorry boss, AI is not working"


# news part
def getNews():

    import requests
    import xml.etree.ElementTree as ET

    url = "https://news.google.com/rss?hl=en-BD&gl=BD&ceid=BD:en"

    try:
        response = requests.get(url)
        root = ET.fromstring(response.content)

        items = root.findall(".//item")[:5]

        if not items:
            speak("No news found right now.")
            return

        speak("Here are the top news headlines")

        for i, item in enumerate(items):
            title = item.find("title").text
            print(f"{i+1}. {title}")
            speak(title)
            time.sleep(0.5)

    except Exception as e:
        speak("Sorry boss, I couldn't fetch the news.")
        print("News Error:", e)

# processing the command and opening the website
def processCommand(command):
    command = command.lower().strip()

    if "open facebook" in command:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "open messenger" in command:
        speak("Opening Messenger")
        webbrowser.open("https://www.messenger.com")

    elif "open instagram" in command:
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open pornhub" in command:
        speak("Opening website")
        webbrowser.open("https://www.pornhub.com")

    elif "play" in command:
        song = command.replace("play", "").strip()
        print("Playing:", song)

        if song in musicLib.music:
            speak("Playing " + song)
            webbrowser.open(musicLib.music[song])
        else:
            speak("Song not found")

    elif "news" in command:
        print("Fetching news")
        time.sleep(1)
        getNews()

    else:
        # opening AI to handle the request
        output = aiProcess(command)
        speak(output)





# main function

if __name__ == "__main__":
    speak("Hey BOSS, I am JARVIS. How can I help you?")

while True:
    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)

        print("Recognizing...")
        word = recognizer.recognize_google(audio)
        print("You said:", word)

        if "jarvis" in word.lower():
            speak("Yes boss")
            time.sleep(1)

            with sr.Microphone() as source:
                speak("JARVIS ACTIVATED...")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            try:
                command = recognizer.recognize_google(audio)
                print("Command:", command)

                processCommand(command)

            except sr.UnknownValueError:
                speak("Sorry boss, I did not understand the command")

    except sr.WaitTimeoutError:
        print("Listening timeout")

    except sr.UnknownValueError:
        speak("Sorry boss, I did not understand that")

    except sr.RequestError:
        speak("Speech service error")

    except Exception as e:
        print("Error:", e)

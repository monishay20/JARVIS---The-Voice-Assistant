import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
import time
import pyaudio


# Initialize recognizer and TTS engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "4d13f5b13f6f4e9696df8000e1fd2e71"


def speak(text):
    engine.say(text)
    engine.runAndWait()
    
def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    
    # elif "news" in c.lower():
    #     r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
    #     if r.status_code == 200:
    #         #parse the JSON response
    #         data = r.json()

    #         #Extract the articles
    #         articles = data.get('articles', [])

    #         #print the articles
    #         for article in articles:
    #             speak(article['title'])

    elif "news" in c.lower():
        try:
            r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
            r.raise_for_status()  # Raises HTTPError for bad responses
            data = r.json()
            articles = data.get('articles', [])

            if not articles:
                speak("Sorry, I couldn't find any news right now.")
            else:
                for article in articles[:5]:  # Limit to first 5 headlines
                    speak(article.get('title', 'No title available'))

        except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error: {http_err}")
            speak("There was a problem fetching the news.")
        except Exception as e:
            print(f"Other error: {e}")
            speak("Something went wrong while getting the news.")


if __name__ == "__main__":
    speak("Initializing jarvis....")

    while True:
        #listen for the wake word j"arvis"
        #obtain audio from the microphone
        r = sr.Recognizer()

        print("recognizing....")
        try:
            with sr.Microphone() as source:
                print("listening for wake word....")
                audio = r.listen(source, timeout=5, phrase_time_limit=3)

            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("yaa")
                # listen for command
                with sr.Microphone() as source:
                    print("jarvis active....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)

        except Exception as e:
            print("Error:", e)
            time.sleep(1)  # pauses 1 second


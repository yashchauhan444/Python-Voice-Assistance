import speech_recognition as sr
import webbrowser
import pyttsx3
import musicplaylist
try:
    import pyaudio
except ImportError:
    print("PyAudio is not installed. Trying to install it...")
    try:
        import subprocess
        subprocess.check_call(['pip', 'install', 'pyaudio'])
        import pyaudio
        print("PyAudio installed successfully.")
    except Exception as e:
        print(f"Failed to install PyAudio automatically. Please install it manually.")
        print("You can try 'pip install PyAudio' or use a pre-compiled wheel file.")
        exit()
# pip install pocketsphinx

recognizer = sr.Recognizer()
engine = pyttsx3.init() 

def speak(text):
    engine.say(text)
    engine.runAndWait()


def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
     try:    
         song = c.lower().split(" ")[1]
         link = musicplaylist.music[song]
         webbrowser.open(link)
         speak(f"Playing {song}")
     except KeyError:
         speak(f"Sorry, I couldn't find the song {song} in your playlist.")
     except IndexError:
         speak("Please tell me which song to play.")

if __name__ == "__main__":
    speak("Initializing Baby....")
    while True:
        # Listen for the wake word "baby"
        # obtain audio from the microphone
        r = sr.Recognizer()
         
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=4, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "Baby"):
                speak("Ya")
                # Listen for command
                with sr.Microphone() as source:
                    print("Baby Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)


        except Exception as e:
            print("Error; {0}".format(e))
  


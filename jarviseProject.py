
import pyttsx3  
import speech_recognition as sr  
import datetime
import wikipedia  
import webbrowser
import os
import smtplib

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  


def speak(audio):
    """Speak the given text"""
    print(f"[JARVIS]: {audio}")
    try:
        engine.say(audio)
        engine.runAndWait()
    except Exception as e:
        print(f"[SPEECH ERROR]: {e}")


def wishMe():
    """Greet based on the time of day"""
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
speak("I am Jarvis Sir. Your personal assistant. Please tell me how may I help you")

def takeCommand():
    """
    Listen to user input from microphone and return recognized text.
    Returns 'None' if speech is not recognized.
    """
    r = sr.Recognizer()
    
    r.energy_threshold = 50  # MUCH lower threshold to detect quiet speech
    r.dynamic_energy_threshold = False  # Don't auto-adjust
    r.pause_threshold = 0.5

    try:
        with sr.Microphone() as source:
            print("\n[LISTENING] Adjusting for ambient noise... (stay quiet for 1 second)")
            r.adjust_for_ambient_noise(source, duration=1)
            print(f"[LISTENING] Energy threshold: {r.energy_threshold}")
            print("[LISTENING] Ready! Speak LOUDLY and CLEARLY now...")
            
            try:
                audio = r.listen(source, timeout=15, phrase_time_limit=10)
                print("[PROCESSING] Audio captured! Recognizing...")
            except sr.WaitTimeoutError:
                print("[TIMEOUT] No speech detected. Try again.")
                return "None"

        try:
            query = r.recognize_google(audio, language='en-in')
            print(f"[SUCCESS] You said: {query}\n")
            return query.lower()
        except sr.UnknownValueError:
            print("[ERROR] Could not understand audio. Speak louder and clearer.")
            # fall through to keyboard fallback below
        except sr.RequestError as e:
            print(f"[ERROR] Google API error: {e}")
            print("[TIP] Check your internet connection")

    except OSError as e:
        print(f"[ERROR] Microphone hardware error: {e}")
        print("[TIP] Check if microphone is connected and permissions are granted")
    except Exception as e:
        print(f"[ERROR] Microphone error: {e}")
        print("[TIP] Make sure PyAudio is installed: pip install pipwin && pipwin install pyaudio")

    try:
        print("\n[FALLBACK] Type your command instead:")
        typed = input(">>> ")
        if typed.strip() == "":
            return "None"
        return typed.lower()
    except Exception:
        return "None"


def sendEmail(to, content):
    """Send email using Gmail SMTP (use app password if 2FA enabled)"""
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('youremail@gmail.com', 'your-password')
    server.sendmail('youremail@gmail.com', to, content)
    server.close()


if __name__ == "__main__":
    print("=" * 50)
    print("JARVIS VOICE ASSISTANT")
    print("=" * 50)
    
    # Check microphone availability
    print("\n[SETUP] Checking microphones...")
    try:
        mics = sr.Microphone.list_microphone_names()
        print(f"[SETUP] Found {len(mics)} microphone(s):")
        for i, mic in enumerate(mics):
            print(f"  [{i}] {mic}")
    except Exception as e:
        print(f"[ERROR] Cannot list microphones: {e}")
    
    print("\n[SETUP] Starting Jarvis...\n")
    wishMe()

    while True:
        query = takeCommand()
        if query == "None":
            continue

        if 'wikipedia' in query:
            try:
                speak('Searching Wikipedia...')
                query = query.replace("wikipedia", "")
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except Exception as e:
                print(f"Wikipedia error: {e}")
                speak("Sorry, I couldn't find that on Wikipedia.")

        elif 'youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")
        elif 'google' in query:
            speak("Opening Google")
            webbrowser.open("https://google.com")
        elif 'stackoverflow' in query:
            speak("Opening Stack Overflow")
            webbrowser.open("https://stackoverflow.com")
        elif 'facebook' in query:
            speak("Opening Facebook")
            webbrowser.open("https://facebook.com")
        elif 'instagram' in query:
            speak("Opening Instagram")
            webbrowser.open("https://instagram.com")
        elif 'twitter' in query or 'x.com' in query:
            speak("Opening Twitter")
            webbrowser.open("https://twitter.com")
        elif 'linkedin' in query:
            speak("Opening LinkedIn")
            webbrowser.open("https://linkedin.com")
        elif 'github' in query:
            speak("Opening GitHub")
            webbrowser.open("https://github.com")
        elif 'reddit' in query:
            speak("Opening Reddit")
            webbrowser.open("https://reddit.com")
        elif 'amazon' in query:
            speak("Opening Amazon")
            webbrowser.open("https://amazon.com")
        elif 'netflix' in query:
            speak("Opening Netflix")
            webbrowser.open("https://netflix.com")
        elif 'whatsapp' in query:
            speak("Opening WhatsApp Web")
            webbrowser.open("https://web.whatsapp.com")
        elif 'gmail' in query or 'email' in query:
            speak("Opening Gmail")
            webbrowser.open("https://mail.google.com")
        elif 'maps' in query:
            speak("Opening Google Maps")
            webbrowser.open("https://maps.google.com")
        elif 'drive' in query:
            speak("Opening Google Drive")
            webbrowser.open("https://drive.google.com")

       
        elif 'play music' in query:
            music_dir = 'D:\\Non Critical\\songs\\Favorite Songs2'
            try:
                if os.path.exists(music_dir):
                    songs = os.listdir(music_dir)
                    if songs:
                        os.startfile(os.path.join(music_dir, songs[0]))
                        speak("Playing music")
                    else:
                        speak("No songs found in the directory.")
                else:
                    speak("Music directory not found.")
            except Exception as e:
                print(f"Music error: {e}")
                speak("Unable to play music.")

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")

        elif 'open code' in query or 'vs code' in query:
            speak("Opening Visual Studio Code")
            try:
                os.system("code")
            except:
                speak("Unable to open Visual Studio Code")
        
        elif 'notepad' in query:
            speak("Opening Notepad")
            os.system("notepad")
        
        elif 'calculator' in query:
            speak("Opening Calculator")
            os.system("calc")
        
        elif 'paint' in query:
            speak("Opening Paint")
            os.system("mspaint")
        
        elif 'chrome' in query:
            speak("Opening Chrome")
            try:
                os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
            except:
                speak("Chrome not found")
        
        elif 'edge' in query:
            speak("Opening Edge")
            os.system("start msedge")
        
        elif 'file explorer' in query or 'explorer' in query:
            speak("Opening File Explorer")
            os.system("explorer")
        
        elif 'task manager' in query:
            speak("Opening Task Manager")
            os.system("taskmgr")
        
        elif 'control panel' in query:
            speak("Opening Control Panel")
            os.system("control")
        
        elif 'settings' in query:
            speak("Opening Settings")
            os.system("start ms-settings:")
        
        elif 'command prompt' in query or 'cmd' in query:
            speak("Opening Command Prompt")
            os.system("start cmd")
        
        elif 'powershell' in query:
            speak("Opening PowerShell")
            os.system("start powershell")
        
        elif 'email to harry' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                if content != "None":
                    to = "harryyourEmail@gmail.com"
                    sendEmail(to, content)
                    speak("Email has been sent!")
                else:
                    speak("No content to send.")
            except Exception as e:
                print(e)
                speak("Sorry my friend . I am not able to send this email.")

        elif 'exit' in query or 'quit' in query or 'bye' in query:
            speak("Goodbye Sir. Have a nice day!")
            break

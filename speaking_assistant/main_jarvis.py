import speech_recognition as sr
import pyttsx3
import webbrowser


def speak(text) :
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    try:

        with sr.Microphone() as source:
            print("listening ....")
            speak("listening")
            
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source,timeout = 5, phrase_time_limit= 20)
        text = r.recognize_google(audio)
        return str(text)
    except sr.UnknownValueError :
        return "unclear speech detected"  
            
    except sr.RequestError:
        return "Could not request results; check your internet connection."
    except sr.WaitTimeoutError:
        return"⏱️ You didn’t speak in time. Trying again..."
    
   
def task(command):
    if command.lower() =="open youtube" or command.lower()=="open yt" :
        webbrowser.open("https://youtube.com")
    if command.lower() == "open google" :
        speak("what you want to search")
        while True:
          
            search = listen()
            print(f"you : {search}")
            if search == "unclear speech detected" or search == "Could not request results; check your internet connection." or  search =="⏱️ You didn’t speak in time. Trying again..." :
                speak("try again ")
                
                continue
            elif  search.lower() == "close" or search.lower() == "stop" :
                speak("okay")
                break
            elif search.lower() == "nothing" :
                webbrowser.open("https://google.com")
            else :
                webbrowser.open(f"https://www.google.com/search?q={search}")
                break 
    if "open linkdin" in command.lower() :
        webbrowser.open("https://www.linkedin.com")
    if "open wikipidia " in command.lower() :
        webbrowser.open("https://www.wikipedia.org")
    else :
        pass

    
def runassintent():
    print("initializing assintent......")
    speak("initializing assintent......")

    while True :
        
        jarvis = listen()
        print(jarvis)

        if jarvis.lower() == "jarvis":
            speak("yes sir ")
            print("yes sir ")
            while True :
               
                command = listen()
                print(f"task : {command}")
                if command.lower() == "close command" or jarvis.lower() == "close" or jarvis.lower() == "no":
                  
                    break
         
                task(command)
                speak("anything else")

        if jarvis.lower() == "close command" or jarvis.lower() == "close" or jarvis.lower() == "no" :
            speak("do you want me to close the program ?")
            input = listen()
            if input.lower() == "yes close the program":
                speak("okay closing the program . Have a good day !")
                break
            if input.lower() == "no" :
                continue
            else:
                speak("instruction unclear initialize assintent once again ")
        else :
            pass

if __name__ == "__main__" :
    runassintent()
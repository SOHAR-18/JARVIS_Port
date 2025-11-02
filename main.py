import os
import eel
from backend.auth import recoganize
from backend.auth.recoganize import AuthenticateFace
from backend.feature import *
from backend.command import *



def start():
    # Initialize Eel frontend folder
    eel.init("frontend")

    # play startup sound
    play_assistant_sound()

    @eel.expose
    def init():
        print("init() called from frontend")
        """Called from the frontend when the UI is ready.
        Runs face authentication and updates the UI via exposed JS functions.
        Returns a small JSON-serializable dict so the frontend callback receives a value.
        """
        try:
            print("init(): hiding loader and starting face auth")
            eel.hideLoader()
            speak("Welcome to Jarvis")
            speak("Ready for Face Authentication")

            flag = recoganize.AuthenticateFace()

            if flag == 1:
                speak("Face recognized successfully")
                try:
                    eel.hideFaceAuth()
                except Exception:
                    pass
                try:
                    eel.hideFaceAuthSuccess()
                except Exception:
                    pass
                speak("Welcome to Your Assistant")
                try:
                    eel.hideStart()
                except Exception:
                    pass
                play_assistant_sound()
                return {"status": "ok", "face": True}
            else:
                speak("Face not recognized. Please try again")
                return {"status": "ok", "face": False}

        except Exception as e:
            print(f"init error: {e}")
            try:
                eel.hideLoader()
            except Exception:
                pass
            try:
                speak("Initialization failed. Check camera and dependencies.")
            except Exception:
                pass
            return {"status": "error", "message": str(e)}

    # Open the UI in Edge app window and then start the Eel server (blocking)
    try:
        os.system('start msedge.exe --app="http://127.0.0.1:8000/index.html"')
    except Exception as e:
        print(f"Could not open browser automatically: {e}")

    eel.start("index.html", mode=None, host="localhost", block=True)


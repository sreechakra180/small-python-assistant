"""Talk to the assistant.

    python assistant.py            type your questions
    python assistant.py --voice    use the microphone (needs SpeechRecognition, PyAudio, pyttsx3 and internet)
"""
import sys

from modules import answer


def listen():
    import speech_recognition as sr
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        return ""


def main():
    voice = "--voice" in sys.argv
    print("Ask me something. Say or type 'stop' to end.")
    while True:
        try:
            said = listen() if voice else input("You: ")
        except EOFError:
            break
        if not sys.stdin.isatty() or voice:
            print(said)
        if said.strip().lower() == "stop":
            break
        reply = answer(said)
        print("Assistant:", reply)
        if voice:
            import pyttsx3
            engine = pyttsx3.init()
            engine.say(reply)
            engine.runAndWait()


if __name__ == "__main__":
    main()

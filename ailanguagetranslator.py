import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text, language="en"):
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def speech_to_text(language):
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Adjusting microphone...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        print("🎤 Speak clearly now...")
        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=10
        )
    try:
        print("🔄 Recognizing...")
        text = recognizer.recognize_google(
            audio,
            language=language
        )
        print("✅ You said:", text)

        return text

    except sr.UnknownValueError:
        print("❌ I could not understand the speech.")
        
        return ""

    except sr.RequestError as e:
        print("❌ Internet/API error:", e)

        return ""
    
def translate_text(text, target_language):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print("Translated:", translation.text)
    return translation.text

def display_language_options():
    print("\nTarget languages:")
    print("1. Urdu")
    print("2. Balochi")
    print("3. Bengali")
    print("4. Marathi")
    print("5. Gujarati")
    print("6. Malayalam")
    print("7. Punjabi")

    choice = input("Choose: ")
    languages = {
        "1": "ur",
        "2": "bl",
        "3": "bn",
        "4": "mr",
        "5": "gu",
        "6": "ml",
        "7": "pa"
    }
    return languages.get(choice, "ur")

def main():
    target_language = display_language_options()
    original_text = speech_to_text("en-US")

    if original_text:
        translated_text = translate_text(
            original_text, target_language
        )

        speak(translated_text, target_language)
        print("Translation spoken!")

if __name__ == "__main__":
    main()
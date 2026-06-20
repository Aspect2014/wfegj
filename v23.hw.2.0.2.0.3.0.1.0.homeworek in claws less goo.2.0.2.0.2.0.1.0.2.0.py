from gettext import translation

import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text, language='en'):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1)
    voices = engine.getProperty('voices')
    if language == 'en':
        engine.setProperty('voice', voices[0].id)  # English voice
    else:
        engine.setProperty('voice', voices[1].id)  # Other language voice
    engine.say(text)
    engine.runAndWait()
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    try:
        print("Recognizing Speech...")
        text = recognizer.recognize_google(audio, language='en-US')
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
    return ""
def translate_text(text, target_language='es'):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(f"Translated Text: {translation.text}") 
    return translation.text
def display_language_options():
    print("Select a language to translate to:")
    print("1.Arabic")
    print("2. Hindi")
    print("3. Japanese")
    choice = input("Enter the number corresponding to your choice:(1-3) ")
    language_dict = {'1': 'ar', '2': 'hi', '3': 'ja'}
    return language_dict.get(choice, 'hi')  # Default to Hindi if invalid choice
def main():
    target_language = display_language_options()
    original_text = speech_to_text()
    if original_text:
        translated_text = translate_text(original_text, target_language=target_language)
        print(f"Original Text: {original_text}")
        print(f"Translated Text: {translated_text}")
        speak(translated_text, language=target_language)
        print("Translations spoken out loud.")
main()

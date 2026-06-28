import speech_recognition as sr
import webbrowser
from gtts import gTTS
import playsound

recogniser = sr.Recognizer()
tts = gTTS(text="Скажите что-то...", lang='ru', slow=False)
tts.save("start.mp3")
playsound.playsound("start.mp3")


with sr.Microphone() as source:

    recogniser.adjust_for_ambient_noise(source)

    audio_data = recogniser.listen(source)

tts = gTTS(text="Запись завершена. Распознавание...", lang='ru', slow=False)
tts.save("recognition.mp3")
playsound.playsound("recognition.mp3")

try:
    text = recogniser.recognize_google(audio_data, language = "ru-RU")
    text_lower = text.lower()
    tts = gTTS(text="Вы сказали: " + text_lower, lang='ru', slow=False)
    tts.save("answer.mp3")
    playsound.playsound("answer.mp3")
    if "dota" in text_lower:
        webbrowser.open("steam://run/570")
        tts = gTTS(text="Запускаю доту", lang='ru', slow=False)
        tts.save("dota.mp3")
        playsound.playsound("dota.mp3")
    elif "cs" in text_lower:
        webbrowser.open("steam://run/730")
        tts = gTTS(text="Запускаю каэс", lang='ru', slow=False)
        tts.save("cs.mp3")
        playsound.playsound("cs.mp3")
except sr.WaitTimeoutError:
    print("Вы ничего не сказали, время истекло")
except sr.UnknownValueError:
    print("Я не смогла разобрать слова. Попробуйте еще раз погромче")
except sr.RequestError as e:
    print(f"Ошибка связи с сервером Google: {e}")
except Exception as general_error:
    print(f"Что-то еще пошло не так: {general_error}")
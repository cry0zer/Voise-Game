import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

# Инициализация
translator = Translator()
recognizer = sr.Recognizer()

# ОГРОМНЫЙ СЛОВАРЬ (Русское слово: Английский перевод)
data = {
    "easy": {
        "яблоко": "apple", "мама": "mother", "папа": "father",
        "дом": "house", "вода": "water", "хлеб": "bread", "луна": "moon",
        "книга": "book", "ручка": "pen", "лес": "forest", "рыба": "fish", "молоко": "milk"
    },
    "medium": {
        "банан": "banana", "школа": "school", "желтый": "yellow", "машина": "car", "дружба": "friendship",
        "погода": "weather", "завтрак": "breakfast", "ошибка": "mistake", "город": "city", "страна": "country",
        "работа": "work", "время": "time", "цветок": "flower", "птица": "bird", "дорога": "road"
    },
    "hard": {
        "технология": "technology", "информация": "information", "воображение": "imagination",
        "университет": "university", "произношение": "pronunciation", "путешествие": "journey",
        "исследование": "research", "ответственность": "responsibility", "возможность": "opportunity",
        "окружающая среда": "environment", "достижение": "achievement", "впечатление": "impression",
        "образование": "education", "разнообразие": "diversity", "приключение": "adventure"
    }
}

proigrish = 3
points = 0
duration = 5  # Время на запись
fs = 44100

# Выбор уровня
quest = input("Выбери сложность (easy, medium, hard): ").lower()
if quest not in data:
    print("Такого уровня нет, ставим 'easy'.")
    quest = "easy"

words_dict = data[quest]
word_list = list(words_dict.keys())

print(f"\n--- ИГРА НАЧАЛАСЬ! У тебя {proigrish} жизни ---")

while proigrish > 0:
    target_ru = random.choice(word_list)
    target_en = words_dict[target_ru]
    
    print(f"\nСЛОВО: {target_ru.upper()}")
    
    # Запись
    print("Говори...")
    rec = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    wav.write("voice.wav", fs, rec)
    
    with sr.AudioFile("voice.wav") as source:
        audio = recognizer.record(source)
    
    try:
        # Распознавание голоса
        user_said = recognizer.recognize_google(audio, language="ru-RU").lower()
        print(f"Ты сказал: {user_said}")
        
        # Перевод для проверки)
        translation = translator.translate(user_said, dest='en').text.lower()
        print(f"Перевод на английский: {translation}")

        # Проверка
        if user_said == target_ru or translation == target_en:
            points += 1
            print(f"✅ ВЕРНО! Очки: {points}")
        else:
            proigrish -= 1
            print(f"❌ ОШИБКА! Нужно было: {target_ru} ({target_en}). Жизней: {proigrish}")

    except:
        proigrish -= 1
        print(f"⚠️ НЕ РАСПОЗНАНО. Громче! Жизней осталось: {proigrish}")

print(f"\n--- ИГРА ОКОНЧЕНА ---")
print(f"Твой финальный счет: {points}")

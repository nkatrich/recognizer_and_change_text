import speech_recognition as sr


def listen_and_replace():
    recognizer = sr.Recognizer()

    TARGET_WORD = "привет"
    REPLACEMENT_WORD = "Здравствуй, создатель!"

    with sr.Microphone() as source:
        print("Настройка под фоновый шум... Подождите секунду.")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Программа запущена! Говорите что-нибудь...")

        while True:
            try:
                audio = recognizer.listen(source, timeout=None, phrase_time_limit=5)
                
                text = recognizer.recognize_google(audio, language="ru-RU")
                print(f"Вы сказали: {text}")
                text_lower = text.lower()

                if TARGET_WORD in text_lower:
                    modified_text = text_lower.replace(TARGET_WORD, REPLACEMENT_WORD)
                    print(f" Результат: {modified_text}")
                else:
                    print(f" Результат (без изменений): {text}")

            except sr.UnknownValueError:
                pass
            except sr.RequestError as e:
                print(f"Ошибка сервиса распознавания: {e}")
            except KeyboardInterrupt:
                print("\nПрограмма остановлена.")
                break

if __name__ == "__main__":
    listen_and_replace()

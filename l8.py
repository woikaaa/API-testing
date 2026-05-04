import requests
import json


def get_random_joke():
    url = "https://official-joke-api.appspot.com/jokes/random"

    try:
        response = requests.get(url)
        response.raise_for_status()

        joke_data = response.json()
        setup = joke_data.get("setup")
        punchline = joke_data.get("punchline")

        if setup and punchline:
            print("Анекдот:")
            print(f"{setup}\n{punchline}")
        else:
            print("Помилка: отримано неповний анекдот.")

    except requests.exceptions.RequestException as e:
        print("Помилка при отриманні анекдота:", e)
    except json.JSONDecodeError as e:
        print("Помилка парсингу JSON:", e)


get_random_joke()

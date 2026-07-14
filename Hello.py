import random
<<<<<<< HEAD

def guess_the_number():
    print("=== ИГРА: Угадай число ===\n")
    
    level = int(input("Выбери уровень сложности (1-3): "))
    
    if level == 1:
        max_num = 30
    elif level == 2:
        max_num = 50
    else:
        max_num = 100
    
    secret = random.randint(1, max_num)
    attempts = 0
    
    print(f"\nЯ загадал число от 1 до {max_num}. Поехали!\n")
    
    while True:
        try:
            user_guess = int(input("Твой ответ: "))
            attempts += 1
            
            if user_guess < secret:
                print("↑ Выше")
            elif user_guess > secret:
                print("↓ Ниже")
            else:
                print(f"\n✅ Правильно! Угадал за {attempts} попыток")
                break
        except:
            print("Вводи только числа, придурок")
    
    if attempts <= 4:
        print("Ты читер или просто везучий ублюдок?")
    elif attempts <= 8:
        print("Неплохо")
    else:
        print("Мог бы и побыстрее, лох")

igri = 0 #Объявили переменную для количества игр
while True: #Начали цикл с игрой
    guess_the_number() #Сыграли игру
    igri += 1          #Увеличили кол-во игр
    while True: #Цикл проверки ответа на релевантность
        answer = input("Хотели бы Вы сыграть ещё раз? (Да/Нет) ").lower()  #Спрашиваем ответ
        if answer in ["да", "д"]: #Если "Да"
            break #Завершаем цикл проверки ответа
        elif answer in ["нет", "н"]: #Если "Нет"
            print("Ну и не надо!") #Возмущаемся
            break #Завершаем цикл проверки ответа
        else: #Если ни то ни другое
            print("Я не понял, что ты сказал, повтори") #Переспрашиваем
    if answer in ["нет", "н"]:
        break
#Начало цикла
        
print(f"Колличество игр: {igri}") #Выводим количество игр
=======
import json
from pathlib import Path

# === Функции ===
def load_records():
    try:
        with open("records.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"best": float('inf'), "games_played": 0}

def save_records(records):
    with open("records.json", "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

def play_round(max_number):
    secret = random.randint(1, max_number)
    attempts = 0
    print(f"\nЯ загадал число от 1 до {max_number}.")

    while True:
        try:
            guess = int(input("Твой вариант: "))
            attempts += 1

            if guess < secret:
                print("Мало ↑")
            elif guess > secret:
                print("Много ↓")
            else:
                print(f"✅ Угадал за {attempts} попыток!")
                return attempts
        except:
            print("Введи нормальное число!")

# === Основная программа ===
print("=== Угадай число v2.0 ===\n")

records = load_records()
total_games_today = 0
total_attempts_today = 0
best_today = float('inf')

print("Выбери сложность:")
print("1 - Легко (1-30)")
print("2 - Средне (1-50)")
print("3 - Жёстко (1-100)")

diff = input("\nНомер сложности: ")

if diff == "1":
    max_n = 30
elif diff == "3":
    max_n = 100
else:
    max_n = 50

print(f"\nХорошо, играем до {max_n}. Поехали!\n")

while True:
    total_games_today += 1
    attempts = play_round(max_n)
    
    total_attempts_today += attempts
    if attempts < best_today:
        best_today = attempts
    if attempts < records["best"]:
        records["best"] = attempts
        print("🎉 НОВЫЙ ЛУЧШИЙ РЕКОРД ВСЁ ВРЕМЯ!")

    again = input("\nЕщё одну игру? (да/нет): ").lower()
    if again not in ["да", "д", "yes", "y"]:
        break

# Сохраняем результаты
records["games_played"] += total_games_today
save_records(records)

print("\n" + "="*40)
print("РЕЗУЛЬТАТЫ СЕГОДНЯ")
print("="*40)
print(f"Сыграно игр: {total_games_today}")
print(f"Среднее попыток: {total_attempts_today / total_games_today:.1f}")
print(f"Лучший сегодня: {best_today}")
print(f"Общий рекорд: {records['best']} попыток")
print("="*40)
>>>>>>> 4a0a4cd3a314d2c63f6fdf6f3cdb67005b0531af

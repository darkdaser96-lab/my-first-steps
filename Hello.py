import random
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
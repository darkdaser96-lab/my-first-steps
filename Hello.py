import random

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



igri = 0

while True:
    guess_the_number()
    igri += 1

    while True:
        answer = input("Хотели бы Вы сыграть ещё раз? (Да/Нет) ").lower()

        if answer in ["да", "д"]:
            break
        elif answer in ["нет", "н"]:
            print("Ну и не надо!")
            break
        else:
            print("Я не понял, что ты сказал, повтори")

    if answer in ["нет", "н"]:
        break
        
print(f"Колличество игр: {igri}")
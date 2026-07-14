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
from datetime import date

name = input("Как тебя зовут? ")
city = input("В каком городе ты живёшь? ")

while True:
    try:
        age = int(input("Сколько тебе лет? "))
        break
    except ValueError:
        print("Это не число. Введите цифрами, например 20.")

if name == "":
    print("Привет, Аноним!")
else:
    print(f"Привет, {name}!")
if city == "":
    print("Нам важно от куда вы обращаетесь!")
else:
    print(f"Вы живёте в {city}")

print(f"Ваш год рождения {date.today().year - age}")
if age >= 18:
    print("Доступ разрешён")
else:
    print("Доступ запрещён")

#                 Задание 1: Основы работы с файлами
# Создайте текстовый файл notes.txt и запишите в него 3 строки: ваше имя, любимый фильм и любимую книгу.
# Прочитайте файл notes.txt и выведите его содержимое на экран.
# Допишите в файл notes.txt строку с вашим хобби.
# Снова прочитайте файл и убедитесь, что новая строка добавилась.

with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("моё имя: Дмитрий\n")
    file.write("мой любимый фильм: Достучаться до небес\n")
    file.write("моя любимая книга: Мастер и маргарита\n")
print("Содержимое файла после создания:")
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
with open('notes.txt', 'a', encoding='utf-8') as file:
    file.write("моё хобби: Рисование\n")
print("\nСодержимое файла после добавления хобби:")
with open('notes.txt', 'r', encoding='utf-8') as file:
    content = file.read()
    print(content)

#                 Задание 2: Обработка CSV

# Создайте CSV-файл students.csv с данными студентов в формате:
# Имя,Возраст,Средний балл
#               Иван,20,4.8
#               Мария,19,5.0
#               Алексей,21,4.5
# Прочитайте файл students.csv и выведите данные в формате:
# "Студент {Имя}, возраст {Возраст}, средний балл {Средний балл}".
# Добавьте в файл нового студента (любые данные).
# Выведите обновлённый список студентов.

import csv

FILENAME = "students.csv"

students = [
    ["Иван", 20, 4.8],
    ["Мария", 19, 5.0],
    ["Алексей", 21, 4.5]
]
with open(FILENAME, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)
with open(FILENAME, "a", newline="") as file:
    student = ["Ян", 22, 3.7]
    writer = csv.writer(file)
    writer = writer.writerow(student)
with open(FILENAME, "r", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        print(f"Студент {row[0]}, возраст {row[1]},средний бал {row[2]}")

#                 Задание 3: Поиск и фильтрация в файле

# Создайте файл products.csv с данными товаров:
# Название,Цена,Количество
#                 Хлеб,50,10
#                 Молоко,80,5
#                 Яблоки,120,15
# Напишите программу, которая:
# Считывает данные из файла.
# Выводит товары, цена которых больше 70.
# Записывает отфильтрованные товары в новый файл expensive_products.csv

FILENAM = "products.csv"
products = [
    ["Хлеб", 50, 10],
    ["Молоко", 80, 5],
    ["Яблоко", 120, 15]
]
with open(FILENAM, "w", newline="") as file:
    writer = csv.writer(file)
    writer = writer.writerows(products)
with open(FILENAM, "r", newline="") as file:
    reader = csv.reader(file)
    for product in reader:
        print(f"Название {product[0]}, Цена {product[1]}, Количество {product[2]}")
expensive_products = [product for product in products if int(product[1]) > 70]
print("Товары с ценой больше 70:")
for product in expensive_products:
    print(f"Название {product[0]}, Цена {product[1]}, Количество {product[2]}")

with open("expensive_products.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer = writer.writerows(expensive_products)
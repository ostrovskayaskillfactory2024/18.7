import random
import json

# Список учеников
students = ['Аполлон', 'Ярослав', 'Александра', 'Дарья', 'Ангелина']
students.sort()

# Список предметов
classes = ['Математика', 'Русский язык', 'Информатика']

# Словарь с оценками
students_marks = {}
for student in students:
    students_marks[student] = {}
    for class_ in classes:
        marks = [random.randint(1, 5) for _ in range(3)]
        students_marks[student][class_] = marks

def print_all_marks():
    """Вывод всех оценок по всем ученикам"""
    print("\nВсе оценки по всем ученикам:")
    for student in students:
        print(f"{student}:")
        for class_ in classes:
            print(f"  {class_}: {students_marks[student][class_]}")
        print()

def print_student_marks(student):
    """Вывод всех оценок конкретного ученика"""
    if student in students_marks:
        print(f"\nОценки ученика {student}:")
        for class_ in classes:
            print(f"  {class_}: {students_marks[student][class_]}")
    else:
        print("ОШИБКА: ученик не найден.")

def print_student_avg(student):
    """Вывод среднего балла по каждому предмету для конкретного ученика"""
    if student in students_marks:
        print(f"\nСредние баллы ученика {student}:")
        for class_ in classes:
            marks = students_marks[student][class_]
            avg = sum(marks) / len(marks)
            print(f"  {class_}: {avg:.2f}")
    else:
        print("ОШИБКА: ученик не найден.")

def add_mark():
    """Добавление оценки ученику по предмету"""
    student = input("Введите имя ученика: ")
    class_ = input("Введите предмет: ")
    mark = int(input("Введите оценку (1–5): "))

    if student in students_marks and class_ in students_marks[student]:
        students_marks[student][class_].append(mark)
        print(f"Для {student} по предмету {class_} добавлена оценка {mark}.")
    else:
        print("ОШИБКА: неверное имя ученика или название предмета.")

def edit_mark():
    """Редактирование оценки ученика по предмету"""
    student = input("Введите имя ученика: ")
    class_ = input("Введите предмет: ")

    if student not in students_marks or class_ not in students_marks[student]:
        print("ОШИБКА: ученик или предмет не найдены.")
        return

    marks = students_marks[student][class_]
    print(f"Текущие оценки по {class_}: {marks}")
    index = int(input("Введите номер оценки для редактирования (1–{}): ".format(len(marks)))) - 1

    if 0 <= index < len(marks):
        new_mark = int(input("Введите новую оценку (1–5): "))
        students_marks[student][class_][index] = new_mark
        print(f"Оценка изменена на {new_mark}.")
    else:
        print("ОШИБКА: неверный номер оценки.")

def delete_mark():
    """Удаление оценки ученика по предмету"""
    student = input("Введите имя ученика: ")
    class_ = input("Введите предмет: ")

    if student not in students_marks or class_ not in students_marks[student]:
        print("ОШИБКА: ученик или предмет не найдены.")
        return

    marks = students_marks[student][class_]
    print(f"Текущие оценки по {class_}: {marks}")
    index = int(input("Введите номер оценки для удаления (1–{}): ".format(len(marks)))) - 1

    if 0 <= index < len(marks):
        del students_marks[student][class_][index]
        print("Оценка удалена.")
    else:
        print("ОШИБКА: неверный номер оценки.")

def delete_student():
    """Удаление ученика"""
    student = input("Введите имя ученика для удаления: ")
    if student in students_marks:
        del students_marks[student]
        students.remove(student)
        print(f"Ученик {student} удалён.")
    else:
        print("ОШИБКА: ученик не найден.")

def add_student():
    """Добавление нового ученика"""
    student = input("Введите имя нового ученика: ")
    if student not in students_marks:
        students_marks[student] = {class_: [] for class_ in classes}
        students.append(student)
        students.sort()
        print(f"Ученик {student} добавлен.")
    else:
        print("ОШИБКА: ученик с таким именем уже существует.")


def edit_student_name():
    """Редактирование имени ученика"""
    old_name = input("Введите текущее имя ученика: ")

    # Проверка существования ученика
    if old_name not in students_marks:
        print("ОШИБКА: ученик не найден.")
        return

    new_name = input("Введите новое имя ученика: ")

    # Проверка на пустое имя
    if not new_name.strip():
        print("ОШИБКА: имя не может быть пустым.")
        return

    # Проверка на существование ученика с таким именем
    if new_name in students_marks:
        print("ОШИБКА: ученик с таким именем уже существует.")
        return

    # Обновление словаря оценок
    students_marks[new_name] = students_marks[old_name]
    del students_marks[old_name]

    # Обновление списка учеников
    students[students.index(old_name)] = new_name
    students.sort()  # Сортируем список после изменения

    print(f"Имя ученика успешно изменено с '{old_name}' на '{new_name}'.")

def add_subject():
    subject = input("Введите название предмета: ").strip()
    if not subject:
        print("ОШИБКА: название предмета не может быть пустым.")
        return
    if subject in classes:
        print("ОШИБКА: предмет уже существует.")
        return
    classes.append(subject)
    for student in students_marks:
        students_marks[student][subject] = []
    print(f"Предмет '{subject}' добавлен.")


def delete_subject():
    """Удаление предмета"""
    subject = input("Введите название предмета для удаления: ").strip()

    if not subject:
        print("ОШИБКА: название предмета не может быть пустым.")
        return

    if subject not in classes:
        print("ОШИБКА: предмет не найден.")
        return

    # Удаляем предмет из списка предметов
    classes.remove(subject)

    # Удаляем предмет из словаря оценок всех учеников
    for student in students_marks:
        if subject in students_marks[student]:
            del students_marks[student][subject]

    print(f"Предмет '{subject}' успешно удалён.")


def edit_subject():
    """Редактирование названия предмета"""
    old_subject = input("Введите текущее название предмета: ").strip()

    if old_subject not in classes:
        print("ОШИБКА: предмет не найден.")
        return

    new_subject = input("Введите новое название предмета: ").strip()

    if not new_subject:
        print("ОШИБКА: новое название не может быть пустым.")
        return

    if new_subject in classes:
        print("ОШИБКА: предмет с таким названием уже существует.")
        return

    # Обновляем список предметов
    index = classes.index(old_subject)
    classes[index] = new_subject

    # Обновляем словарь оценок всех учеников
    for student in students_marks:
        # Переносим оценки под новым названием
        students_marks[student][new_subject] = students_marks[student][old_subject]
        # Удаляем старое название
        del students_marks[student][old_subject]

    print(f"Название предмета изменено с '{old_subject}' на '{new_subject}'.")

def save_data():
    data = {'students': students, 'classes': classes, 'marks': students_marks}
    with open('school_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_data():
    try:
        with open('school_data.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        global students, classes, students_marks
        students, classes, students_marks = data['students'], data['classes'], data['marks']
    except FileNotFoundError:
        print("Файл данных не найден. Используются начальные значения.")

def main():
    load_data()  # Загрузка при старте
    while True:
        print('''
        Список команд:
        1.  Добавить оценку ученика по предмету
        2.  Вывести средний балл по всем предметам для каждого ученика
        3.  Вывести все оценки по всем ученикам
        4.  Вывести все оценки конкретного ученика
        5.  Вывести средний балл по каждому предмету для конкретного ученика
        6.  Редактировать оценку ученика по предмету
        7.  Удалить оценку ученика по предмету
        8.  Добавить нового ученика
        9.  Удалить ученика
        10. Редактировать имя ученика
        11. Добавить предмет
        12. Удалить предмет
        13. Редактировать название предмета
        14. Выход из программы
        ''')

        try:
            command = int(input('Введите команду: '))
        except ValueError:
            print("ОШИБКА: введите число от 1 до 12.")
            continue

        if command == 1:
            add_mark()
        elif command == 2:
            print('2. Средний балл по всем предметам для каждого ученика')
            for student in students:
                print(student)
                for class_ in classes:
                    marks = students_marks[student][class_]
                    avg = sum(marks) / len(marks) if marks else 0
                    print(f'{class_} - {avg:.2f}')
                print()
        elif command == 3:
            print_all_marks()
        elif command == 4:
            student = input("Введите имя ученика: ")
            print_student_marks(student)
        elif command == 5:
            student = input("Введите имя ученика: ")
            print_student_avg(student)
        elif command == 6:
            edit_mark()
        elif command == 7:
            delete_mark()
        elif command == 8:
            add_student()
        elif command == 9:
            delete_student()
        elif command == 10:
            edit_student_name()
        elif command == 11:
            add_subject()
        elif command == 12:
            delete_subject()
        elif command == 13:
            edit_subject()
        elif command == 14:
            save_data()
            print('Выход из программы.')
            break
        else:
            print("ОШИБКА: неверная команда. Введите число от 1 до 14.")


if __name__ == '__main__':
            main()

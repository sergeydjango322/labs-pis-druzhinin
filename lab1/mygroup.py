groupmates = [
    {
        "name": "Артём",
        "surname": "Афонин",
        "exams": ["Информатика", "ЭЭиС", "Web"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Илья",
        "surname": "Бабаев",
        "exams": ["История", "АиГ", "КТП"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Андрей",
        "surname": "Ветров",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Марина",
        "surname": "Дашиева",
        "exams": ["Философия", "ИС", "КТП"],
        "marks": [5, 3, 5]
    }
]

def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(10), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    for student in students:
        print(student["name"].ljust(15), student["surname"].ljust(10), str(student["exams"]).ljust(30), str(student["marks"]).ljust(20))
print_students(groupmates)


def average(marks):
    return round(sum(marks) / float(len(marks)), 2)

def main():
    raw = input("Введите минимальный средний балл: ").strip().replace(",", ".")
    try:
        threshold = float(raw)
    except ValueError:
        print("Ошибка: нужно число 4 или 3.5")
        return

    filtered = []
    for s in groupmates:
        if average(s["marks"]) > threshold:
            filtered.append(s)

    if filtered:
        print_students(filtered)
    else:
        print("Студентов с таким средним баллом не найдено.")

if __name__ == "__main__":
    main()
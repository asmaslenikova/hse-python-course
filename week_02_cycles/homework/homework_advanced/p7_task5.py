"""
Задача 5 (advanced). Таблица оценок: аналитика по студентам.

Таблица — список списков: строки — студенты, столбцы — оценки.
Имена студентов — отдельный список names той же длины.

5.1. Верните плоский список всех оценок.
5.2. Верните список средних оценок по студентам.
5.3. Верните список имён студентов со средним >= 4.5.
5.4. Верните dict: {имя: средняя оценка}.
5.5. Верните список имён студентов, отсортированных
     по средней оценке по убыванию.
"""


def flat(grades):
    return [grade for row in grades for grade in row]

def averages(grades):
    return [sum(row) / len(row) for row in grades]

def top_students(names, grades):
    means = averages(grades)
    return [
        names[i]
        for i in range(len(names))
        if means[i] >= 4.5
    ]

def name_to_average(names, grades):
    means = averages(grades)
    return {
        names[i]: means[i]
        for i in range(len(names))
    }


def sorted_names(names, grades):
    means = averages(grades)
    indices = sorted(
        range(len(names)),
        key=lambda i: means[i],
        reverse=True
    )
    return [names[i] for i in indices]

if __name__ == "__main__":
    names = ["Ann", "Bob", "Cara"]
    grades = [[5, 5, 4], [3, 3, 4], [5, 5, 5]]
    assert flat(grades) == [5, 5, 4, 3, 3, 4, 5, 5, 5]
    assert averages(grades) == [14 / 3, 10 / 3, 5.0]
    assert top_students(names, grades) == ["Cara"]
    assert name_to_average(names, grades) == {
        "Ann": 14 / 3,
        "Bob": 10 / 3,
        "Cara": 5.0,
    }
    assert sorted_names(names, grades) == ["Cara", "Ann", "Bob"]
    print("task5 (advanced): все тесты пройдены.")
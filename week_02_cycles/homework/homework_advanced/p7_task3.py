"""
Задача 3 (advanced). Обработка логов с уровнями.

Лог — список строк "LEVEL:message".

3.1. Верните dict: {уровень: количество записей}.
3.2. Верните список сообщений уровня "ERROR".
3.3. Верните список уровней, отсортированных по
     убыванию частоты (key=lambda).
3.4. Верните True, если есть и "ERROR", и "WARN".
3.5. Верните список сообщений длиной > 4 в верхнем регистре.
"""


def level_counts(logs):
    counts = {}

    for entry in logs:
        level = entry.split(":", 1)[0]

        if level not in counts:
            counts[level] = 0
        counts[level] += 1
    return counts


def error_messages(logs):
    result = []

    for entry in logs:
        parts = entry.split(":", 1)

        if parts[0] == "ERROR":
            result.append(parts[1])  # добавляем сообщение

    return result

def levels_by_frequency(logs):
    counts = level_counts(logs)
    return sorted(counts, key=lambda level: counts[level], reverse=True)


def has_error_and_warn(logs):
    counts = level_counts(logs)
    return "ERROR" in counts and "WARN" in counts


def long_messages_upper(logs):
    result = []
    for entry in logs:
        message = entry.split(":", 1)[1]

        if len(message) > 4:
            result.append(message.upper())

    return result


if __name__ == "__main__":
    logs = ["INFO:start", "WARN:slow", "ERROR:fail", "INFO:done", "ERROR:crash"]
    assert level_counts(logs) == {"INFO": 2, "WARN": 1, "ERROR": 2}
    assert error_messages(logs) == ["fail", "crash"]
    assert levels_by_frequency(logs) == ["INFO", "ERROR", "WARN"]
    assert has_error_and_warn(logs) is True
    assert long_messages_upper(logs) == ["START", "CRASH"]
    print("task3 (advanced): все тесты пройдены.")
# p8_task1.py — Домашняя работа 8, продвинутый уровень.
# Задача 1. Инкрементальный агрегатор логов из файла.
#
# Файл лога содержит строки вида:
#     "<timestamp> <user> <action>"
# Нужно прочитать файл построчно, не загружая всё в память,
# и построить сводку.
#
# Подзадачи:
#   6.1. Вернуть словарь {user: количество строк}, читая файл итеративно
#        (через for line in f, без readlines).
#   6.2. Вернуть множество действий (третий столбец) из файла.
#   6.3. Вернуть словарь {user: множество действий} — какие действия
#        делал каждый пользователь (без дубликатов).
#   6.4. Вернуть кортеж (user, action, count) — самая частая пара
#        (пользователь, действие); при равенстве — лексикографически
#        меньшая пара. Считать через while по списку пар.
#   6.5. Вернуть список пользователей, у которых есть действие "login",
#        но нет "logout" (в порядке первого появления в файле).
#        Использовать enumerate и множества.
from typing import Optional

def user_line_counts(path: str) -> dict[str, int]:
    counts = {}
    with open (path, encoding="utf-8") as f:
        for line in f:
            user = line.split()[1]
            if user in counts:
                counts[user] += 1
            else: counts[user] = 1
    return counts

def all_actions(path: str) -> set[str]:
    actions = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            action = line.split()[2]
            actions.add(action)
    return actions

def actions_by_user(path: str) -> dict[str, set[str]]:
    dictik = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            user = line.split()[1]
            action = line.split()[2]
            if user not in dictik:
                dictik[user] = set()
            dictik[user].add(action)
    return dictik

def top_user_action(path: str) -> tuple[Optional[str], Optional[str], int]:
    """у меня Python 3.9 и str | None не поддерживается, поэтому я использую Optional[str] из модуля typing"""
    pairs = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            timestamp, user, action = line.split()
            pairs.append((user, action))

    if not pairs:
        return None, None, 0

    counts = {}
    i = 0
    while i < len(pairs):
        pair = pairs[i]
        if pair in counts:
            counts[pair] += 1
        else:
            counts[pair] = 1
        i += 1

    best_pair = min(counts, key=lambda pair: (-counts[pair], pair))
    return best_pair[0], best_pair[1], counts[best_pair]


def logged_in_not_out(path: str) -> list[str]:
    first_seen = {}
    logged_in = set()
    logged_out = set()

    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f):
            timestamp, user, action = line.split()

            if user not in first_seen:
                first_seen[user] = i

            if action == "login":
                logged_in.add(user)
            elif action == "logout":
                logged_out.add(user)

    return [user for user in first_seen
            if user in logged_in and user not in logged_out]


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "app.log")
        with open(path, "w", encoding="utf-8") as f:
            f.write("10:00 alice login\n")
            f.write("10:01 bob login\n")
            f.write("10:02 alice upload\n")
            f.write("10:03 alice login\n")
            f.write("10:04 carol login\n")
            f.write("10:05 bob logout\n")
            f.write("10:06 carol upload\n")

        assert user_line_counts(path) == {"alice": 3, "bob": 2, "carol": 2}

        assert all_actions(path) == {"login", "upload", "logout"}

        assert actions_by_user(path) == {
            "alice": {"login", "upload"},
            "bob": {"login", "logout"},
            "carol": {"login", "upload"},
        }

        assert top_user_action(path) == ("alice", "login", 2)

        # login есть у всех, logout только у bob -> alice и carol
        assert logged_in_not_out(path) == ["alice", "carol"]

    # пустой файл
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "empty.log")
        open(path, "w", encoding="utf-8").close()

        assert user_line_counts(path) == {}
        assert all_actions(path) == set()
        assert actions_by_user(path) == {}
        assert top_user_action(path) == (None, None, 0)
        assert logged_in_not_out(path) == []

    print("p8_task6 (advanced): все assert-тесты пройдены.")
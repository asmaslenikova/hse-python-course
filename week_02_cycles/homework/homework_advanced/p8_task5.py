# p8_task5.py — Домашняя работа 8, продвинутый уровень.
# Задача 5. Скользящее окно по логу сессий с кортежами.
#
# Сессии — список кортежей (user, start, end), start/end — int.
# Гарантируется, что start <= end, но интервалы могут пересекаться.
#
# Подзадачи:
#   10.1. Вернуть кортеж (min_start, max_end) — общий диапазон времени.
#   10.2. Вернуть список кортежей (user, start, end) в порядке start,
#         при равенстве — по user (сортировка стабильна).
#   10.3. Вернуть максимальное число одновременно активных сессий
#         (через события +1/-1 и while по отсортированным событиям).
#   10.4. Вернуть множество пользователей, у которых был хотя бы
#         один интервал, полностью содержащийся в другом
#         (через двойной while).
#   10.5. Вернуть словарь {user: суммарное время, покрытое
#         объединением его сессий} (учёт пересечений, через while).

from typing import Optional

def time_span(
    sessions: list[tuple[str, int, int]]
) -> tuple[Optional[int], Optional[int]]:
    if not sessions:
        return None, None

    min_start = min(start for user, start, end in sessions)
    max_end = max(end for user, start, end in sessions)
    return min_start, max_end


def sorted_sessions(
    sessions: list[tuple[str, int, int]]
) -> list[tuple[str, int, int]]:
    return sorted(sessions, key=lambda session: (session[1], session[0]))


def max_concurrent(sessions: list[tuple[str, int, int]]) -> int:
    events = []

    for user, start, end in sessions:
        if start < end:
            events.append((start, 1))
            events.append((end, -1))

    # При равном времени завершение (-1) идёт перед началом (+1).
    events.sort()

    active = 0
    maximum = 0
    i = 0

    while i < len(events):
        active += events[i][1]
        maximum = max(maximum, active)
        i += 1

    return maximum


def contained_users(sessions: list[tuple[str, int, int]]) -> set[str]:
    users = set()
    i = 0

    while i < len(sessions):
        user, start, end = sessions[i]
        j = 0

        while j < len(sessions):
            if i != j:
                other_user, other_start, other_end = sessions[j]

                inside = other_start <= start and end <= other_end
                different = (start, end) != (other_start, other_end)

                if inside and different:
                    users.add(user)
                    break

            j += 1

        i += 1

    return users


def merged_duration_by_user(
    sessions: list[tuple[str, int, int]]
) -> dict[str, int]:
    by_user = {}

    for user, start, end in sessions:
        if user not in by_user:
            by_user[user] = []
        by_user[user].append((start, end))

    durations = {}

    for user, intervals in by_user.items():
        intervals.sort()
        current_start, current_end = intervals[0]
        total = 0
        i = 1

        while i < len(intervals):
            start, end = intervals[i]

            if start <= current_end:
                current_end = max(current_end, end)
            else:
                total += current_end - current_start
                current_start, current_end = start, end

            i += 1

        total += current_end - current_start
        durations[user] = total

    return durations


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    S = [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("alice", 20, 30),
        ("carol", 8, 9),
    ]

    assert time_span(S) == (0, 30)
    assert time_span([]) == (None, None)

    assert sorted_sessions(S) == [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("carol", 8, 9),
        ("alice", 20, 30),
    ]
    assert sorted_sessions([]) == []

    assert max_concurrent(S) == 3
    assert max_concurrent([]) == 0

    assert contained_users(S) == {"carol"}
    assert contained_users([("a", 0, 5), ("b", 0, 5)]) == set()

    assert merged_duration_by_user(S) == {"alice": 20, "bob": 10, "carol": 1}
    assert merged_duration_by_user([("a", 0, 10), ("a", 5, 15)]) == {"a": 15}
    assert merged_duration_by_user([]) == {}

    print("p8_task10 (advanced): все assert-тесты пройдены.")
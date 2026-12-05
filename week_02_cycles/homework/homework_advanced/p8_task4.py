# p8_task4.py — Домашняя работа 4, продвинутый уровень.
# Задача 4. Валидатор пакетов зависимостей.
#
# Пакеты описаны словарём {пакет: множество зависимостей}.
# Зависимости — имена других пакетов.
#
# Подзадачи:
#   9.1. Вернуть множество пакетов, от которых никто не зависит
#        (листья: нет входящих рёбер).
#   9.2. Вернуть множество пакетов, у которых нет зависимостей
#        (корни: пустое множество зависимостей).
#   9.3. Вернуть True, если есть цикл зависимостей
#        (простой DFS с while и множеством visited/stack).
#   9.4. Вернуть список пакетов в порядке топологической сортировки
#        (Kahn: while + словарь входящих степеней + множество готовых).
#        Если есть цикл — вернуть пустой список.
#   9.5. Вернуть словарь {пакет: число транзитивных зависимостей}
#        (все достижимые пакеты, без самого пакета).


def leaf_packages(graph: dict[str, set[str]]) -> set[str]:
    dependencies = set()
    for deps in graph.values():
        dependencies.update(deps)

    return set(graph) - dependencies

def root_packages(graph: dict[str, set[str]]) -> set[str]:
    return {package for package, deps in graph.items() if not deps}


def has_cycle(graph: dict[str, set[str]]) -> bool:
    visited = set()
    active = set()

    for start in graph:
        if start in visited:
            continue

        visited.add(start)
        active.add(start)
        stack = [(start, iter(graph[start]))]

        while stack:
            package, dependencies = stack[-1]
            dependency = next(dependencies, None)

            if dependency is None:
                stack.pop()
                active.remove(package)
            elif dependency in active:
                return True
            elif dependency not in visited:
                visited.add(dependency)
                active.add(dependency)
                stack.append(
                    (dependency, iter(graph.get(dependency, set())))
                )
    return False


def topo_order(graph: dict[str, set[str]]) -> list[str]:
    indegree = {package: len(deps) for package, deps in graph.items()}
    dependents = {package: set() for package in graph}

    for package, deps in graph.items():
        for dependency in deps:
            dependents.setdefault(dependency, set()).add(package)
            indegree.setdefault(dependency, 0)

    ready = {package for package, count in indegree.items() if count == 0}
    order = []

    while ready:
        package = min(ready)
        ready.remove(package)
        order.append(package)

        for dependent in dependents.get(package, set()):
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                ready.add(dependent)

    if len(order) != len(indegree):
        return []

    return order


def transitive_counts(graph: dict[str, set[str]]) -> dict[str, int]:
    counts = {}

    for start in graph:
        visited = {start}
        stack = list(graph[start])

        while stack:
            package = stack.pop()

            if package in visited:
                continue

            visited.add(package)
            stack.extend(graph.get(package, set()))

        counts[start] = len(visited) - 1

    return counts

# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    G = {
        "app": {"lib", "utils"},
        "lib": {"utils"},
        "utils": set(),
    }

    assert leaf_packages(G) == {"app"}
    assert leaf_packages({}) == set()

    assert root_packages(G) == {"utils"}
    assert root_packages({}) == set()

    assert has_cycle(G) is False
    assert has_cycle({"a": {"b"}, "b": {"a"}}) is True
    assert has_cycle({"a": {"b"}, "b": {"c"}, "c": set()}) is False
    assert has_cycle({}) is False

    order = topo_order(G)
    assert order.index("utils") < order.index("lib") < order.index("app")
    assert topo_order({"a": {"b"}, "b": {"a"}}) == []
    assert topo_order({}) == []

    assert transitive_counts(G) == {"app": 2, "lib": 1, "utils": 0}
    assert transitive_counts({"a": {"b"}, "b": {"a"}}) == {"a": 1, "b": 1}
    assert transitive_counts({}) == {}

    print("p8_task9 (advanced): все assert-тесты пройдены.")
from enum import Enum
from typing import List
import sys

# Определение цветов для вершин графа
class Color(Enum):
    NOT_VISITED = 0
    IN_STACK = 1
    DONE = 2

# Проверка наличия цикла в ориентированном графе
def has_cycle(list: List[List[int]]) -> bool:
    _validate_adj(list)

    n = len(list)
    color = [Color.NOT_VISITED] * n

    def dfs(v: int) -> bool:
        color[v] = Color.IN_STACK
        for to in list[v]:
            if color[to] == Color.IN_STACK:
                return True
            if color[to] == Color.NOT_VISITED and dfs(to):
                return True
        color[v] = Color.DONE
        return False

    for v in range(n):
        if color[v] == Color.NOT_VISITED:
            if dfs(v):
                return True
    return False

# Чтение списка смежности из ввода пользователя
def read_adj_list() -> list[list[int]]:
    while True:
        try:
            n = int(input("Введите количество вершин n: "))
            if n <= 0:
                raise ValueError
            break
        except ValueError:
            print("n должно быть положительным целым числом")

    adj = []

    print("\nВведите список смежности.")
    print("Каждая строка — номера соседей через пробел.")
    print("Допустимые вершины: от 0 до", n - 1)
    print("Пустая строка — нет рёбер.\n")

    for i in range(n):
        while True:
            try:
                line = input(f"{i}: ").strip()
                if not line:
                    adj.append([])
                    break

                neighbors = list(map(int, line.split()))

                for v in neighbors:
                    if v < 0 or v >= n:
                        raise ValueError(f"вершина {v} вне диапазона")

                adj.append(neighbors)
                break

            except ValueError:
                print(f"Ошибка: вводите числа от 0 до {n-1}. Попробуйте ещё раз.")
    return adj

def _validate_adj(adj: List[List[int]]) -> None:
    if not isinstance(adj, list):
        raise TypeError("Граф должен быть списком списков")

    n = len(adj)

    for i, row in enumerate(adj):
        if not isinstance(row, list):
            raise TypeError(f"adj[{i}] не список")

        for v in row:
            if not isinstance(v, int):
                raise TypeError(f"Вершина {v} в adj[{i}] не int")
            if v < 0 or v >= n:
                raise ValueError(
                    f"Вершина {v} в adj[{i}] вне диапазона 0..{n-1}"
                )
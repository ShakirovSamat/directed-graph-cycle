import unittest
from utils import has_cycle

# Тесты для функции has_cycle
class TestHasCycle(unittest.TestCase):
    # Простой цикл 
    def test_simple_cycle(self):
        g = [[1], [2], [0]]
        self.assertTrue(has_cycle(g))

    # Ориентированный ациклический граф:
    def test_dag(self):
        g = [[1, 2], [3], [3], [4], []]
        self.assertFalse(has_cycle(g))

    # Самопетля
    def test_self_loop(self):
        g = [[1], [2], [2]]
        self.assertTrue(has_cycle(g))

    # Несвязный граф без циклов
    def test_disconnected_no_cycle(self):
        g = [[1], [], [3], [], []]
        self.assertFalse(has_cycle(g))

    # Несвязный граф с циклом в одной компоненте
    def test_disconnected_with_cycle(self):
        g = [[1], [2], [0], [4], []]
        self.assertTrue(has_cycle(g))

    # Граф без рёбер
    def test_empty_edges(self):
        g = [[], [], [], []]
        self.assertFalse(has_cycle(g))

    def test_invalid_vertex_out_of_range(self):
        # Вершина 5 вне диапазона (n = 2)
        g = [[1], [5]]
        with self.assertRaises(ValueError):
            has_cycle(g)

    def test_invalid_negative_vertex(self):
        # Отрицательный номер вершины
        g = [[-1], []]
        with self.assertRaises(ValueError):
            has_cycle(g)

    def test_invalid_not_int_vertex(self):
        # Вершина не int
        g = [[1.5], []]
        with self.assertRaises(TypeError):
            has_cycle(g)

    def test_invalid_not_list_row(self):
        # Строка списка смежности не list
        g = [[1], "abc"]
        with self.assertRaises(TypeError):
            has_cycle(g)

    def test_invalid_adj_not_list(self):
        # Сам граф не список
        g = "not a graph"
        with self.assertRaises(TypeError):
            has_cycle(g)

if __name__ == "__main__":
    unittest.main()
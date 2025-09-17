class Stack:
    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Underflow: pila vacía")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Underflow: pila vacía")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def __repr__(self):
        return f"Stack({self._data})"


# ============= Programa demostrativo =============
if __name__ == "__main__":
    s = Stack()

    # Insertar 1..5
    for i in range(1, 6):
        s.push(i)
        print(f"push({i}) -> {s}")

    # Mostrar el elemento superior
    print(f"peek() = {s.peek()}")

    # Eliminar todos mostrando estado
    while not s.is_empty():
        val = s.pop()
        print(f"pop() -> {val} ; pila = {s}")



import unittest

class TestStack(unittest.TestCase):
    def test_insercion_y_tamano(self):
        s = Stack()
        for i in range(1, 6):
            s.push(i)
        self.assertEqual(s.size(), 5)

    def test_peek(self):
        s = Stack()
        for i in range(1, 6):
            s.push(i)
        self.assertEqual(s.peek(), 5)

    def test_pop_orden_lifo(self):
        s = Stack()
        for i in range(1, 6):
            s.push(i)
        salida = [s.pop() for _ in range(5)]
        self.assertEqual(salida, [5, 4, 3, 2, 1])


if __name__ == "__main__":
    unittest.main()

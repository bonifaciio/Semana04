import sys
import unittest

class Stack:
    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Underflow: la pila está vacía")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Underflow: la pila está vacía")
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def __repr__(self):
        return f"Stack({self._data})"


# =================================
# Pila con límite y Overflow
# =================================
class OverflowErrorStack(Exception):
    """Excepción específica para overflow de pila limitada."""
    pass

class LimitedStack(Stack):
    def __init__(self, capacity=3):
        super().__init__()
        self.capacity = capacity

    def push(self, item):
        if self.size() >= self.capacity:
            raise OverflowErrorStack(f"Overflow: pila llena (capacidad={self.capacity})")
        super().push(item)


# =========================
# DEMO solicitado
# =========================
def demo():
    print("=== Ejercicio 2: Manejo de excepciones ===")
    s = LimitedStack(capacity=3)

    # Llenar hasta el tope
    try:
        for x in (10, 20, 30):
            s.push(x)
            print(f"push({x}) -> {s}")
        # Intento de overflow
        print("Intentando push(40) ...")
        s.push(40)
    except OverflowErrorStack as e:
        print(f"[EXCEPCIÓN] {e}")

    # Vaciar y provocar underflow
    try:
        while True:
            val = s.pop()
            print(f"pop() -> {val} ; pila = {s}")
    except IndexError as e:
        print(f"[EXCEPCIÓN] {e}")


# =========================
# TESTS (3 casos)
# =========================
class TestLimitedStack(unittest.TestCase):

    def test_overflow_al_cuarto(self):
        s = LimitedStack(3)
        s.push(1); s.push(2); s.push(3)
        with self.assertRaises(OverflowErrorStack):
            s.push(4)

    def test_underflow_en_vacia(self):
        s = LimitedStack(3)
        with self.assertRaises(IndexError):
            s.pop()

    def test_operaciones_normales(self):
        s = LimitedStack(3)
        s.push(1); s.push(2)
        self.assertEqual(s.size(), 2)
        self.assertEqual(s.peek(), 2)
        self.assertEqual(s.pop(), 2)
        self.assertEqual(s.pop(), 1)
        self.assertTrue(s.is_empty())


if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=["ignored", "-v"])
    else:
        demo()

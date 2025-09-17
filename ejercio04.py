import sys
import unittest

class DynamicArrayStack:
    def __init__(self, initial_capacity=2):
        self._capacity = max(1, initial_capacity)
        self._data = [None] * self._capacity
        self._n = 0

    def _resize(self, new_cap):
        new_data = [None] * new_cap
        for i in range(self._n):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_cap

    def push(self, item):
        if self._n == self._capacity:
            self._resize(self._capacity * 2)
            print(f"[CAPACIDAD ↑] Nueva capacidad = {self._capacity}")
        self._data[self._n] = item
        self._n += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Underflow: la pila está vacía")
        self._n -= 1
        item = self._data[self._n]
        self._data[self._n] = None
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("Underflow: la pila está vacía")
        return self._data[self._n - 1]

    def is_empty(self): return self._n == 0
    def size(self): return self._n
    def capacity(self): return self._capacity
    def __repr__(self):
        active = [self._data[i] for i in range(self._n)]
        return f"DynamicArrayStack(size={self._n}, cap={self._capacity}, data={active})"

def demo():
    print("=== Ejercicio 4: DynamicArrayStack ===")
    s = DynamicArrayStack(initial_capacity=2)
    for i in range(10):
        s.push(i)
        print(f"push({i}) -> {s}")

class TestDynamicArrayStack(unittest.TestCase):
    def test_crece_a_4(self):
        s = DynamicArrayStack(initial_capacity=2)
        s.push(1); s.push(2)  # cap 2
        s.push(3)             # trigger resize -> 4
        self.assertEqual(s.capacity(), 4)
        self.assertEqual(s.size(), 3)

    def test_diez_elementos(self):
        s = DynamicArrayStack(initial_capacity=2)
        for i in range(10):
            s.push(i)
        self.assertEqual(s.size(), 10)
        self.assertGreaterEqual(s.capacity(), 10)

    def test_pop_funciona(self):
        s = DynamicArrayStack(initial_capacity=2)
        s.push(7); s.push(8); s.push(9)  # crece a 4
        self.assertEqual(s.pop(), 9)
        self.assertEqual(s.size(), 2)
        self.assertEqual(s.peek(), 8)

if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=["ignored","-v"])
    else:
        demo()

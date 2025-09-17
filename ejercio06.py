import sys
import unittest

class Stack:
    def __init__(self): self._data = []
    def push(self, x): self._data.append(x)
    def pop(self):
        if self.is_empty(): raise IndexError("Underflow: pila vacía")
        return self._data.pop()
    def peek(self):
        if self.is_empty(): raise IndexError("Underflow: pila vacía")
        return self._data[-1]
    def is_empty(self): return len(self._data) == 0

def esta_balanceada(expr: str) -> bool:
    pares = {')': '(', ']': '[', '}': '{'}
    s = Stack()
    for ch in expr:
        if ch in "([{":
            s.push(ch)
        elif ch in ")]}":
            if s.is_empty(): return False
            if s.pop() != pares[ch]: return False
        else:
            pass
    return s.is_empty()

def demo():
    print("=== Ejercicio 6: Verificador de paréntesis ===")
    casos = [
        "((2+3)*(5-1))",
        "((2+3)*5-1))",
        "{[()]}",
        "{[(])}"
    ]
    for expr in casos:
        print(f"{expr!r} -> {'Expresión balanceada' if esta_balanceada(expr) else 'Expresión NO balanceada'}")

class TestBalanceo(unittest.TestCase):
    def test_balanceada_simple(self):
        self.assertTrue(esta_balanceada("((2+3)*(5-1))"))

    def test_no_balanceada_extra(self):
        self.assertFalse(esta_balanceada("((2+3)*5-1))"))

    def test_mixtas(self):
        self.assertTrue(esta_balanceada("{[()]}"))
        self.assertFalse(esta_balanceada("{[(])}"))

if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=["ignored","-v"])
    else:
        demo()

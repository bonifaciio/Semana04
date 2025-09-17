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
    def size(self): return len(self._data)

class BrowserHistory:
    def __init__(self): self.stack = Stack()

    def visit(self, url: str):
        self.stack.push(url)

    def current(self):
        return None if self.stack.is_empty() else self.stack.peek()

    def go_back(self):
        if self.stack.is_empty():
            print("No hay historial para volver.")
            return (None, None)
        actual = self.stack.pop()
        if self.stack.is_empty():
            print(f"Saliste de {actual}. No hay página anterior.")
            return (actual, None)
        anterior = self.stack.peek()
        print(f"Back desde {actual} -> ahora en {anterior}")
        return (actual, anterior)

def demo():
    print("=== Ejercicio 3: Back del navegador ===")
    paginas = ["google.com","youtube.com","github.com","tecsup.edu.pe","wikipedia.org"]
    bh = BrowserHistory()
    for p in paginas:
        bh.visit(p); print(f"Visita: {p} ; actual = {bh.current()}")
    bh.go_back(); bh.go_back(); bh.go_back(); bh.go_back(); bh.go_back()

class TestBrowserHistory(unittest.TestCase):
    def test_un_retroceso(self):
        bh = BrowserHistory()
        for p in ["a","b","c"]:
            bh.visit(p)
        quitada, regreso = bh.go_back()
        self.assertEqual(quitada, "c")
        self.assertEqual(regreso, "b")

    def test_agotar_historial(self):
        bh = BrowserHistory()
        for p in ["x","y"]:
            bh.visit(p)
        bh.go_back()  
        quitada, regreso = bh.go_back()  
        self.assertEqual(quitada, "x")
        self.assertIsNone(regreso)

    def test_sin_historial(self):
        bh = BrowserHistory()
        quitada, regreso = bh.go_back()
        self.assertIsNone(quitada)
        self.assertIsNone(regreso)

if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=["ignored","-v"])
    else:
        demo()

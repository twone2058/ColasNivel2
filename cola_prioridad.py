# Cola de prioridad (insercion ordenada)
# menor numero = mayor prioridad

class Nodo:
    def __init__(self, dato, prioridad):
        self.dato      = dato
        self.prioridad = prioridad
        self.siguiente = None


class ColaPrioridad:
    def __init__(self):
        self.frente = None   # nodo con mayor prioridad (numero mas bajo)
        self.final  = None   # nodo con menor prioridad (numero mas alto)

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, dato, prioridad):
        nuevo = Nodo(dato, prioridad)

        # caso 1: la cola esta vacia
        if self.esta_vacia():
            self.frente = self.final = nuevo
            return

        # caso 2: el nuevo tiene mayor prioridad que el frente actual
        if prioridad < self.frente.prioridad:
            nuevo.siguiente = self.frente
            self.frente = nuevo
            return

        # caso 3: buscamos la posicion correcta recorriendo la cola
        anterior = None
        actual   = self.frente

        while actual and actual.prioridad <= prioridad:
            anterior = actual
            actual   = actual.siguiente

        # insertamos entre 'anterior' y 'actual'
        anterior.siguiente = nuevo
        nuevo.siguiente    = actual

        # si se inserto al final, actualizamos el puntero final
        if nuevo.siguiente is None:
            self.final = nuevo

    def desencolar(self):
        if self.esta_vacia():
            raise IndexError("La cola esta vacia.")

        # siempre sacamos el frente (mayor prioridad)
        nodo        = self.frente
        self.frente = self.frente.siguiente

        if self.frente is None:
            self.final = None

        return nodo.dato

    def ver(self):
        actual = self.frente
        items  = []
        while actual:
            items.append(f"{actual.dato}(p={actual.prioridad})")
            actual = actual.siguiente
        print(" -> ".join(items))


# --- prueba ---
if __name__ == "__main__":
    cq = ColaPrioridad()
    cq.encolar("A", 3)
    cq.encolar("B", 1)   # mayor prioridad: va al frente
    cq.encolar("C", 2)
    cq.encolar("D", 5)   # menor prioridad: va al final

    cq.ver()
    # B(p=1) -> C(p=2) -> A(p=3) -> D(p=5)

    while not cq.esta_vacia():
        print(cq.desencolar(), end=" ")
    # B C A D

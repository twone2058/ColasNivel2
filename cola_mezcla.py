# Mezclar dos colas intercalandolas (interleaving)
# toma un elemento de cada cola alternadamente

class Nodo:
    def __init__(self, valor):
        self.valor     = valor
        self.siguiente = None


class Cola:
    def __init__(self):
        self.frente = None
        self.final  = None

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, valor):
        nuevo = Nodo(valor)
        if self.esta_vacia():
            self.frente = self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final           = nuevo

    def desencolar(self):
        if self.esta_vacia():
            raise IndexError("Cola vacia.")
        valor       = self.frente.valor
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        return valor


def mezclar_colas(q1, q2):
    mezclada = Cola()
    turno_q1 = True   # True = turno de q1, False = turno de q2

    # seguimos mientras alguna de las dos tenga elementos
    while not q1.esta_vacia() or not q2.esta_vacia():

        if turno_q1 and not q1.esta_vacia():
            # le toca a q1 y tiene elementos
            mezclada.encolar(q1.desencolar())

        elif not turno_q1 and not q2.esta_vacia():
            # le toca a q2 y tiene elementos
            mezclada.encolar(q2.desencolar())

        # alternamos el turno siempre, aunque la cola estuviera vacia
        turno_q1 = not turno_q1

    return mezclada


# --- prueba ---
if __name__ == "__main__":
    ca = Cola()
    cb = Cola()

    for v in [1, 3, 5]:      ca.encolar(v)   # cola A: 1 3 5
    for v in [2, 4, 6, 8]:   cb.encolar(v)   # cola B: 2 4 6 8

    resultado = mezclar_colas(ca, cb)

    while not resultado.esta_vacia():
        print(resultado.desencolar(), end=" ")
    # 1 2 3 4 5 6 8

# Cola con limite de tamanio
# cuando esta llena y llega un nuevo elemento,
# se descarta automaticamente el mas antiguo

class NodoSimple:
    def __init__(self, valor):
        self.valor     = valor
        self.siguiente = None


class ColaLimitada:
    def __init__(self, maximo):
        self.frente  = None
        self.final   = None
        self.maximo  = maximo   # cuantos elementos caben
        self.tamanio = 0        # cuantos hay actualmente

    def esta_vacia(self):
        return self.frente is None

    def esta_llena(self):
        return self.tamanio == self.maximo

    def encolar(self, valor):
        # si no hay espacio, eliminamos el elemento mas antiguo
        if self.esta_llena():
            descartado = self.desencolar()
            print(f"  [cola llena] se descarto: {descartado}")

        nuevo = NodoSimple(valor)

        if self.esta_vacia():
            self.frente = self.final = nuevo
        else:
            # el nuevo siempre se agrega al final
            self.final.siguiente = nuevo
            self.final           = nuevo

        self.tamanio += 1

    def desencolar(self):
        if self.esta_vacia():
            raise IndexError("La cola esta vacia.")

        valor       = self.frente.valor
        self.frente = self.frente.siguiente

        if self.frente is None:
            self.final = None

        self.tamanio -= 1
        return valor


# --- prueba ---
if __name__ == "__main__":
    cl = ColaLimitada(maximo=3)

    for i in range(1, 6):    # encolamos 1, 2, 3, 4, 5
        print(f"Encolando {i} (tamanio actual: {cl.tamanio})")
        cl.encolar(i)

    print("\nContenido final:")
    while not cl.esta_vacia():
        print(cl.desencolar(), end=" ")
    # 3 4 5  (los elementos 1 y 2 fueron descartados)

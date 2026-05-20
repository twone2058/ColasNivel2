# Cola de tareas con TTL (tiempo de expiracion)
# cada tarea expira despues de N segundos
# al desencolar, se descartan automaticamente las expiradas

import time


class NodoTarea:
    def __init__(self, nombre, ttl_segundos):
        self.nombre    = nombre
        # guardamos el momento exacto en que esta tarea expira
        self.expira_en = time.time() + ttl_segundos
        self.siguiente = None


class ColaTareas:
    def __init__(self):
        self.frente = None
        self.final  = None

    def esta_vacia(self):
        return self.frente is None

    def agregar_tarea(self, nombre, ttl_segundos):
        nodo = NodoTarea(nombre, ttl_segundos)
        if self.esta_vacia():
            self.frente = self.final = nodo
        else:
            self.final.siguiente = nodo
            self.final           = nodo

    def obtener_valida(self):
        # capturamos el tiempo actual una sola vez para ser consistentes
        ahora = time.time()

        # descartamos todas las tareas cuyo tiempo de expiracion ya paso
        while self.frente and self.frente.expira_en <= ahora:
            descartada  = self.frente.nombre
            self.frente = self.frente.siguiente
            print(f"  [expirada] se descarto: {descartada}")

        # si despues de descartar no queda nada valido, lanzamos error
        if self.esta_vacia():
            raise IndexError("No quedan tareas validas en la cola.")

        # tomamos la primera tarea vigente
        nodo        = self.frente
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None

        return nodo.nombre

    def mostrar_estado(self):
        ahora  = time.time()
        actual = self.frente
        if self.esta_vacia():
            print("  (cola vacia)")
            return
        while actual:
            restante = round(actual.expira_en - ahora, 1)
            estado   = "vigente" if restante > 0 else "EXPIRADA"
            print(f"  {actual.nombre}: {restante}s restantes ({estado})")
            actual = actual.siguiente


# --- prueba ---
if __name__ == "__main__":
    ct = ColaTareas()
    ct.agregar_tarea("Tarea-A", ttl_segundos=1)   # expira en 1 segundo
    ct.agregar_tarea("Tarea-B", ttl_segundos=4)   # expira en 4 segundos
    ct.agregar_tarea("Tarea-C", ttl_segundos=6)   # expira en 6 segundos

    print("Estado inicial:")
    ct.mostrar_estado()

    print("\nEsperando 2 segundos...")
    time.sleep(2)   # Tarea-A ya expiro

    print("Obteniendo primera tarea valida:")
    print(" ->", ct.obtener_valida())   # descarta A, devuelve B

    print("\nEstado tras desencolar:")
    ct.mostrar_estado()

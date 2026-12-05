# ---------------------------
# Clase Mascota
# ---------------------------
class Mascota:
    # Método constructor: inicializa los atributos
    def __init__(self, nombre, tipo, edad):
        self.nombre = nombre   # Atributo 1
        self.tipo = tipo       # Atributo 2
        self.edad = edad       # Atributo 3

    # Método 1: Mostrar información
    def mostrar_informacion(self):
        print(f"📌 Nombre: {self.nombre}")
        print(f"📌 Tipo: {self.tipo}")
        print(f"📌 Edad: {self.edad} años")
        print("-" * 30)

    # Método 2: Emitir sonido
    def hacer_sonido(self, sonido):
        print(f"{self.nombre} dice: {sonido} 🐾")
        print("-" * 30)


# ---------------------------
# Crear objetos (instancias)
# ---------------------------
print("=== MIS MASCOTAS ===")
print("-" * 30)

# Objeto 1
gato = Mascota("kira", "Gatita", 3)
gato.mostrar_informacion()
gato.hacer_sonido("¡Miau miau!")

# Objeto 2
perra = Mascota("Mimi", "Perrita", 7)
perra.mostrar_informacion()
perra.hacer_sonido("¡Guau guau!")
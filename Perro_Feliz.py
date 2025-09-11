# Autor: Sergio Gabriel Chaves Mosquera
# Asignación: Primeros Pasos Github
# Objetivo del programa: Mostrar el estado de ánimo de un perro según las interacciones

class Perro:
    # Constructor
    def __init__(self, edad, nombre, color_ojos, color_pelaje, raza, animo):
        self.edad = edad
        self.nombre = nombre
        self.color_ojos = color_ojos
        self.color_pelaje = color_pelaje
        self.raza = raza
        self.animo = animo
        # Atributos para el estado de ánimo
        self.acariciado = False
        self.alimentado = False
        self.paseado = False

    # Métodos
    def ladrar(self):
        print("Guau guau")
        
    def saludar(self):
        print(f"Hola, mi nombre es {self.nombre}")
        
    def acariciar(self):
        print(f"*{self.nombre} fue acariciado.*")
        self.acariciado = True
           
    def alimentar(self):
        print(f"*{self.nombre} ya comió.*")
        self.alimentado = True
    
    def pasear(self):
        print(f"*{self.nombre} ya fue sacado a dar un paseo.*")
        self.paseado = True


# --------------------------
# Ingreso de datos por consola
# --------------------------
nombre = input("Ingrese el nombre del perro: ")
edad = int(input("Ingrese la edad del perro: "))
color_ojos = input("Ingrese el color de los ojos: ")
color_pelaje = input("Ingrese el color del pelaje: ")
raza = input("Ingrese la raza del perro: ")

# Crear objeto Perro con estado inicial
mi_perro = Perro(edad, nombre, color_ojos, color_pelaje, raza, "Triste")

# Mostrar atributos
print(f"\nTu perro se llama {mi_perro.nombre}, tiene {mi_perro.edad} años, tiene ojos de color {mi_perro.color_ojos} y pelaje de color {mi_perro.color_pelaje}. Su raza es {mi_perro.raza} y su estado de animo actual es {mi_perro.animo}")

# Ejecución de métodos
print("\n--- Interacciones ---")
mi_perro.saludar()
mi_perro.ladrar()
mi_perro.acariciar()
mi_perro.alimentar()
mi_perro.pasear()

# Verificar estado final
if mi_perro.acariciado and mi_perro.alimentado and mi_perro.paseado:
    mi_perro.animo = "Feliz"
elif mi_perro.acariciado or mi_perro.alimentado or mi_perro.paseado:
    mi_perro.animo = "Serio"
else:
    mi_perro.animo = "Triste"

print(f"\nAl final del día, {mi_perro.nombre} está {mi_perro.animo}.\n")

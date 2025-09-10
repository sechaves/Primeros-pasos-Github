#Autor: Sergio Gabriel Chaves Mosquera
#Asignación: Primeros Pasos Github
#Objetivo del programa: Mostrar el estado de animo de un objeto dentro de la clase Perro

class Perro:
    #Constructor
    def __init__(self, edad, nombre, color_ojos, color_pelaje, raza, animo):
        self.edad = edad
        self.nombre = nombre
        self.color_ojos = color_ojos
        self.color_pelaje = color_pelaje
        self.raza = raza
        self.animo = animo
        #Atributos para el estado de animo
        self.acariciado = False
        self.alimentado = False
        self.paseado = False
        
    #Métodos
    def ladrar(self):
        print("Guau guau")
        
    def saludar(self):
        print(f"Hola, mi nombre es {self.nombre}")
        
    def acariciar(self):
        print(f"{self.nombre} fue acariciado.")
        self.acariciado = True
           
    def alimentar(self):
        print(f"{self.nombre} ya comió.")
        self.alimentado = True
    
    def pasear(self):
        print(f"{self.nombre} ya fue sacado a dar un paseo.")
        self.paseado = True
        
        
#Objetos
mi_perro = Perro(3, "Arthur", "azul", "blanco con orejas negras", "papillon", "serio")
perro_laura = Perro(8, "Dutch", "cafes", "cafe con negro", "san bernardo", "triste")
perro_maria = Perro(14, "Hosea", "miel", "amarillo y blanco", "poodle", "asustado")

#Primer Print con atributos de cada perro
print(f"Mi perro se llama {mi_perro.nombre}, tiene {mi_perro.edad} años tiene ojos de color {mi_perro.color_ojos} y pelaje de color {mi_perro.color_pelaje}. Su raza es {mi_perro.raza}.")
print(f"El perro de Laura se llama {perro_laura.nombre}, tiene {perro_laura.edad} años tiene ojos de color {perro_laura.color_ojos} y pelaje de color {perro_laura.color_pelaje}. Su raza es {perro_laura.raza}.")
print(f"El perro de Maria se llama {perro_maria.nombre}, tiene {perro_maria.edad} años tiene ojos de color {perro_maria.color_ojos} y pelaje de color {perro_maria.color_pelaje}. Su raza es {perro_maria.raza}.")

#Lista de Objetos
perros = [mi_perro, perro_laura, perro_maria]

#Ejecucion Metodos para objeto mi_perro
mi_perro.saludar()
mi_perro.ladrar()
mi_perro.acariciar()
mi_perro.alimentar()
mi_perro.pasear()

#Ejecucion Metodos para objeto perro_laura
perro_laura.saludar()
perro_laura.ladrar()

#Ejecucion Metodos para objeto perro_maria
perro_maria.saludar()
perro_maria.ladrar()
perro_maria.acariciar()
perro_maria.pasear()

#Verificar perros que hayan cumplido los 3 metodos para que este feliz, si cumplio alguno estará serio y si no cumple ninguno, estara triste
for Perro in perros:
    if Perro.acariciado and Perro.alimentado and Perro.paseado:
        Perro.animo = "Feliz"
        print(f"Por la noche, {Perro.nombre} esta {Perro.animo}.")
        
    elif Perro.acariciado or Perro.alimentado or Perro.paseado:
        Perro.animo = "Serio"
        print(f"En la noche, {Perro.nombre} esta {Perro.animo}.")
        
    else:
        Perro.animo = "Triste"
        print(f"En la noche, {Perro.nombre} esta {Perro.animo} porque no ha ni comido, paseado ni lo han acariciado.")

#Los perros tienen diferentes estados de animo porque no todos han cumplido los 3 metodos de comer, pasear y ser acariciado.
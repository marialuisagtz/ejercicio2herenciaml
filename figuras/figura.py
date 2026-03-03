class Figura (object):
    def __init__(self):
        self.nombre= ""
        self.color= ""
        
    def leerDatos(self):
        self.nombre= input("Ingresa el nombre de la figura: ")
        self.color= input("Ingresa el color de ola figura: ")
        
    def mostrarDatos(self):
        print("Nombre: ", self.nombre)
        print("Color: ", self.color)
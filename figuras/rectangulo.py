from figuras.figura import Figura
class Rectangulo(Figura):
    def __init__(self):
        self.base= 0
        self.altura= 0
        self.area= 0
        
    def leerDatos(self):
        self.base= int(input("Ingresa la medida de la base del rectangulo"))
        self.altura= int(input("Dame la altura"))
        
    def calcularAreaRectangulo(self):
        self.area= self.base * self.altura
        
    def mostrarAreaRectangulo(self):
        print("Area: ", self.area)
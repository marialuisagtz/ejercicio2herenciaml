from figuras.circulo import Circulo
from figuras.triangulo import Triangulo
from figuras.figura import Figura
from figuras.rectangulo import Rectangulo

def main():
    
    fig=Figura() 
    fig.leerDatos()
    fig.mostrarDatos()
    
    cir= Circulo()
    cir.leerDatos()
    cir.calcularAreaCirculo()
    cir.mostrarAreaCirculo() 
   
    
    tri= Triangulo()
    tri.leerDatos() 
    tri.calcularAreaTriangulo() 
    tri.mostrarAreaTriangulo() 
    
    rec= Rectangulo()
    rec.leerDatos()
    rec.calcularAreaRectangulo()
    rec.mostrarAreaRectangulo()
    
    
if __name__ =="__main__":
    main()
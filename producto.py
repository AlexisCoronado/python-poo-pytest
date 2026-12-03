
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio
#Propiedad para controlar como se consulta y modifica el atributo precio. Por eso es _precio
    @property
    def precio(self):
        return self._precio
#setter nos permite modificar una propiedad, nos ayuda a validar y proteger el estado del objeto
    @precio.setter
    def precio(self, nuevo_precio):
        if isinstance(nuevo_precio, (int, float)):
            if nuevo_precio >= 0:
                self._precio = nuevo_precio
            else:
                raise ValueError("El precio no puede ser negativo")
        else:
            
             raise TypeError("El precio tiene que ser un numero")    
                
        
    def mostrar_informacion(self):
        print(f"Producto: {self.nombre}")
        print(self.precio)

    def aplicar_descuento(self, porcentaje):
        if 0 <= porcentaje <= 100 :
            self.precio = self.precio - ((self.precio * porcentaje)/100)
        else:
            print("No es valido ese porcentaje. Debe de ser un numero del 0 al 100")
    def actualizar_precio(self, nuevo_precio):
            self.precio = nuevo_precio

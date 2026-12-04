
#archivo de prueba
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
if __name__ == "__main__":
    try:
        producto0 = Producto("Teclado", 450)  
    except ValueError as error:
        print(error)
    except TypeError as error:
        print(error)

    try:
        producto1 = Producto("Mouse", -100)
    except ValueError as error:
        print(error)
    except TypeError as error:
        print(error)

    try:
        producto0 = Producto("Teclado", "Hola")  
    except ValueError as error:
        print(error)
    except TypeError as error:
        print(error)

    try:
        producto1 = Producto("Mouse", None)
    except ValueError as error:
        print(error)
    except TypeError as error:
        print(error)


    producto0.precio = 600
    print(producto0.precio)
    producto0.precio = -100
    print(producto0.precio)
    producto0.aplicar_descuento(20)
    print(producto0.precio)
    producto0.aplicar_descuento(150)
    print(producto0.precio)
    producto0.precio = 0
    print(producto0.precio)


'''





#Una clase llamada producto
class Producto:
    #una funcion que inicializa o constructora, segun recuerdo de mis clases
    def __init__(self, nombre, precio):
        #self. son los atributos que van a almacenar la informacion de los objetos que se creen
        self.nombre = nombre#self es la instancia actual self.nombre almacena el parametro nombre 
        self.precio = precio
    def mostrar_informacion(self):
        #Metodo con cadenas formateadas
        print(f"Producto: {self.nombre}")
        print(f"Precio: {self.precio}")

    def aplicar_descuento(self, porcentaje):
        if porcentaje > 0 and porcentaje < 100 :
            self.precio = self.precio - ((self.precio * porcentaje)/100)
        else:
            print("No es valido ese porcentaje. Debe de ser un numero entero del 1 al 99")
        


Los nombres en mayusculas suelen reservarse para clases
Es una mejor practica poner en minusculas la de los objetos
#Los objetos que se crean y almnacenan la informacion
producto0 = Producto("Teclado", 450)
producto1 = Producto("Mouse", 250)


producto0.mostrar_informacion()
producto1.mostrar_informacion()
producto0.aplicar_descuento(150)
producto0.mostrar_informacion()
'''
'''
Metodos de instancia
es una funcion definida dentro de una clase que se puede trabajar con atributos del objeto

'''


'''
print("Producto: ",producto0.nombre)
print("Precio: ", producto0.precio)
print()
print("Producto: ",producto1.nombre)
print("Precio: ", producto1.precio)
'''
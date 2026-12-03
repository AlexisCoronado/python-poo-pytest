from producto import Producto
import pytest

@pytest.mark.parametrize(
    "precio_invalido",
    [
        ("Hola"),
        (None),
        ([100])
    ]
)
def test_error_tipo_invalido(precio_invalido):
    with pytest.raises(TypeError):
        Producto("Monitor", precio_invalido)

def test_precio_inicial(): 
    producto0 = Producto("Monitor", 450) 

    assert producto0.precio == 450

def test_precio_negativo():
    with pytest.raises(ValueError):
        Producto("Teclado", -100)

@pytest.mark.parametrize(
    "porcentaje, precio_esperado",
    [
        (0,450),
        (20, 360),
        (50, 225),
        (100, 0)
    ]
)
def test_aplicar_descuento(porcentaje, precio_esperado):
    producto = Producto("VRam", 450)
    producto.aplicar_descuento(porcentaje)
    assert  producto.precio == pytest.approx(precio_esperado)
@pytest.mark.parametrize(
    "porcentaje, precio_esperado",
    [
        (-10, 450),
        (150, 450),

    ]
)
def test_aplicar_descuento_invalido(porcentaje, precio_esperado):
    producto = Producto("Vram", 450)
    producto.aplicar_descuento(porcentaje)
    assert producto.precio == precio_esperado

@pytest.mark.parametrize(
    "nuevo_precio",
    [
        600, 100, 0
    ]
)
def test_actualizar_precio(nuevo_precio):
    producto = Producto("Fuente", 450)
    producto.actualizar_precio(nuevo_precio)
    assert producto.precio == nuevo_precio
@pytest.mark.parametrize(
        "nuevo_precio",
        [
            -100, -450
        ]
)
def test_actualizar_precio_negativo(nuevo_precio):
    producto = Producto("Estado_solido", 450)
    with pytest.raises(ValueError):
        producto.actualizar_precio(nuevo_precio)
    
    assert  producto.precio == 450
    
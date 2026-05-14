import pytest
from carrito.models import Carrito, Producto, Cupon


def test_descuento_porcentual():
    carrito = Carrito()
    carrito.agregar_producto(Producto("TV", 100_000, 1))
    cupon = Cupon(tipo="porcentaje", valor=15)
    assert carrito.total_con_descuento(cupon) == 85_000


def test_descuento_fijo():
    carrito = Carrito()
    carrito.agregar_producto(Producto("TV", 100_000, 1))
    cupon = Cupon(tipo="fijo", valor=10_000)
    assert carrito.total_con_descuento(cupon) == 90_000


def test_descuento_no_negativo():
    carrito = Carrito()
    carrito.agregar_producto(Producto("Libro", 5_000, 1))
    cupon = Cupon(tipo="fijo", valor=20_000)
    assert carrito.total_con_descuento(cupon) == 0


def test_cupon_tipo_invalido():
    carrito = Carrito()
    carrito.agregar_producto(Producto("Libro", 5_000, 1))
    cupon = Cupon(tipo="gratis", valor=0)
    with pytest.raises(ValueError):
        carrito.total_con_descuento(cupon)

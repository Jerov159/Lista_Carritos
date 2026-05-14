import pytest
from carrito.models import Carrito, Producto


def test_total_carrito_vacio():
    carrito = Carrito()
    assert carrito.total() == 0


def test_total_un_producto():
    carrito = Carrito()
    carrito.agregar_producto(Producto("Camisa", 1000, 3))
    assert carrito.total() == 3000


def test_total_multiples_productos():
    carrito = Carrito()
    carrito.agregar_producto(Producto("Camisa", 1000, 2))
    carrito.agregar_producto(Producto("Pantalon", 2500, 1))
    assert carrito.total() == 4500

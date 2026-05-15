import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from carrito.models import Carrito, Producto

scenarios("../rf3_total_carrito.feature")


@pytest.fixture
def carrito():
    return Carrito()


@given("que tengo un carrito de compras vacío", target_fixture="carrito")
def carrito_vacio():
    return Carrito()


@when(parsers.parse('agrego el producto "{nombre}" con precio {precio:d} y cantidad {cantidad:d}'))
def agregar_producto(carrito, nombre, precio, cantidad):
    carrito.agregar_producto(Producto(nombre, precio, cantidad))


@when("consulto el total del carrito")
def consultar_total(carrito):
    pass


@then(parsers.parse("el total debe ser {total_esperado:d}"))
def verificar_total(carrito, total_esperado):
    assert carrito.total() == total_esperado

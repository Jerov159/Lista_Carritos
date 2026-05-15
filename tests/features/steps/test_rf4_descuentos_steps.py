import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from carrito.models import Carrito, Producto, Cupon

scenarios("../rf4_descuentos.feature")


@pytest.fixture
def contexto():
    return {"carrito": Carrito(), "error": None, "total_con_descuento": None}


@given("que tengo un carrito de compras vacío", target_fixture="contexto")
def carrito_vacio():
    return {"carrito": Carrito(), "error": None, "total_con_descuento": None}


@given(parsers.parse('que agrego el producto "{nombre}" con precio {precio:d} y cantidad {cantidad:d}'))
def agregar_producto_antecedente(contexto, nombre, precio, cantidad):
    contexto["carrito"].agregar_producto(Producto(nombre, precio, cantidad))


@when(parsers.parse('aplico un cupón de tipo "{tipo}" con valor {valor:d}'))
def aplicar_cupon(contexto, tipo, valor):
    cupon = Cupon(tipo=tipo, valor=valor)
    try:
        contexto["total_con_descuento"] = contexto["carrito"].total_con_descuento(cupon)
    except ValueError as e:
        contexto["error"] = e


@then(parsers.parse("el total con descuento debe ser {total_esperado:d}"))
def verificar_total_con_descuento(contexto, total_esperado):
    assert contexto["total_con_descuento"] == total_esperado


@then("se debe lanzar un error de tipo ValueError")
def verificar_error_valor(contexto):
    assert isinstance(contexto["error"], ValueError)

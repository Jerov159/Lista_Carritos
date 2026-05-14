# carrito/models.py
from dataclasses import dataclass
from enum import Enum


class Producto:
    def __init__(self, nombre: str, precio: float, cantidad: int):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    @property
    def subtotal(self) -> float:
        return self.precio * self.cantidad


class TipoCupon(Enum):
    PORCENTAJE = "porcentaje"
    FIJO = "fijo"


@dataclass
class Cupon:
    tipo: str
    valor: float

    def aplicar(self, base: float) -> float:
        try:
            tipo = TipoCupon(self.tipo)
        except ValueError:
            raise ValueError(f"Tipo de cupón desconocido: '{self.tipo}'")
        if tipo == TipoCupon.PORCENTAJE:
            return base * (self.valor / 100)
        return self.valor


class Carrito:
    def __init__(self):
        self.productos: list[Producto] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.productos.append(producto)

    def total(self) -> float:
        return sum(p.subtotal for p in self.productos)

    def total_con_descuento(self, cupon: Cupon) -> float:
        return max(0.0, self.total() - cupon.aplicar(self.total()))

# Carrito de Compras — TDD con PyTest

Implementación de un sistema de carrito de compras en Python usando el ciclo **Red → Green → Refactor** de TDD.

---

## Entorno

| Herramienta | Versión |
|---|---|
| Python | 3.14.4 |
| pytest | 9.0.3 |
| OS | Windows 10 |

Instalación de dependencias:

```bash
pip install pytest
```

Ejecutar todos los tests:

```bash
python -m pytest -v
```

---

## Estructura del proyecto

```
Calcular_V2/
├── carrito/
│   ├── __init__.py
│   └── models.py          # Producto, TipoCupon, Cupon, Carrito
├── tests/
│   ├── __init__.py
│   ├── test_rf3_total.py
│   └── test_rf4_descuento.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Base del proyecto — RF1 (implementado por el profesor)

Clases `Producto` y `Carrito` con el método `agregar_producto`:

```python
class Producto:
    def __init__(self, nombre: str, precio: float, cantidad: int):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

class Carrito:
    def __init__(self):
        self.productos: list[Producto] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.productos.append(producto)
```

---

## RF3 — Calcular el total del carrito

### Fase RED — los tests fallan

**Archivo:** `tests/test_rf3_total.py`

```python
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
```

**Comando:** `python -m pytest tests/test_rf3_total.py -v`

**Output:**

```
============================= test session starts =============================
platform win32 -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0
collected 3 items

tests/test_rf3_total.py::test_total_carrito_vacio FAILED                 [ 33%]
tests/test_rf3_total.py::test_total_un_producto FAILED                   [ 66%]
tests/test_rf3_total.py::test_total_multiples_productos FAILED           [100%]

================================== FAILURES ===================================
__________________________ test_total_carrito_vacio ___________________________

    def test_total_carrito_vacio():
        carrito = Carrito()
>       assert carrito.total() == 0
               ^^^^^^^^^^^^^
E       AttributeError: 'Carrito' object has no attribute 'total'

tests\test_rf3_total.py:7: AttributeError
___________________________ test_total_un_producto ____________________________

    def test_total_un_producto():
        carrito = Carrito()
        carrito.agregar_producto(Producto("Camisa", 1000, 3))
>       assert carrito.total() == 3000
               ^^^^^^^^^^^^^
E       AttributeError: 'Carrito' object has no attribute 'total'

tests\test_rf3_total.py:13: AttributeError
_______________________ test_total_multiples_productos ________________________

    def test_total_multiples_productos():
        carrito = Carrito()
        carrito.agregar_producto(Producto("Camisa", 1000, 2))
        carrito.agregar_producto(Producto("Pantalon", 2500, 1))
>       assert carrito.total() == 4500
               ^^^^^^^^^^^^^
E       AttributeError: 'Carrito' object has no attribute 'total'

tests\test_rf3_total.py:20: AttributeError
=========================== short test summary info ===========================
FAILED tests/test_rf3_total.py::test_total_carrito_vacio
FAILED tests/test_rf3_total.py::test_total_un_producto
FAILED tests/test_rf3_total.py::test_total_multiples_productos
============================== 3 failed in 0.09s ==============================
```

---

### Fase GREEN — implementación mínima

Se agrega el método `total()` a `Carrito` con el código mínimo necesario:

```python
def total(self) -> float:
    return sum(p.precio * p.cantidad for p in self.productos)
```

**Comando:** `python -m pytest tests/test_rf3_total.py -v`

**Output:**

```
============================= test session starts =============================
platform win32 -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0
collected 3 items

tests/test_rf3_total.py::test_total_carrito_vacio PASSED                 [ 33%]
tests/test_rf3_total.py::test_total_un_producto PASSED                   [ 66%]
tests/test_rf3_total.py::test_total_multiples_productos PASSED           [100%]

============================== 3 passed in 0.02s ==============================
```

---

### Fase REFACTOR — separación de responsabilidades

La multiplicación `precio × cantidad` pertenece a `Producto`, no a `Carrito`.
Se extrae como `@property subtotal` y `total()` delega en ella:

```python
# En Producto:
@property
def subtotal(self) -> float:
    return self.precio * self.cantidad

# En Carrito:
def total(self) -> float:
    return sum(p.subtotal for p in self.productos)
```

**Comando:** `python -m pytest tests/test_rf3_total.py -v`

**Output:**

```
============================= test session starts =============================
platform win32 -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0
collected 3 items

tests/test_rf3_total.py::test_total_carrito_vacio PASSED                 [ 33%]
tests/test_rf3_total.py::test_total_un_producto PASSED                   [ 66%]
tests/test_rf3_total.py::test_total_multiples_productos PASSED           [100%]

============================== 3 passed in 0.01s ==============================
```

---

## RF4 — Aplicar descuentos por cupón

### Fase RED — los tests fallan

**Archivo:** `tests/test_rf4_descuento.py`

```python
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
```

**Comando:** `python -m pytest tests/test_rf4_descuento.py -v`

**Output:**

```
============================= test session starts =============================
platform win32 -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0
collected 0 items / 1 error

=================================== ERRORS ====================================
________________ ERROR collecting tests/test_rf4_descuento.py _________________
ImportError while importing test module 'tests\test_rf4_descuento.py'.
tests\test_rf4_descuento.py:2: in <module>
    from carrito.models import Carrito, Producto, Cupon
E   ImportError: cannot import name 'Cupon' from 'carrito.models'
=========================== short test summary info ===========================
ERROR tests/test_rf4_descuento.py
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
============================== 1 error in 0.13s ==============================
```

---

### Fase GREEN — implementación mínima

Se agrega la clase `Cupon` y el método `total_con_descuento()` a `Carrito`:

```python
class Cupon:
    def __init__(self, tipo: str, valor: float):
        self.tipo = tipo
        self.valor = valor

# En Carrito:
def total_con_descuento(self, cupon: "Cupon") -> float:
    base = self.total()
    if cupon.tipo == "porcentaje":
        descuento = base * (cupon.valor / 100)
    elif cupon.tipo == "fijo":
        descuento = cupon.valor
    else:
        raise ValueError(f"Tipo de cupón desconocido: {cupon.tipo}")
    return max(0.0, base - descuento)
```

**Comando:** `python -m pytest tests/test_rf4_descuento.py -v`

**Output:**

```
============================= test session starts =============================
platform win32 -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0
collected 4 items

tests/test_rf4_descuento.py::test_descuento_porcentual PASSED            [ 25%]
tests/test_rf4_descuento.py::test_descuento_fijo PASSED                  [ 50%]
tests/test_rf4_descuento.py::test_descuento_no_negativo PASSED           [ 75%]
tests/test_rf4_descuento.py::test_cupon_tipo_invalido PASSED             [100%]

============================== 4 passed in 0.02s ==============================
```

---

### Fase REFACTOR — `@dataclass` + `TipoCupon` enum + método `aplicar()`

Se eliminan los strings mágicos con un `Enum`. La lógica del descuento se encapsula
en `Cupon.aplicar()` (principio de responsabilidad única). `total_con_descuento`
queda en una sola línea:

```python
from dataclasses import dataclass
from enum import Enum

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

# En Carrito:
def total_con_descuento(self, cupon: Cupon) -> float:
    return max(0.0, self.total() - cupon.aplicar(self.total()))
```

**Comando:** `python -m pytest tests/test_rf4_descuento.py -v`

**Output:**

```
============================= test session starts =============================
platform win32 -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0
collected 4 items

tests/test_rf4_descuento.py::test_descuento_porcentual PASSED            [ 25%]
tests/test_rf4_descuento.py::test_descuento_fijo PASSED                  [ 50%]
tests/test_rf4_descuento.py::test_descuento_no_negativo PASSED           [ 75%]
tests/test_rf4_descuento.py::test_cupon_tipo_invalido PASSED             [100%]

============================== 4 passed in 0.01s ==============================
```

---

## Verificación final — todos los tests

**Comando:** `python -m pytest -v`

**Output:**

```
============================= test session starts =============================
platform win32 -- Python 3.14.4, pytest-9.0.3, pluggy-1.6.0
collected 7 items

tests/test_rf3_total.py::test_total_carrito_vacio PASSED                 [ 14%]
tests/test_rf3_total.py::test_total_un_producto PASSED                   [ 28%]
tests/test_rf3_total.py::test_total_multiples_productos PASSED           [ 42%]
tests/test_rf4_descuento.py::test_descuento_porcentual PASSED            [ 57%]
tests/test_rf4_descuento.py::test_descuento_fijo PASSED                  [ 71%]
tests/test_rf4_descuento.py::test_descuento_no_negativo PASSED           [ 85%]
tests/test_rf4_descuento.py::test_cupon_tipo_invalido PASSED             [100%]

============================== 7 passed in 0.01s ==============================
```

---

## Resumen de tests

| Test | RF | Qué valida |
|---|---|---|
| `test_total_carrito_vacio` | RF3 | Carrito sin productos retorna total 0 |
| `test_total_un_producto` | RF3 | precio × cantidad de un único producto |
| `test_total_multiples_productos` | RF3 | Suma correcta de varios productos |
| `test_descuento_porcentual` | RF4 | Cupón 15% sobre $100.000 → $85.000 |
| `test_descuento_fijo` | RF4 | Cupón fijo $10.000 sobre $100.000 → $90.000 |
| `test_descuento_no_negativo` | RF4 | Cupón mayor al total → resultado es $0 |
| `test_cupon_tipo_invalido` | RF4 | Tipo desconocido lanza `ValueError` |

## Mejoras introducidas en Refactor

| RF | Cambio | Motivo |
|---|---|---|
| RF3 | `precio × cantidad` → `@property subtotal` en `Producto` | Cada clase calcula su propia responsabilidad |
| RF4 | Clase simple → `@dataclass Cupon` | Menos código repetitivo, igualdad por valor automática |
| RF4 | Strings `"porcentaje"/"fijo"` → `TipoCupon(Enum)` | Elimina strings mágicos, errores detectables en tiempo de desarrollo |
| RF4 | Lógica `if/elif` en `Carrito` → método `aplicar()` en `Cupon` | Principio de responsabilidad única |

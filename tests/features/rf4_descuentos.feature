Feature: Aplicar descuentos al total del carrito
  Como cliente de la tienda
  Quiero poder usar cupones de descuento
  Para obtener un precio final reducido en mi compra

  Background:
    Given que tengo un carrito de compras vacío

  Scenario: Aplicar cupón de descuento porcentual
    Given que agrego el producto "TV" con precio 100000 y cantidad 1
    When aplico un cupón de tipo "porcentaje" con valor 15
    Then el total con descuento debe ser 85000

  Scenario: Aplicar cupón de descuento fijo
    Given que agrego el producto "TV" con precio 100000 y cantidad 1
    When aplico un cupón de tipo "fijo" con valor 10000
    Then el total con descuento debe ser 90000

  Scenario: El descuento no puede dejar el total en negativo
    Given que agrego el producto "Libro" con precio 5000 y cantidad 1
    When aplico un cupón de tipo "fijo" con valor 20000
    Then el total con descuento debe ser 0

  Scenario: Cupón con tipo inválido lanza un error
    Given que agrego el producto "Libro" con precio 5000 y cantidad 1
    When aplico un cupón de tipo "gratis" con valor 0
    Then se debe lanzar un error de tipo ValueError

  Scenario Outline: Aplicar varios cupones porcentuales
    Given que agrego el producto "<nombre>" con precio <precio> y cantidad 1
    When aplico un cupón de tipo "porcentaje" con valor <descuento>
    Then el total con descuento debe ser <total_esperado>

    Examples:
      | nombre     | precio  | descuento | total_esperado |
      | Televisor  | 200000  | 10        | 180000         |
      | Computador | 1500000 | 20        | 1200000        |
      | Audífonos  | 80000   | 50        | 40000          |

Feature: Calcular el total del carrito de compras
  Como cliente de la tienda
  Quiero que el carrito calcule el total de mis productos
  Para saber cuánto debo pagar antes de confirmar mi pedido

  Scenario: Carrito vacío tiene total cero
    Given que tengo un carrito de compras vacío
    When consulto el total del carrito
    Then el total debe ser 0

  Scenario: Carrito con un solo producto
    Given que tengo un carrito de compras vacío
    When agrego el producto "Camisa" con precio 1000 y cantidad 3
    And consulto el total del carrito
    Then el total debe ser 3000

  Scenario: Carrito con múltiples productos
    Given que tengo un carrito de compras vacío
    When agrego el producto "Camisa" con precio 1000 y cantidad 2
    And agrego el producto "Pantalon" con precio 2500 y cantidad 1
    And consulto el total del carrito
    Then el total debe ser 4500

  Scenario Outline: Calcular total con distintas combinaciones de productos
    Given que tengo un carrito de compras vacío
    When agrego el producto "<nombre>" con precio <precio> y cantidad <cantidad>
    And consulto el total del carrito
    Then el total debe ser <total_esperado>

    Examples:
      | nombre   | precio | cantidad | total_esperado |
      | Zapatos  | 50000  | 1        | 50000          |
      | Medias   | 3000   | 4        | 12000          |
      | Sombrero | 15000  | 2        | 30000          |

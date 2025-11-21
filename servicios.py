from typing import List, Dict, Optional

# ---------------------------------------------------------
# Módulo con la lógica de negocio del inventario:
#   - agregar productos
#   - mostrar inventario
#   - buscar, actualizar y eliminar
#   - calcular estadísticas
# ---------------------------------------------------------

Producto = Dict[str, object]


def add_products(inventory: List[Producto], name: str, price: float, quantity: int) -> None:
    """
    Agrega un nuevo producto al inventario.
    """
    product = {
        "name": name,
        "price": price,
        "quantity": quantity,
    }
    inventory.append(product)


def show_inventory(inventory: List[Producto]) -> None:
    """
    Muestra todos los productos del inventario en consola.
    """
    if not inventory:
        print("Inventario vacío.")
        return  # termina la función si no hay nada

    print("\n---- Inventario ----")
    for product in inventory:
        # Imprimimos de forma más legible
        print(
            f"Nombre: {product['name']}, "
            f"Precio: {product['price']}, "
            f"Cantidad: {product['quantity']}"
        )


def search_product(inventory: List[Producto], name: str) -> Optional[Producto]:
    """
    Busca un producto por nombre exacto.
    Devuelve el producto si lo encuentra, o None si no existe.
    """
    for product in inventory:
        if product["name"] == name:
            return product  # si se encuentra, lo devolvemos

    return None  # si no se encuentra


def update_product(
    inventory: List[Producto],
    name: str,
    new_price: float | None = None,
    new_quantity: int | None = None
) -> bool:
    """
    Actualiza el precio y/o la cantidad de un producto existente.

    Devuelve True si se actualizó, False si no se encontró.
    """
    product = search_product(inventory, name)

    if product is None:
        # Si product es None, significa que no se encontró el producto
        return False

    # Solo actualizamos los campos que no vengan como None
    if new_price is not None:
        product["price"] = new_price

    if new_quantity is not None:
        product["quantity"] = new_quantity

    return True


def delete_product(inventory: List[Producto], name: str) -> bool:
    """
    Elimina un producto del inventario por su nombre.

    Devuelve True si se eliminó, False si no se encontró.
    """
    product = search_product(inventory, name)

    if product is None:
        return False

    inventory.remove(product)
    return True


def calculate_statistics(inventory: List[Producto]) -> Optional[Dict[str, object]]:
    """
    Calcula estadísticas básicas del inventario.

    Devuelve un diccionario con:
      - total_units: unidades totales (suma de quantities)
      - total_value: valor total (sum(price * quantity))
      - expensive_product: producto más caro
      - product_stock: producto con más unidades
    """
    if not inventory:
        return None

    # Cantidad total de unidades
    total_units = sum(product["quantity"] for product in inventory)

    # Valor total de todo el inventario (precio * cantidad)
    total_value = sum(
        product["price"] * product["quantity"] for product in inventory
    )

    # Producto más caro (por precio unitario)
    expensive_product = max(inventory, key=lambda product: product["price"])

    # Producto con más unidades en stock
    product_stock = max(inventory, key=lambda product: product["quantity"])

    return {
        "total_units": total_units,
        "total_value": total_value,
        "expensive_product": expensive_product,
        "product_stock": product_stock,
    }

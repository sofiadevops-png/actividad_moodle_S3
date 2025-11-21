from servicios import (
    add_products,
    show_inventory,
    search_product,
    update_product,
    delete_product,
    calculate_statistics,
)
from archivo import guardar_csv, cargar_csv


# ---------------------------------------------------------
# Función para mostrar el menú (solo imprime texto)
# ---------------------------------------------------------
def mostrar_menu() -> None:
    print("\n-------- Menú inventario --------")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Estadísticas")
    print("7. Guardar CSV (descargar)")
    print("8. Cargar CSV (subir como base de datos)")
    print("9. Salir")
    print("---------------------------------")


def main():
    # Inventario en memoria (lista de diccionarios)
    inventory = []

    # Archivo CSV por defecto donde se guardarán los cambios automáticamente
    default_csv_path = "inventario.csv"

    # Intentamos cargar el CSV por defecto al inicio (si existe)
    productos, errores = cargar_csv(default_csv_path)
    if productos is not None:
        inventory = productos
        if errores > 0:
            print(f"⚠️ Se cargó el archivo por defecto, con {errores} filas con errores.")
    else:
        print("No se cargó ningún inventario inicial, empezamos con lista vacía.")

    # Bucle principal del programa
    while True:
        mostrar_menu()
        option = input("Ingresa la opción que deseas: ").strip()

        if option == "1":
            # -------------------------
            # Agregar producto
            # -------------------------
            print("\n---- Agregar producto ----")
            name = input("Nombre del producto: ").strip()

            try:
                price = float(input("Precio del producto: "))
                quantity = int(input("Cantidad: "))

                if price < 0 or quantity < 0:
                    print("❌ Debes ingresar valores mayores o iguales a 0.")
                    continue

                # Agregamos al inventario en memoria
                add_products(inventory, name, price, quantity)

                # Guardamos automáticamente en el CSV por defecto
                guardar_csv(inventory, default_csv_path)
                print("✅ Producto agregado con éxito.")

            except ValueError:
                print("❌ Error: precio o cantidad inválidos. Intenta de nuevo.")

        elif option == "2":
            # -------------------------
            # Mostrar inventario
            # -------------------------
            print("\n---- Mostrar inventario ----")
            show_inventory(inventory)

        elif option == "3":
            # -------------------------
            # Buscar producto
            # -------------------------
            print("\n---- Buscar producto ----")
            name = input("Nombre del producto a buscar: ").strip()
            product = search_product(inventory, name)

            if product is None:
                print("❌ Producto no encontrado.")
            else:
                print(
                    f"Producto encontrado -> "
                    f"Nombre: {product['name']}, "
                    f"Precio: {product['price']}, "
                    f"Cantidad: {product['quantity']}"
                )

        elif option == "4":
            # -------------------------
            # Actualizar producto
            # -------------------------
            print("\n---- Actualizar producto ----")
            name = input("Nombre del producto a actualizar: ").strip()

            if search_product(inventory, name) is None:
                print("❌ Producto no encontrado.")
                continue

            # Pedimos datos nuevos, pero permitimos dejar en blanco
            nuevo_precio_str = input("Nuevo precio (deja vacío para no cambiar): ").strip()
            nueva_cantidad_str = input("Nueva cantidad (deja vacío para no cambiar): ").strip()

            new_price = None
            new_quantity = None

            try:
                if nuevo_precio_str != "":
                    new_price = float(nuevo_precio_str)
                    if new_price < 0:
                        print("❌ El precio no puede ser negativo.")
                        continue

                if nueva_cantidad_str != "":
                    new_quantity = int(nueva_cantidad_str)
                    if new_quantity < 0:
                        print("❌ La cantidad no puede ser negativa.")
                        continue

            except ValueError:
                print("❌ Error en los datos ingresados.")
                continue

            actualizado = update_product(inventory, name, new_price, new_quantity)
            if actualizado:
                guardar_csv(inventory, default_csv_path)
                print("✅ Producto actualizado y guardado en el CSV.")
            else:
                print("❌ No se pudo actualizar el producto.")

        elif option == "5":
            # -------------------------
            # Eliminar producto
            # -------------------------
            print("\n---- Eliminar producto ----")
            name = input("Nombre del producto a eliminar: ").strip()
            eliminado = delete_product(inventory, name)

            if eliminado:
                guardar_csv(inventory, default_csv_path)
                print("✅ Producto eliminado y cambios guardados en el CSV.")
            else:
                print("❌ Producto no encontrado. No se eliminó nada.")

        elif option == "6":
            # -------------------------
            # Estadísticas
            # -------------------------
            print("\n---- Estadísticas ----")
            stats = calculate_statistics(inventory)

            if stats is None:
                print("No hay productos en el inventario para calcular estadísticas.")
            else:
                print(f"Unidades totales: {stats['total_units']}")
                print(f"Valor total del inventario: {stats['total_value']}")
                print(
                    f"Producto más caro: {stats['expensive_product']['name']} "
                    f"(precio: {stats['expensive_product']['price']})"
                )
                print(
                    f"Producto con más stock: {stats['product_stock']['name']} "
                    f"(cantidad: {stats['product_stock']['quantity']})"
                )

        elif option == "7":
            # -------------------------
            # Guardar CSV (descargar)
            # -------------------------
            print("\n---- Guardar CSV (descargar) ----")
            path = input(
                f"Ingrese la ruta/nombre del archivo (Enter para usar '{default_csv_path}'): "
            ).strip()

            if path == "":
                path = default_csv_path

            guardar_csv(inventory, path)

        elif option == "8":
            # -------------------------
            # Cargar CSV (subir base)
            # -------------------------
            print("\n---- Cargar CSV (subir base de datos) ----")
            path = input("Ingrese la ruta/nombre del CSV a cargar: ").strip()

            if path == "":
                print("❌ Debes ingresar un nombre de archivo.")
                continue

            productos, errores = cargar_csv(path)
            if productos is not None:
                inventory = productos  # reemplazamos la base de datos en memoria
                default_csv_path = path  # a partir de ahora, auto-guardamos en este archivo
                print("✅ Base de datos reemplazada por el CSV cargado.")
                if errores > 0:
                    print(f"⚠️ Ojo: hubo {errores} filas con errores en el archivo.")
            else:
                print("❌ No se pudo cargar el archivo CSV.")

        elif option == "9":
            # -------------------------
            # Salir
            # -------------------------
            print("Saliendo del programa... 👋")
            break

        else:
            print("❌ Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()

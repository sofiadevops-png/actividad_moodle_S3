import csv
from typing import List, Dict, Tuple

# ---------------------------------------------------------
# Módulo para manejar la lectura y escritura de archivos CSV
# ---------------------------------------------------------


def guardar_csv(
    inventory: List[Dict[str, object]],
    path: str = "inventario.csv",
    include_header: bool = True,
) -> None:
    """
    Guarda el inventario (lista de diccionarios) en un archivo CSV.

    :param inventory: lista de productos, cada producto es un dict con
                      las claves: "name", "price", "quantity".
    :param path: ruta o nombre del archivo CSV de salida.
    :param include_header: si es True, escribe la fila de encabezados.
    """

    # Si la lista está vacía, no tiene sentido escribir solo encabezados
    if not inventory:
        print("No se puede guardar, el inventario está vacío.")
        return

    try:
        # encoding (bien escrito) para evitar problemas con tildes
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Encabezados
            if include_header:
                writer.writerow(["name", "price", "quantity"])

            # Escribimos cada producto como una fila
            for product in inventory:
                # Cada fila es UNA lista con sus tres valores
                writer.writerow([
                    product["name"],
                    product["price"],
                    product["quantity"]
                ])

        print(f"✅ Inventario guardado en: {path}")

    except PermissionError:
        print("❌ No tienes permiso para escribir en este archivo.")
    except Exception as e:
        print(f"❌ Error al guardar CSV: {e}")


def cargar_csv(path: str) -> Tuple[list | None, int]:
    """
    Carga un archivo CSV y devuelve:
      - una lista de productos (dict)
      - la cantidad de filas con errores

    :param path: ruta o nombre del archivo CSV a leer
    :return: (productos_cargados, errores)
             productos_cargados puede ser None si hubo error grave.
    """

    productos_cargados = []
    errores = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            reader = csv.reader(file)

            # Leemos la primera fila (encabezado)
            encabezado = next(reader, None)

            # Validamos que tenga exactamente las columnas que esperamos
            if encabezado != ["name", "price", "quantity"]:
                print("❌ El encabezado no es válido. Se esperaba: ['name', 'price', 'quantity']")
                return None, 0

            # Recorremos el resto de las filas
            for fila in reader:
                # Deben venir exactamente 3 columnas por fila
                if len(fila) != 3:
                    errores += 1
                    continue

                name, price_str, quantity_str = fila

                try:
                    price = float(price_str)
                    quantity = int(quantity_str)

                    if price < 0 or quantity < 0:
                        # Forzamos un ValueError para ir al except
                        raise ValueError

                except ValueError:
                    # Cualquier problema de conversión o valores negativos
                    errores += 1
                    continue

                # Si todo salió bien, agregamos al listado
                productos_cargados.append({
                    "name": name,
                    "price": price,
                    "quantity": quantity
                })

        print(f"✅ {len(productos_cargados)} productos cargados desde '{path}'. Filas con errores: {errores}")
        return productos_cargados, errores

    except FileNotFoundError:
        print(f"❌ Archivo no encontrado: {path}")
        return None, 0

    except UnicodeError:
        print("❌ El archivo tiene otro formato de codificación (no UTF-8).")
        return None, 0

    except Exception as e:
        print(f"❌ Error al cargar CSV: {e}")
        return None, 0

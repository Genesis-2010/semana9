from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


# Tupla: opciones fijas del menú
OPCIONES_MENU = (
    "Registrar producto",
    "Buscar producto",
    "Actualizar producto",
    "Eliminar producto",
    "Listar productos",
    "Registrar usuario",
    "Listar usuarios",
    "Mostrar categorías",
    "Salir"
)


def mostrar_menu():
    print("\n========================================")
    print("       SISTEMA DE RESTAURANTE")
    print("========================================")

    for numero, opcion in enumerate(OPCIONES_MENU, start=1):
        print(f"{numero}. {opcion}")

    print("========================================")


def registrar_producto(restaurante):
    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input("Código: ").strip()

    if restaurante.buscar_producto(codigo) is not None:
        print("Ya existe un producto con ese código.")
        return

    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()

    try:
        precio = float(input("Precio: "))

        if precio <= 0:
            print("El precio debe ser mayor que cero.")
            return

    except ValueError:
        print("El precio debe ser un número válido.")
        return

    producto = Producto(codigo, nombre, categoria, precio)

    if restaurante.registrar_producto(producto):
        print("Producto registrado correctamente.")
    else:
        print("No se pudo registrar el producto.")


def buscar_producto(restaurante):
    print("\n--- BUSCAR PRODUCTO ---")

    codigo = input("Ingrese el código: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto:
        print("\nProducto encontrado:")
        print(producto)
    else:
        print("Producto no encontrado.")


def actualizar_producto(restaurante):
    print("\n--- ACTUALIZAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    print("\nProducto actual:")
    print(producto)

    nombre = input("Nuevo nombre: ").strip()
    categoria = input("Nueva categoría: ").strip()

    try:
        precio = float(input("Nuevo precio: "))

        if precio <= 0:
            print("El precio debe ser mayor que cero.")
            return

    except ValueError:
        print("El precio debe ser un número válido.")
        return

    if restaurante.actualizar_producto(
        codigo,
        nombre,
        categoria,
        precio
    ):
        print("Producto actualizado correctamente.")
    else:
        print("No se pudo actualizar el producto.")


def eliminar_producto(restaurante):
    print("\n--- ELIMINAR PRODUCTO ---")

    codigo = input("Ingrese el código del producto: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    print(producto)

    confirmar = input(
        "¿Desea eliminar este producto? (s/n): "
    ).lower()

    if confirmar == "s":
        if restaurante.eliminar_producto(codigo):
            print("Producto eliminado correctamente.")
    else:
        print("Operación cancelada.")


def listar_productos(restaurante):
    print("\n--- LISTA DE PRODUCTOS ---")

    productos = restaurante.listar_productos()

    if not productos:
        print("No hay productos registrados.")
        return

    for producto in productos:
        print(producto)


def registrar_usuario(restaurante):
    print("\n--- REGISTRAR USUARIO ---")

    identificacion = input("Identificación: ").strip()

    if restaurante.buscar_usuario(identificacion) is not None:
        print("Ya existe un usuario con esa identificación.")
        return

    nombre = input("Nombre: ").strip()
    correo = input("Correo: ").strip()

    usuario = Usuario(
        identificacion,
        nombre,
        correo
    )

    if restaurante.registrar_usuario(usuario):
        print("Usuario registrado correctamente.")
    else:
        print("No se pudo registrar el usuario.")


def listar_usuarios(restaurante):
    print("\n--- LISTA DE USUARIOS ---")

    usuarios = restaurante.listar_usuarios()

    if not usuarios:
        print("No hay usuarios registrados.")
        return

    for usuario in usuarios:
        print(usuario)


def mostrar_categorias(restaurante):
    print("\n--- CATEGORÍAS ---")

    categorias = restaurante.obtener_categorias()

    if not categorias:
        print("No hay categorías registradas.")
        return

    for categoria in categorias:
        print(f"- {categoria}")


def ejecutar_programa():
    restaurante = Restaurante()

    # Diccionario: número de opción -> función
    opciones = {
        1: registrar_producto,
        2: buscar_producto,
        3: actualizar_producto,
        4: eliminar_producto,
        5: listar_productos,
        6: registrar_usuario,
        7: listar_usuarios,
        8: mostrar_categorias
    }

    while True:
        mostrar_menu()

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Ingrese un número válido.")
            continue

        if opcion == 9:
            print("\nGracias por utilizar el sistema.")
            break

        funcion = opciones.get(opcion)

        if funcion:
            funcion(restaurante)
        else:
            print("Opción no válida.")

        input("\nPresione ENTER para continuar...")


if __name__ == "__main__":
    ejecutar_programa()
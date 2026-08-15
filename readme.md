# restaurante_app

## Semana 9 - Estructuras de datos aplicadas al proyecto

### Nombre del estudiante

**Génesis Lineth Velastegui Reina**

---

## Descripción del sistema

`restaurante_app` es un sistema desarrollado en Python utilizando Programación Orientada a Objetos. El sistema permite administrar productos y usuarios de un restaurante mediante un menú interactivo ejecutado desde consola.

En esta Semana 9 se incorporan las principales estructuras de datos de Python: **listas, tuplas, diccionarios y conjuntos**. Cada estructura se utiliza para resolver una necesidad concreta dentro del sistema.

El proyecto mantiene una estructura modular dividida en **modelos**, **servicios** y `main.py`, permitiendo separar las clases que representan las entidades, la administración de las colecciones y la interacción con el usuario.

---

## Objetivo

El objetivo del proyecto es continuar desarrollando el sistema `restaurante_app` mediante la aplicación práctica de estructuras de datos y Programación Orientada a Objetos.

El sistema permite:

* Registrar productos.
* Buscar productos por código.
* Actualizar productos.
* Eliminar productos.
* Listar productos.
* Registrar usuarios.
* Listar usuarios.
* Mostrar categorías de productos sin duplicados.
* Evitar códigos de productos repetidos.
* Evitar identificaciones de usuarios repetidas.
* Utilizar listas, tuplas, diccionarios y conjuntos.

---

## Estructura del proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
├── main.py
└── README.md
```

---

## Responsabilidad de cada archivo

### `modelos/producto.py`

Contiene la clase `Producto`, que representa un producto del restaurante.

La clase maneja:

* Código.
* Nombre.
* Categoría.
* Precio.

También utiliza `@property` y `@setter` para controlar y validar los atributos de la clase.

El precio debe ser mayor que cero y los campos de texto no pueden estar vacíos.

Además, la clase utiliza el método `__str__()` para mostrar la información del producto.

---

### `modelos/usuario.py`

Contiene la clase `Usuario`, que representa a una persona registrada en el sistema.

La clase maneja:

* Identificación.
* Nombre.
* Correo.

También utiliza `@property` y `@setter` para validar los atributos y evitar valores vacíos.

El método `__str__()` permite mostrar la información del usuario de forma organizada.

---

### `servicios/restaurante.py`

Contiene la clase `Restaurante`, encargada de administrar las colecciones y operaciones principales del sistema.

Sus responsabilidades son:

* Administrar la lista de productos.
* Administrar la lista de usuarios.
* Registrar productos.
* Buscar productos.
* Actualizar productos.
* Eliminar productos.
* Listar productos.
* Registrar usuarios.
* Buscar usuarios.
* Listar usuarios.
* Obtener categorías únicas mediante un conjunto.

La administración de las colecciones se mantiene dentro de `Restaurante`, evitando que `main.py` modifique directamente las listas.

---

### `main.py`

Es el punto de entrada del programa y se encarga de la interacción con el usuario.

Sus responsabilidades son:

* Mostrar el menú.
* Solicitar información mediante `input()`.
* Crear objetos `Producto` y `Usuario`.
* Utilizar los métodos de `Restaurante`.
* Mostrar los resultados.
* Controlar las opciones seleccionadas.
* Manejar entradas incorrectas.

En este archivo también se utilizan una **tupla** y un **diccionario** como parte del funcionamiento del menú.

---

## Estructuras de datos utilizadas

### Lista - `list`

Las listas se utilizan en la clase `Restaurante` para almacenar las colecciones dinámicas de productos y usuarios.

```python
self.productos: list[Producto] = []
self.usuarios: list[Usuario] = []
```

La lista de productos permite almacenar todos los productos registrados.

La lista de usuarios permite almacenar todos los usuarios registrados.

Se utiliza una lista porque estas colecciones pueden aumentar o disminuir durante la ejecución del programa.

---

### Tupla - `tuple`

La tupla se utiliza en `main.py` para almacenar las opciones del menú.

```python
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
```

La tupla es adecuada porque las opciones principales del menú representan información estable durante la ejecución del programa.

---

### Diccionario - `dict`

El diccionario se utiliza en `main.py` para relacionar cada número del menú con la función que debe ejecutarse.

```python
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
```

En este caso:

* La clave representa el número de la opción.
* El valor representa la función correspondiente.

Esto permite ejecutar la función relacionada con la opción seleccionada sin tener que utilizar una gran cantidad de condiciones `if` y `elif`.

---

### Conjunto - `set`

El conjunto se utiliza en `Restaurante` para obtener las categorías de los productos sin repetir valores.

```python
categorias: set[str] = set()

for producto in self.productos:
    categorias.add(producto.categoria)
```

Los conjuntos no permiten elementos duplicados.

Por ejemplo, si existen varios productos pertenecientes a la categoría `Bebidas`, esta categoría aparecerá solamente una vez al mostrar las categorías.

---

## Funcionalidades del sistema

El programa cuenta con un menú interactivo:

```text
========================================
       SISTEMA DE RESTAURANTE
========================================
1. Registrar producto
2. Buscar producto
3. Actualizar producto
4. Eliminar producto
5. Listar productos
6. Registrar usuario
7. Listar usuarios
8. Mostrar categorías
9. Salir
========================================
```

### Registrar producto

Permite ingresar el código, nombre, categoría y precio de un producto.

El sistema verifica que el código no esté registrado y que el precio sea mayor que cero.

### Buscar producto

Permite localizar un producto utilizando su código.

### Actualizar producto

Permite modificar el nombre, categoría y precio de un producto registrado.

### Eliminar producto

Permite eliminar un producto mediante su código.

Antes de eliminarlo se solicita confirmación.

### Listar productos

Muestra todos los productos registrados.

### Registrar usuario

Permite ingresar la identificación, nombre y correo de un usuario.

El sistema evita registrar dos usuarios con la misma identificación.

### Listar usuarios

Muestra todos los usuarios registrados.

### Mostrar categorías

Muestra las categorías existentes utilizando un conjunto para evitar valores duplicados.

### Salir

Finaliza la ejecución del programa.

---

## Validaciones

El proyecto utiliza validaciones mediante `@property` y `@setter` en las clases `Producto` y `Usuario`.

Entre las validaciones implementadas se encuentran:

* El código del producto no puede estar vacío.
* El nombre del producto no puede estar vacío.
* La categoría no puede estar vacía.
* El precio debe ser mayor que cero.
* La identificación del usuario no puede estar vacía.
* El nombre del usuario no puede estar vacío.
* El correo del usuario no puede estar vacío.
* No se permiten códigos de productos duplicados.
* No se permiten identificaciones de usuarios duplicadas.
* Las entradas numéricas incorrectas son controladas mediante excepciones.

---

## Uso de `@property` y `@setter`

Las clases `Producto` y `Usuario` utilizan `@property` y `@setter` para controlar el acceso y modificación de sus atributos.

Por ejemplo, en `Producto`:

```python
@property
def precio(self) -> float:
    return self._precio

@precio.setter
def precio(self, valor: float) -> None:
    if valor <= 0:
        raise ValueError("El precio debe ser mayor que cero.")
    self._precio = valor
```

Esto permite validar el precio antes de almacenarlo.

De esta manera, las clases mantienen un mayor control sobre sus propios datos y se aplica el principio de encapsulamiento de la Programación Orientada a Objetos.

---

## Flujo del sistema

El funcionamiento general del programa es:

```text
Usuario selecciona una opción
            ↓
main.py solicita los datos
            ↓
Se crea el objeto correspondiente
            ↓
main.py utiliza Restaurante
            ↓
Restaurante procesa la operación
            ↓
Se consulta o modifica la colección
            ↓
main.py muestra el resultado
```

La administración de las listas se mantiene dentro de `Restaurante`, mientras que la interacción con el usuario se encuentra en `main.py`.

---

## Requisitos para ejecutar el proyecto

Para ejecutar el proyecto se necesita:

* Python 3.
* Visual Studio Code u otro editor de código.
* Una terminal.

El proyecto no utiliza bases de datos, interfaces gráficas ni frameworks externos.

---

## Instrucciones para ejecutar

### 1. Abrir el proyecto

Abrir la carpeta `restaurante_app` en Visual Studio Code.

### 2. Verificar la estructura

Comprobar que existan los siguientes archivos:

```text
modelos/
    __init__.py
    producto.py
    usuario.py

servicios/
    __init__.py
    restaurante.py

main.py
README.md
```

### 3. Abrir la terminal

Desde Visual Studio Code, abrir una terminal ubicada en la carpeta principal del proyecto.

### 4. Ejecutar el programa

Utilizar el siguiente comando:

```bash
python main.py
```

### 5. Utilizar el menú

Seleccionar la opción deseada e ingresar los datos solicitados por el programa.

---

## Ejemplo de funcionamiento

Un ejemplo de producto registrado puede ser:

```text
Código: P001
Nombre: Hamburguesa
Categoría: Comida rápida
Precio: $4.50
```

Si se registran varios productos de la misma categoría, el sistema puede mostrar la categoría una sola vez:

```text
--- CATEGORÍAS ---

- Bebidas
- Comida rápida
- Postres
```

Esto es posible gracias al uso del conjunto `set`.

---

## Importancia de seleccionar una estructura de datos adecuada

Cada estructura de datos tiene características diferentes y debe utilizarse de acuerdo con la necesidad del programa.

En este proyecto, las listas permiten almacenar colecciones dinámicas de productos y usuarios. La tupla permite mantener las opciones del menú como información estable. El diccionario permite relacionar cada opción con la función que debe ejecutarse. Finalmente, el conjunto permite obtener las categorías de los productos sin elementos duplicados.

Seleccionar correctamente una estructura de datos permite organizar mejor la información, facilitar el funcionamiento del programa y evitar utilizar estructuras que no sean adecuadas para una determinada necesidad.

---

## Conclusión

El desarrollo de la Semana 9 permitió continuar mejorando el proyecto `restaurante_app` mediante el uso práctico de las estructuras de datos de Python.

Las listas se utilizaron para administrar los productos y usuarios, la tupla para representar las opciones estables del menú, el diccionario para relacionar las opciones con sus respectivas funciones y el conjunto para obtener categorías sin duplicados.

Además, se mantuvo la separación entre modelos, servicios y `main.py`. El uso de `@property` y `@setter` en `Producto` y `Usuario` permite aplicar validaciones y mantener un mejor control sobre los atributos de las clases.

De esta manera, el proyecto integra Programación Orientada a Objetos y estructuras de datos para resolver las necesidades básicas de administración de un restaurante.

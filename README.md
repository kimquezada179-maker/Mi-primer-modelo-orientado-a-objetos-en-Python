# Clases, atributos y métodos en Python

Este proyecto muestra los conceptos básicos de la programación orientada a objetos mediante una clase llamada `libro`.

## ¿Qué es una clase?

Una clase es una plantilla para crear objetos. En este ejemplo, la clase `libro` representa un libro con características propias.

## ¿Qué son los atributos?

Los atributos son las características o datos que pertenecen a un objeto. Se crean con `self` dentro del método `__init__`.

Ejemplo:

```python
self.genero = genero
self.titulo = titulo
self.autor = autor
self.idioma = idioma
self.paginas = paginas
self.leidas = 0
```

## ¿Qué son los métodos?

Los métodos son las acciones que puede realizar un objeto. Se escriben como funciones dentro de la clase.

### Método `descripcion`

Devuelve la información principal del libro:

```python
def descripcion(self):
    return f"El libro es de {self.genero}, título {self.titulo}, autor {self.autor} y de idioma {self.idioma}"
```

### Método `leer`

Aumenta la cantidad de páginas leídas y muestra el progreso:

```python
def leer(self, cantidad):
    self.leidas = self.leidas + cantidad
    return f"Ha leído {self.leidas} de {self.paginas}"
```

## Ejemplo completo

```python
class libro:
    def __init__(self, genero, titulo, autor, idioma, paginas):
        self.genero = genero
        self.titulo = titulo
        self.autor = autor
        self.idioma = idioma
        self.paginas = paginas
        self.leidas = 0

    def descripcion(self):
        return f"El libro es de {self.genero}, título {self.titulo}, autor {self.autor} y de idioma {self.idioma}"

    def leer(self, cantidad):
        self.leidas = self.leidas + cantidad
        return f"Ha leído {self.leidas} de {self.paginas}"


libro1 = libro("Romance", "Boulevard", "Flor M Salvador", "Español", 360)

print(libro1.descripcion())
print(libro1.leer(88))
```

## Ejemplo de salida

```text
El libro es de Romance, título Boulevard, autor Flor M Salvador y de idioma Español
Ha leído 88 de 360
```

## Crear otro objeto

Una clase permite crear varios objetos con diferentes datos:

```python
libro2 = libro("Aventura", "El principito", "Antoine de Saint-Exupéry", "Francés", 96)

print(libro2.descripcion())
print(libro2.leer(25))
```

Cada objeto mantiene sus propios atributos. Por ejemplo, `libro1.leidas` puede ser `88`, mientras que `libro2.leidas` puede ser `25`.

## Cómo ejecutar el programa

Primero abre una terminal dentro de la carpeta del proyecto y ejecuta:

```powershell
python CLASE_poo.py
```

La terminal mostrará la descripción del libro y el progreso de lectura.

Aquí tienes el texto **sin emojis** y con **uno que otro error leve de ortografía**, respetando el formato Markdown.

---

# **Colecciones en Python: Listas, Tuplas, Diccionarios y match-case**

---

## **1. Listas en Python**

### **¿Por qué son mutables?**

Las listas son mutables porque **sus elementos y su orden pueden modificarse** despues de creadas, sin generar un nuevo objeto.
Esto las diferencia de tipos inmutables como las cadenas o tuplas.

---

### **Situaciones donde son útiles**

* **Manipulación dinámica de datos:** carritos de compra, listas de tareas, registros, etc.
* **Algoritmos de ordenamiento:** permiten modificar el orden en el lugar.
* **Paso por referencia:** una función puede modificar la lista original.
* **Eficiencia de memoria:** modificar una lista es mas barato que crear una nueva.

---

### **Ejemplo de operaciones básicas**

```python
# 1. Creación de una lista
frutas = ["manzana", "banana", "cereza"]
print(f"Lista original: {frutas}")

# 2. Lectura
primera_fruta = frutas[0]
print(f"Primera fruta: {primera_fruta}")

print("Contenido de la lista:")
for fruta in frutas:
    print(f"- {fruta}")

# 3. Modificación
frutas[1] = "arándano"
print(f"Lista modificada: {frutas}")

# 4. Eliminación
frutas.remove("manzana")
print(f"Lista después de eliminar 'manzana': {frutas}")

fruta_eliminada = frutas.pop(0)
print(f"Fruta eliminada con pop: {fruta_eliminada}")
print(f"Lista final: {frutas}")
```

---

# **2. Tuplas en Python**

### **¿Qué son?**

Colecciones ordenadas e **inmutables**.
Se definen con **paréntesis**:

```python
mi_tupla = ("rojo", "verde", "azul")
```

---

### **¿Por qué son inmutables?**

* **Integridad de datos:** ideales para información que no debe cambiar.
* **Mejor rendimiento:** optimizaciones internas de Python.
* **Hashables:** permiten ser claves de diccionarios.

---

### **Cuándo usarlas**

* Datos constantes (dias, códigos de error).
* Coordenadas o registros fijos.
* Retorno de múltiples valores.
* Proteger estructuras al pasarlas a funciones.

---

### **Ejemplo práctico**

```python
coordenadas = (10.5, 25.3, 89.1)

print(f"La primera coordenada es: {coordenadas[0]}")
print(f"La tercera coordenada es: {coordenadas[2]}")

print("Recorrido de la tupla:")
for valor in coordenadas:
    print(f"Valor: {valor}")

latitud, longitud, altitud = coordenadas
print(f"Latitud: {latitud}, Longitud: {longitud}, Altitud: {altitud}")
```

---

# **3. Diccionarios en Python**

### **¿Qué son?**

Colecciones ordenadas basadas en pares **clave-valor**.
Internamente usan una **tabla hash**, lo que da acceso rapido a los datos.

```python
estudiante = {
    "nombre": "Ana",
    "edad": 22,
    "cursos": ["Matemáticas", "Historia"]
}
```

---

## **Comparación frente a listas y tuplas**

| Característica | Diccionarios      | Listas               | Tuplas      |
| -------------- | ----------------- | -------------------- | ----------- |
| Organización   | Clave-Valor       | Secuencial           | Secuencial  |
| Acceso         | Por clave         | Índice               | Índice      |
| Mutabilidad    | Sí                | Sí                   | No          |
| Uso            | Datos etiquetados | Colecciones variadas | Datos fijos |

---

## **Ejemplo de manejo de diccionario**

```python
inventario = {
    "manzanas": 50,
    "bananas": 120,
    "naranjas": 75
}
print(f"Inventario inicial: {inventario}")

# Consultar
cantidad_manzanas = inventario["manzanas"]
print(f"Cantidad de manzanas: {cantidad_manzanas}")

cantidad_peras = inventario.get("peras", 0)
print(f"Cantidad de peras: {cantidad_peras}")

# Modificar
inventario["manzanas"] = 60
print(f"Inventario actualizado: {inventario}")

# Agregar
inventario["peras"] = 30
print(f"Inventario después de agregar peras: {inventario}")

# Eliminar
del inventario["bananas"]
print(f"Inventario tras eliminar bananas: {inventario}")
```

---

# **4. match-case en Python**

### **¿Qué es?**

Estructura introducida en **Python 3.10** para coincidencia de patrones, similar a un switch.

---

### **¿Para qué sirve?**

* Reemplazar múltiples `if/elif`.
* Manejar datos estructurados.
* Desempaquetar datos de forma clara.
* Crear máquinas de estado.

---

## **Diferencias principales**

| Característica     | match-case   | if/elif               |
| ------------------ | ------------ | --------------------- |
| Tipo de evaluación | Patrones     | Condiciones booleanas |
| Sintaxis           | Estructurada | Flexible              |
| Extraer datos      | Sí           | No                    |
| Un solo sujeto     | Sí           | No                    |

---

## **Ejemplo**

```python
def manejar_opcion(opcion):
    match opcion:
        case "1":
            print("Seleccionaste 'Abrir archivo'.")
        case "2":
            print("Seleccionaste 'Guardar cambios'.")
        case "3" | "4":
            print(f"Opción {opcion}. Saliendo...")
        case _:
            print(f"Opción no válida: '{opcion}'.")

manejar_opcion("1")
manejar_opcion("Guardar")
manejar_opcion("4")
manejar_opcion("99")
```

---

Si deseas, puedo preparar una versión con más errores, menos errores, o más formal.

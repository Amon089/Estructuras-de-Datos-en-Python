#Crear una lista con al menos cinco nombres. 
# El usuario ingresa una opción y se ejecuta solo una acción:

#Agregar un nombre nuevo que no se encuentre ya en la lista.
#Mostrar todos los nombres.
#Cambiar un nombre existente por otro.
#Eliminar un nombre por su posición.
#Debe validarse que la posición sea correcta y 
# que no existan duplicados.



print("bienvenidos a la gestion de nombres")

lista_nombre = ["ana","mari","batman","gust","marta","sara"]

print(f"La lista es la siguien: {lista_nombre}")

print("aqui vamos a agrega un nombre nuevo a una lista")
nombre_nuevo=input("agrega un nombre: \n").lower()

if nombre_nuevo in lista_nombre:
    print("el nombre ya esta en la lista no se puede añadir!")
else: 
    lista_nombre.append(nombre_nuevo)
    print(f"la lista actualizada es: {lista_nombre}")



print("ahora vamos a remplar un nombre por nuevo:")
numbre_a_eliminar = int(input("selecciona la pocision del nombre que deseas remplazar:\nentre(0-6)"))
if 0 > numbre_a_eliminar >6:
    print("erro: dijito no valido")
numbre_nuevo=input("escribe el monre que deseas añadir en las posicion que elegiste:\n").lower()
if numbre_nuevo in lista_nombre:
    print("el nombre ya esta en la lista no se puede añadir!")
else: 
    lista_nombre[numbre_a_eliminar]=numbre_nuevo
    print(f"esta es la nueva lista actializada\n {lista_nombre}")
    


print("ahora vamos a eliminar un nobre por su pocicion")
i = int(input("esleciona la pocision del nombre que deseas eliminar recuerda que la lista va desde el puesto (0-6):\n "))
if 0< i >6:
    print("erro: dijito no valido")
lista_nombre.pop(i)
print(f"esta es la lista de nombres actualizada: \n {lista_nombre}")




if len(lista_nombre) == len(set(lista_nombre)):
    print("la lista no tiene duplicados")
else:
    print("la lista tiene duplicado")

tupla = ("25", "8", "45", "mandarina")

for elemento in tupla:
    print(elemento)

a, b, c, d = tupla
print("a:", a, "b:", b, "c:", c, "d:", d)

#tupla [1] = 35, al provocar un error(Typerror), al intentar de print la modificacion de la tupla, se muestra el error y no se ejecuta el print. Esto es porque las tuplas, a diferencia de las listas no se pueden modificar, causando un error.

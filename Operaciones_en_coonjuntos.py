set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print("Union:", set1.union(set2))
print("Interseccion:", set1.intersection(set2))

set1.add(2)
print("Set 1 despues de agregar un elemento duplicado:", set1)

lista = [1, 2, 2, 3, 4, 4, 4, 5]
duplicados = list(set(lista))
print("Lista sin duplicados:", duplicados)

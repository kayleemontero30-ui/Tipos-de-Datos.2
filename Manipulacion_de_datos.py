#Manipulacion de Diccionarios (puse el nombre mal y no se como arreglarlo)
libro = {"titulo": "El Principito", "autor": "Antoine de Saint-Exeperg", "ano":"1943", "ISBN": "978-8478886296"}

libros4 = [
    libro,
    {"titulo": "Romeo y Julieta", "autor": "Shakespear", "ano": 1595, "ISBN": "978-8467021707"},
    {"titulo": "La Odisea", "autor": "Homero", "ano": 730, "ISBN": "978-8476726891"},
    {"titulo": "La Mochila de Dora(Dora la Exploradora", "autor": "Sarah Willson", "ano": 2003, "ISBN": "978-0689863066"}
]

for libro in libros4:
    print(f"'{libro['titulo']}' fue escrito por {libro['autor']} en el ano {libro['ano']} con ISBN {libro['ISBN']}")
    

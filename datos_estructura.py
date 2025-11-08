# str: strings 
# int
# float
# listas
name_list = ["adiani", "jhon", "brenna"]
age_list = [21, 40, 17]
height_list = [1.80, 1.97, 1.59]
name_list2 = [
            "ana", 57,
            "juan", 30,
            "luna", 19
]
# slice [start:stop]
name_list.append("doakes")

name_list[0] = "alex"
print(name_list)

# tuplas
claves = ("1542", "8825", "4785")
print(claves[0])

# diccionarios
persona = {
    "nombre": "adiani",
    "apellido": "rodriguez",
    "edad": 21,
    "altura": 1.80,
    "estudiante": True,
    "peliculas/series_favoritas": ["Inception", "The Matrix", "Interstellar"],
}
print(persona["edad"])    
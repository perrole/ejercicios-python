juego = {"nombre": "Minecraft", "año": 2011, "género": "Sandbox"}

print(juego["nombre"])
print(juego["año"]) #error ya corregido y aprendido

juego["plataforma"] = "PC"
juego["año"] = 2012

print("año" in juego) #error ya corregido y aprendido

for clave, valor in juego.items():
    print(f"{clave}: {valor}")
print()




libros = [
    {"título": "El principito","año": 1943},
    {"título": "El hobbit","año": 1937},
    {"título": "El señor de los anillos","año": 1954}
]   

print(libros[0])   #este lee el diccionario completo y lo imprime           
print(libros[0]["título"])  #aqui solo lee el titulo del primer diccionario 
print(libros[1]["año"]) #aca es mucho mas especifico leyendo el "año" del segundo diccionario
print()

for libro in libros:
    print(f"{libro['título']} fue publicado en {libro['año']}")
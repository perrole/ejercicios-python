n = (3, 9)
print(n[0])
print(len(n))
print()


x, y = n    #desempaquetado
print(x)
print(y)
print()

persona = ("Juan", 25, "Argentina") # algunas funciones con "f-strings"

nombre, edad, pais = persona

print(f"{nombre} tiene {edad} años y es de {pais}")
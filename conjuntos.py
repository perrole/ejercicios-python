colores = {"rojo", "azul", "amarillo", "rojo"}
print(colores)
print(len(colores))

colores.add("verde") #agrega un elemento al conjunto
colores.remove("azul") #elimina un elemento del conjunto
print("amarillo" in colores)
print(colores)
print()


a = {"minecraft", "fortnite", "roblox"}
b = {"roblox", "valorant", "minecraft"}

print ( a.union(b)) #une los dos conjuntos
print ( a.intersection(b)) #muestra los elementos que se repiten en ambos conjuntos
print ( a.difference(b)) #muestra los elementos que estan en el primer conjunto pero no en el segundo
print ( b.difference(a)) #muestra los elementos que estan en el segundo conjunto pero no en el primero
print ( a.symmetric_difference(b)) #muestra los elementos que no se repiten en ambos conjuntos
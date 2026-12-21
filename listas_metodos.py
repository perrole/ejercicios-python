series  = ["the mentalist", "the witcher", "the last of us"]
series.append("the mandalorian")
series[0] = "the office"    
 
for serie in series:
    print(serie)
print(len(series))  
print()


nums = [10, 20, 30]
nums.insert(1, 15)   
nums.remove(20)        
print(30 in nums)      
print(nums.index(15))  
ultimo = nums.pop()    
print(nums)    
print()

compras = []
for n in range(3):
    producto = input("ingrese un producto: ")
    compras.append(producto)
    
for producto in compras:
    print(producto)
    print()



numeros = [4, 7, 10, 13, 18, 21, 24]
pares = []
mayores = []

for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
    if numero >= 10:
        mayores.append(numero)

print(pares) 
print(mayores)       
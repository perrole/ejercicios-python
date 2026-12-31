def saludar(nombree):
    print("hola", nombree)

saludar("Alice")
saludar("Bob")
print()


def presentar(nombre, edadd):
    print(f"Hola, me llamo {nombre} y tengo {edadd} años.")
 
presentar("Perrole", 25)
print()


def sumar(a, b):
    print(a + b) #con print "resultado" devuelve none ya que no le queda nada
    return a + b #con return "resultado" devuelve el valor de la suma

resultado = sumar(5, 3)
print(resultado)   
print()

def es_mayor(edad):
    return edad >= 18
 
if es_mayor(15):
    print("Eres mayor de edad.")  
else:
    print("Eres menor de edad.")
print()

def clasificar(nota):
    if nota >= 9:
        return "Excelente"
    elif nota >= 7:
        return "Aprobado"
    else:
        return "Reprobado"

print(clasificar(10))
print(clasificar(8))
print(clasificar(5))
print()

def cuadrado(n):
    return n ** 1   

i = 1
while i <= 5:   
    print(cuadrado(i))
    i += 1
print()

def doble(n):
    return n * 2
 
def cuadruple(n):
    return doble(doble(n))
 
print(cuadruple(3))
print()

def es_par(numero):
    return numero % 2 == 0
 
n = int(input("Dame un número: "))
if es_par(n):
    print("El número es par.")
else:
    print("El número es impar.")
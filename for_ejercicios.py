#NIVEL BASICO
#Ejercicio 1
colores = ["rojo", "azul", "verde", "amarillo"]

for color in colores:
    print("Color:", color)

#Ejercicio 2
precios = [15000, 22000, 8000, 35000]

total = 0

for precio in precios:
    total = total + precio

print("Total:", total)

#EJERCICIO 3 
edades = [15, 22, 17, 30, 12, 19]

mayores = 0

for edad in edades:
    if edad >= 18:
        mayores = mayores + 1

print("Mayores de edad:", mayores)

#EJERCICIO 4
notas = [3.5, 4.2, 2.8, 4.8, 3.9]

nota_mas_alta = notas[0]

for nota in notas:
    if nota > nota_mas_alta:
        nota_mas_alta = nota

print("La nota más alta es:", nota_mas_alta)

#EJERCICIO 5
numeros_base = [1, 2, 3, 4, 5]

dobles = []

for numero in numeros_base:
    dobles.append(numero * 2)

print("Dobles:", dobles)

#NIVEL INTERMEDIO
#Ejercicio 6
frutas_repetidas = ["manzana", "pera", "manzana", "uva", "manzana"]

contador = 0

for fruta in frutas_repetidas:
    if fruta == "manzana":
        contador = contador + 1

print("Manzanas:", contador)

#EJERCICIO 7
numeros_mixtos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

pares = []
impares = []

for numero in numeros_mixtos:
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

print("Pares:", pares)
print("Impares:", impares)

#EJERCICIO 8
orden_original = ["a", "b", "c", "d", "e"]

invertida = orden_original[::-1]

print("Lista invertida:", invertida)


#EJERCICIO 9
lista_a = [1, 2, 3]
lista_b = [4, 5, 6]

combinada = lista_a + lista_b

print("Lista combinada:", combinada)


#NIVEL AVANZADO
#EJERCICIO 10
con_duplicados = [1, 2, 3, 2, 4, 5, 1, 6]

repetidos = []

for numero in con_duplicados:
    if con_duplicados.count(numero) > 1 and numero not in repetidos:
        repetidos.append(numero)

print("Valores repetidos:", repetidos)


#EJERCICIO 11
mixtos = [-5, 3, -2, 8, -1, 10, 0]

positivos = [numero for numero in mixtos if numero > 0]

print(positivos)


#EJERCICIO 12
numeros_variados = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

triples = [numero * 3 for numero in numeros_variados if numero % 2 == 0]

print(triples)
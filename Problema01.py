import random

def maximo_multiplo3(lista, i, actual_max):
    if i == len(lista):
        return actual_max
    if lista[i] % 3 == 0:
        if actual_max is None or lista[i] > actual_max:
            actual_max = lista[i]
    return maximo_multiplo3(lista, i + 1, actual_max)

def minimo_multiplo3(lista, i, actual_min):
    if i == len(lista):
        return actual_min
    if lista[i] % 3 == 0:
        if actual_min is None or lista[i] < actual_min:
            actual_min = lista[i]
    return minimo_multiplo3(lista, i + 1, actual_min)

def promedio_max_min(lista):
    maximo = maximo_multiplo3(lista, 0, None)
    minimo = minimo_multiplo3(lista, 0, None)
    if maximo is None or minimo is None:
        return None
    return (maximo + minimo) // 2

n = int(input("Ingrese el tamaño del arreglo "))
arreglo = [random.randint(10, 1000) for _ in range(n)]

print(f"Arreglo {arreglo}")
resultado = promedio_max_min(arreglo)
if resultado is None:
    print("No hay multiplos de 3 ")
else:
    print(f"Resultado {resultado}")
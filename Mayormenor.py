# Programa para encontrar el número mayor y el menor

cantidad = int(input("¿Cuántos números deseas ingresar? "))

numeros = []

for i in range(cantidad):
    numero = float(input(f"Ingresa el número {i + 1}: "))
    numeros.append(numero)

mayor = max(numeros)
menor = min(numeros)

print("El número mayor es:", mayor)
print("El número menor es:", menor)


# for/in/if/else

# Ejercicio 1

from traceback import print_tb


stock = [30, 12, 45, 60]

for cantidad in stock:
    print(cantidad)

# Ejercicio 2

for cantidad in stock:
    print("Revisando...")

print("Listo")

# Ejercicio 3

cantidad = 5

if cantidad < 10:
    print("Reponer")

# Ejercicio 4

cantidad = 25

if cantidad < 12:
    print("Reponer")
else:
    print(" Stock ok")

# Ejercicio 5

stock = [30, 12, 45, 5, 60]
umbral = 10

for cantidad in stock:
    if cantidad < umbral:
        print(f"{cantidad} unidades -> REPONER")
    else:
        print(f"{cantidad} unidades -> OK")

# Ejercicio 6

inventario = [30, 12, 45,5, 60]
inicio = 10

a_reponer = []

for cantidad in inventario:
    if cantidad < inicio:
        a_reponer.append(cantidad)

print(a_reponer)



# Ejercicio 7

tiempos = [24, 48, 12, 72, 36, 96]

umbral = 48

for horas in tiempos:
    if horas > umbral:
        print(f"{horas} horas → ATRASADO")
    else:
        print(f"{horas} horas → A TIEMPO")


tiempos = [24, 48, 12, 72, 36, 96, 104, 88, 87]

umbral = 48

despachos_atrasados = []

for horas in tiempos:
    if horas > umbral:
        despachos_atrasados.append(horas)

print(f"Despachos atrasados: {despachos_atrasados}")

print(f"Cantidad: {len(despachos_atrasados)} de {len(tiempos)}")


# Ejercicio 8 (dia 2): acumular una suma y un contador

ventas = [120000, 85000, 45000, 200000, 60000]
meta = 80000

total = 0
bajo_meta = 0

for venta in ventas:
    total += venta
    if venta < meta:
        bajo_meta += 1

print(f"Ventas totales: {total}")
print(f"Tiendas bajo la meta: {bajo_meta} de {len(ventas)}")







# --- Día 3: Funciones.

# --- Versión SIN función (el código se repite 4 veces) ---

ventas_providencia = [1200000, 850000, 950000, 1100000, 1500000]
ventas_maipu = [900000, 780000, 820000, 1000000, 1300000]
ventas_nunoa = [700000, 650000, 720000, 800000, 1100000]
ventas_las_condes = [150000, 150000, 200000, 300000, 400000]

# Total de Providencia.
total_providencia = 0
for venta_diaria in ventas_providencia:
    total_providencia += venta_diaria

# Total de Maipú.
total_maipu = 0
for venta_diaria in ventas_maipu:
    total_maipu += venta_diaria

# Total de Ñuñoa.
total_nunoa = 0
for venta_diaria in ventas_nunoa:
    total_nunoa += venta_diaria

# Total de Las Condes.
total_las_condes = 0
for venta_diaria in ventas_las_condes:
    total_las_condes += venta_diaria

print(f"La venta total de Providencia es: ${total_providencia}")
print(f"La venta total de Maipu es: ${total_maipu}")
print(f"La venta total de Ñuñoa es: ${total_nunoa}")
print(f"La venta total de Las Condes es: ${total_las_condes}")

total_empresa = total_providencia + total_maipu + total_nunoa + total_las_condes

print(f"Total de Supermercados Don Pepe es: ${total_empresa}")


# --- Versión CON función (el código se escribe una sola vez) ---

def calcular_total_semanal(ventas_diarias):
    total = 0
    for venta_diaria in ventas_diarias:
        total += venta_diaria
    return total

total_providencia = calcular_total_semanal(ventas_providencia)

total_maipu = calcular_total_semanal(ventas_maipu)

total_nunoa = calcular_total_semanal(ventas_nunoa)

total_las_condes = calcular_total_semanal(ventas_las_condes)

total_empresa = total_providencia + total_maipu + total_nunoa + total_las_condes


print(f"Total Providencia: ${total_providencia}")
print(f"Total Maipu: ${total_maipu}")
print(f"Total Nunoa: ${total_nunoa}")
print(f"Total Las Condes: ${total_las_condes}")

print(f"Total de Supermercados Don Pepe: ${total_empresa}")




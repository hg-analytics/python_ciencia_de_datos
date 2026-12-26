# Ejercicio extra (Día 3): días en que una sucursal alcanzó la meta

"""
Caso (retail): ¿cuántos días llegó cada sucursal a su meta diaria?

En Supermercados Don Pepe, cada sucursal tiene una meta de 1.000.000 de pesos por día. El gerente pregunta: "¿En cuántos días de la semana cada sucursal alcanzó la meta?"

Esta vez la función recibe dos datos: las ventas y la meta. Combina lo del Día 2 (for + if + contador) con lo de hoy (def + return).

"""

ventas_providencia = [1200000, 850000, 950000, 1100000, 1500000]
ventas_maipu = [900000, 780000, 820000, 1000000, 1300000]
ventas_nunoa = [700000, 650000, 720000, 800000, 1100000, 8700000, 5680000]
ventas_las_condes = [1500000, 3050000, 200000, 3000700, 4005000]


def contar_dias_con_meta_cumplida(ventas_diarias, meta_diaria):
    dias_con_meta = 0
    for venta_diaria in ventas_diarias:
        if venta_diaria >= meta_diaria:
            dias_con_meta += 1
    return dias_con_meta


meta_diaria = 1000000

dias_providencia = contar_dias_con_meta_cumplida(ventas_providencia, meta_diaria)
dias_maipu = contar_dias_con_meta_cumplida(ventas_maipu, meta_diaria)
dias_nunoa = contar_dias_con_meta_cumplida(ventas_nunoa, meta_diaria)
dias_las_condes = contar_dias_con_meta_cumplida(ventas_las_condes, meta_diaria)

print(f"Providencia alcanzó la meta {dias_providencia} de {len(ventas_providencia)} días")
print(f"Maipú alcanzó la meta {dias_maipu} de {len(ventas_maipu)} días")
print(f"Ñuñoa alcanzó la meta {dias_nunoa} de {len(ventas_nunoa)} días")
print(f"Las Condes alcanzó la meta {dias_las_condes} de {len(ventas_las_condes)} días")


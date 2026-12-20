# Ejercicio 1 Sobre Mutabilidad.

stock_lunes = [30, 12, 45]
stock_martes = stock_lunes
stock_martes[0] = 0

respaldo = stock_lunes[:]
respaldo.append(99)

print(f"Lunes = {stock_lunes}")
print(f"Martes = {stock_martes}")

print(f"Respaldo = {respaldo}")
print(stock_martes is stock_lunes)
print(respaldo is stock_lunes)

# Ejercicio 2 Sobre Mutabilidad.

ruta_a = ["Santiago", "Rancagua", "Talca"]
ruta_b = ruta_a

ruta_b = ruta_a + ["Chillan"]

ruta_c = ruta_a
ruta_c.append("Concepcion")

print("ruta_a =", ruta_a)
print("ruta_b =", ruta_b)
print("ruta_c =", ruta_c)

print(ruta_b is ruta_a)
print(ruta_c is ruta_a)

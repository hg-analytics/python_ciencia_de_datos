# Apuntes Día 2: Control de flujo (`for` e `if`)

**Proyecto:** `python_ciencia_de_datos`
**Script del día:** `scripts/dia2_control_flujo.py`
**Sistema:** Windows + PowerShell dentro de VS Code
**Python:** 3.13.7

---

## 1. Qué aprendí hoy

Python puede **repetir** una acción y **decidir** según una condición. Con eso dejo de revisar datos uno por uno a mano.

| Herramienta   | Qué resuelve                                   | Ejemplo real                     |
| ------------- | ---------------------------------------------- | -------------------------------- |
| `for`         | "Haz esto **para cada** elemento"              | Revisar cada despacho            |
| `if` / `else` | "Haz esto **solo si** se cumple una condición" | Marcar un despacho como atrasado |

---

## 2. `for`: repetir para cada elemento

```python
stock = [30, 12, 45, 5, 60]

for cantidad in stock:
    print(cantidad)
```

- `cantidad` es una **etiqueta** que se mueve de objeto en objeto en cada vuelta (conecta con el Día 1).
- Los **dos puntos** `:` al final de la línea son obligatorios.
- La **sangría** (4 espacios) define qué líneas pertenecen al bucle. Lo que no tiene sangría se ejecuta una sola vez, al final.

---

## 3. `if` / `else`: decidir

```python
if cantidad < 10:
    print("Reponer")
else:
    print("Stock OK")
```

| Operador    | Significa                     |
| ----------- | ----------------------------- |
| `<` / `>`   | menor / mayor que             |
| `<=` / `>=` | menor o igual / mayor o igual |
| `==`        | **igual a** (compara)         |
| `!=`        | distinto de                   |

> **Error clásico:** `=` asigna (pone una etiqueta). `==` compara. No se confunden.

**El borde importa:** en el Ejercicio 1, un despacho de exactamente 48 horas salió `A TIEMPO` porque usé `>` y no `>=`. En logística, ese borde puede decidir si se paga una multa o no.

---

## 4. Los tres ejercicios del día

### Ejercicio 1: `for` + `if` (logística)

Clasificar 6 despachos según su tiempo de entrega, con umbral de 48 horas.

```python
tiempos = [24, 48, 12, 72, 36, 96]
umbral = 48

for horas in tiempos:
    if horas > umbral:
        print(f"{horas} horas → ATRASADO")
    else:
        print(f"{horas} horas → A TIEMPO")
```

### Ejercicio 2: acumular en una lista (logística)

Patrón de 3 pasos: **(1)** crear contenedor vacío, **(2)** recorrer, **(3)** agregar solo lo que cumple.

```python
despachos_atrasados = []

for horas in tiempos:
    if horas > umbral:
        despachos_atrasados.append(horas)

print(f"Despachos atrasados: {despachos_atrasados}")
print(f"Cantidad: {len(despachos_atrasados)} de {len(tiempos)}")
```

Salida: `Despachos atrasados: [72, 96]` y `Cantidad: 2 de 6`.

Prueba de auditor: agregué 3 despachos más a la lista y el reporte se actualizó solo (`5 de 9`), porque usé `len()` en vez de escribir el número a mano.

### Ejercicio 3: acumular una suma y un contador (retail)

```python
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
```

Salida: `Ventas totales: 510000` y `Tiendas bajo la meta: 2 de 5`.

- `total += venta` equivale a `total = total + venta`.
- `total` va **sin** `if` (suma todas las tiendas). `bajo_meta` va **dentro** del `if` (cuenta solo las que cumplen).
- Los acumuladores se crean **antes** del `for`. Si se crean adentro, se reinician en cada vuelta.

---

## 5. Errores que me salieron y qué aprendí

| Error                                                                   | Causa                                                       | Lección                                                                            |
| ----------------------------------------------------------------------- | ----------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Las dos ramas del `if`/`else` imprimían formatos distintos              | Escribí cada `print` por separado y se me escapó un espacio | Escribir una línea, **copiarla** a la otra rama y cambiar solo lo que debe cambiar |
| Mi salida no coincidía con el formato del enunciado                     | No comparé carácter por carácter                            | El enunciado es el contrato: se copia literal                                      |
| La flecha se veía como `→` en el editor, pero la terminal mostraba `->` | La fuente de VS Code dibuja `->` como `→` (ligaduras)       | **La terminal manda, no el editor**                                                |
| Al presionar Windows + `+` se abrió la Lupa                             | Es Windows + `.` (punto), no el signo más                   | Cerrar la Lupa con Windows + Esc                                                   |
| Volví a escribir `tiempos` y `umbral` en el Ejercicio 2                 | No reutilicé las variables ya existentes                    | Duplicar datos crea dos "verdades" y bugs silenciosos                              |
| El comentario decía `# Ejercicio 7`                                     | Copié la numeración de otro archivo                         | La numeración de un portafolio tiene que contar la historia correcta               |

---

## 6. Hábitos que quiero mantener

- **Probar, no creer:** cuando algo se afirma ("el reporte se actualiza solo"), cambio un dato, corro y comparo.
- **Comparar salida contra enunciado**, carácter por carácter.
- **Un nombre que se explica solo:** `despachos_atrasados` es mejor que `lista2`.

---

## 7. Con mis palabras _(completar a mano)_

> Esta sección la escribo yo. Lo que explico con mis palabras es lo que realmente recuerdo.

**¿Para qué sirve la sangría en Python y qué pasa si un `print` queda dentro o fuera del `for`?**

En Python, la sangría (indentación, normalmente 4 espacios) no es solo estética: define los bloques de código (qué pertenece a un for, if, función o clase). A diferencia de otros lenguajes que usan llaves {}, aquí la estructura visual es sintaxis obligatoria.

print dentro del for: se ejecuta en cada iteración. Sirve para depurar o ver el avance paso a paso, pero en producción puede saturar logs o hacer más lento el proceso.

print fuera del for: se ejecuta una sola vez, al terminar el ciclo, mostrando el resultado final o consolidado.

**¿Cuál es la diferencia entre `=` y `==`?**

= es el operador de asignación: guarda o actualiza un valor en una variable (por ejemplo, meta = 1000).

== es el operador de comparación (igualdad): evalúa si dos expresiones tienen el mismo valor y devuelve un booleano (True o False), por ejemplo, venta == meta.

**¿Por qué el acumulador (`total = 0`) se declara antes del `for` y no adentro?**

Porque el acumulador necesita persistir su estado entre iteraciones. Si lo declaras dentro del for, en cada vuelta se reinicia a 0 y sobrescribe lo acumulado anteriormente, perdiendo el historial del ciclo (solo conservarías, como máximo, el último valor). Declararlo antes garantiza que sume sobre el total previo.

**¿Qué diferencia hay entre `total += venta` y `bajo_meta += 1`, y por qué uno va dentro del `if` y el otro no?**

Ambos son operadores de asignación compuesta (x = x + ...), pero cumplen roles distintos:

total += venta (acumulador de magnitud): suma el valor de venta al total. Va fuera del if cuando quieres consolidar todas las ventas del dataset (el universo completo).

bajo_meta += 1 (contador de ocurrencias): suma 1 cada vez que se cumple una condición. Va dentro del if porque solo debes contar los registros que cumplen esa regla de negocio (por ejemplo, if venta < meta: bajo_meta += 1).

En resumen: uno mide cuánto dinero/volumen hay en total; el otro mide cuántos casos cumplen un criterio.

---

## 8. Cierre del día

```powershell
git add scripts/dia2_control_flujo.py docs/apuntes_dia2.md
git commit -m "Agrega ejercicios y apuntes del Día 2: for e if"
git push
```

Y en el `README.md`, agregar a la bitácora:

```
- [Día 2: Control de flujo (for e if)](docs/apuntes_dia2.md)
```

# Apuntes Día 3: Funciones (`def`)

**Proyecto:** `python_ciencia_de_datos`
**Script del día:** `scripts/dia3_funciones.py`
**Sistema:** Windows + PowerShell dentro de VS Code
**Python:** 3.13.7

---

## 1. Qué aprendí hoy

Una **función** es una receta con nombre: la escribo una sola vez y la uso las veces que quiera, con datos distintos cada vez.

**Caso del día (retail):** Supermercados Don Pepe tiene 3 sucursales (Providencia, Maipú y Ñuñoa). Cada lunes el gerente pregunta cuánto vendió cada sucursal la semana pasada y cuánto vendió toda la empresa.

---

## 2. El problema: repetir código

Sin función, el mismo acumulador se escribe tres veces, una por sucursal:

```python
total_providencia = 0
for venta_diaria in ventas_providencia:
    total_providencia += venta_diaria

total_maipu = 0
for venta_diaria in ventas_maipu:
    total_maipu += venta_diaria

total_nunoa = 0
for venta_diaria in ventas_nunoa:
    total_nunoa += venta_diaria
```

Si Don Pepe abre 10 sucursales más, son 13 copias. Y si hay un error en la suma, hay que corregirlo en 13 lugares.

---

## 3. La solución: una función

```python
def calcular_total_semanal(ventas_diarias):
    total = 0
    for venta_diaria in ventas_diarias:
        total += venta_diaria
    return total
```

```
def calcular_total_semanal(ventas_diarias):
│   │                      │
│   │                      └─ parámetro: el dato que la función necesita
│   └─ nombre: verbo + qué calcula (se explica solo)
└─ "def" = "voy a definir una función"
```

| Pieza         | Qué es                                      | En mi código               |
| ------------- | ------------------------------------------- | -------------------------- |
| **Parámetro** | El "hueco" que se llena al llamarla         | `ventas_diarias`           |
| **Cuerpo**    | Las líneas con sangría que hacen el trabajo | el `for` con el acumulador |
| **`return`**  | Lo que la función entrega al terminar       | `return total`             |

Cómo se usa (**llamar** a la función):

```python
total_providencia = calcular_total_semanal(ventas_providencia)
total_maipu = calcular_total_semanal(ventas_maipu)
total_nunoa = calcular_total_semanal(ventas_nunoa)
```

Los datos cambian, el código no.

---

## 4. `return` vs `print`

- `print` **muestra** algo en pantalla y ahí termina.
- `return` **entrega** el valor para guardarlo y seguir usándolo.

Gracias al `return` pude calcular el total de toda la empresa:

```python
total_empresa = total_providencia + total_maipu + total_nunoa
```

Si la función solo hubiera hecho `print`, ese número no se podría sumar.

---

## 5. Resultado del día

```
Total Providencia: 5600000
Total Maipú: 4800000
Total Ñuñoa: 3970000
Total Supermercados Don Pepe: 14370000
```

---

## 6. El error del día: `return` dentro del `for`

Mi primera versión tenía el `return` con 8 espacios, a la misma altura que `total += venta_diaria`:

```python
def calcular_total_semanal(ventas_diarias):
    total = 0
    for venta_diaria in ventas_diarias:
        total += venta_diaria
        return total          # MAL: dentro del for
```

**Qué pasa:** en la primera vuelta, la función suma solo el lunes y sale con `return`. Nunca llega al martes. Devolvería `1200000` en vez de `5600000`: es como decirle al gerente que la venta de la semana fue la del lunes.

**Corrección:** el `return` va a 4 espacios, fuera del `for`:

```python
    return total              # BIEN: una sola vez, al final
```

**Regla:** el `return` va después de que el trabajo terminó, no durante.

**Pista gratis:** VS Code subrayó en rojo la línea de `total_empresa` y el contador de Problemas mostraba 2. Un subrayado rojo se lee antes de preguntarse qué está mal.

---

## 7. Otros aprendizajes

| Detalle                                                                            | Lección                                                                  |
| ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Las variables dentro de una función (`total`, `venta_diaria`) solo existen adentro | No chocan con otras variables del script y desaparecen al terminar       |
| `total` arranca en 0 en **cada** llamada                                           | Cada sucursal se calcula limpia, sin arrastrar datos de la anterior      |
| `calcular_total_semanal (x)` con espacio antes del paréntesis                      | Funciona, pero la convención es sin espacio: `calcular_total_semanal(x)` |
| `+=venta_diaria` sin espacio                                                       | La convención es `+= venta_diaria`                                       |
| Dos tandas de `print` con formatos distintos (`${...}` y `{...}`)                  | Un mismo reporte mantiene un único formato                               |

---

## 8. Hábitos que quiero mantener

- **Correr el archivo completo antes de subirlo** a GitHub y comparar la salida con los números que esperaba.
- **Provocar el error a propósito** para verlo con mis ojos: así no se me olvida.
- **Nombres de la vida real:** `calcular_total_semanal` se entiende; `f1` no.

---

## 9. Con mis palabras _(completar a mano)_

> Esta sección la escribo yo. Dos líneas por pregunta, sin términos técnicos: como si se lo explicara a alguien que nunca programó.

**¿Para qué sirve una función? (usa el ejemplo de las sucursales de Don Pepe)**

_(escribe aquí tu respuesta)_

**¿Qué hace `return` y por qué quedó mal cuando lo puse dentro del `for`?**

_(escribe aquí tu respuesta)_

**¿Cuál es la diferencia entre `print` y `return`?**

_(escribe aquí tu respuesta)_

---

## 10. Cierre del día

```powershell
git add scripts/dia3_funciones.py docs/apuntes_dia3.md
git commit -m "Agrega Día 3: funciones con caso Supermercados Don Pepe"
git push
```

Y en el `README.md`, agregar a la bitácora:

```
- [Día 3: Funciones (def)](docs/apuntes_dia3.md)
```

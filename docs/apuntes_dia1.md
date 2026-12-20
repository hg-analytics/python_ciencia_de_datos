# Apuntes Día 1: Entorno, Git y GitHub

**Proyecto:** `python_ciencia_de_datos`
**Repositorio:** https://github.com/hg-analytics/python_ciencia_de_datos
**Sistema:** Windows + PowerShell dentro de VS Code
**Python:** 3.13.7 | **Git:** 2.50.0

---

## 1. Qué construí hoy

Dejé listo el "taller" donde voy a trabajar los próximos meses:

1. Una carpeta de proyecto con subcarpetas ordenadas.
2. Un **entorno virtual** limpio (sin NumPy ni Pandas todavía).
3. Un repositorio **Git** local con su primer commit.
4. Un repositorio en **GitHub** conectado y con el primer commit subido.

### Estructura de carpetas

| Carpeta      | Para qué sirve                     | Ejemplo en retail               |
| ------------ | ---------------------------------- | ------------------------------- |
| `data/`      | Datos de entrada                   | CSV de ventas de las tiendas    |
| `docs/`      | Mis apuntes en Markdown            | `apuntes_dia1.md`               |
| `notebooks/` | Cuadernos de Jupyter para explorar | Análisis exploratorio de ventas |
| `output/`    | Resultados que genero              | Reportes, gráficos              |
| `scripts/`   | Mis archivos `.py`                 | Limpieza de datos               |

---

## 2. Comandos que usé (y qué hace cada uno)

### Terminal (PowerShell)

| Comando               | Qué hace                                               |
| --------------------- | ------------------------------------------------------ |
| `mkdir nombre`        | Crea una carpeta                                       |
| `pwd`                 | Muestra en qué carpeta estoy parado                    |
| `cd carpeta`          | Entra a una carpeta                                    |
| `ls`                  | Lista lo que hay en la carpeta actual                  |
| `ls -Force`           | Lo mismo, pero incluye carpetas ocultas (como `.venv`) |
| `Get-Content archivo` | Muestra el contenido de un archivo                     |

### Entorno virtual

| Comando                        | Qué hace                                       |
| ------------------------------ | ---------------------------------------------- |
| `py -m venv .venv`             | Crea la "cajita" aislada de librerías          |
| `.\.venv\Scripts\Activate.ps1` | Entra a la cajita (aparece `(.venv)` en verde) |
| `python --version`             | Versión de Python del entorno                  |
| `pip list`                     | Librerías instaladas en el entorno             |

**Para qué sirve:** cada proyecto tiene sus propias versiones de las librerías. Si un proyecto de ventas de retail usa una versión de Pandas y otro de logística usa otra, no se rompen entre sí.

### Git

| Comando                                | Qué hace                                                         |
| -------------------------------------- | ---------------------------------------------------------------- |
| `git --version`                        | Comprueba que Git está instalado                                 |
| `git config --global user.name "..."`  | Guarda mi nombre en Git                                          |
| `git config --global user.email "..."` | Guarda mi correo (el mismo de GitHub)                            |
| `git init`                             | Convierte la carpeta en un repositorio Git                       |
| `git status`                           | Dice qué ve Git ahora mismo (**el que más voy a usar**)          |
| `git branch -M main`                   | Renombra la rama principal a `main`                              |
| `git add archivo`                      | Mete el archivo en la "caja" del próximo guardado                |
| `git commit -m "mensaje"`              | Cierra la caja y guarda la "foto" con una etiqueta               |
| `git remote add origin URL`            | Le presenta a Git su casa en GitHub (apodo `origin`)             |
| `git remote -v`                        | Lista las direcciones remotas (`fetch` = traer, `push` = enviar) |
| `git push -u origin main`              | Sube mis commits a GitHub y recuerda el destino                  |

---

## 3. Las zonas de Git

```
Mi carpeta  ──git add──▶  La caja  ──git commit──▶  Historial local  ──git push──▶  GitHub
(donde edito)          (preparado)               (guardado en mi PC)          (copia en internet)
```

**Ciclo que voy a repetir cientos de veces:**

```
editar archivo → git add → git commit → git push
```

`git status` me dice en qué zona está cada archivo.

---

## 4. El `.gitignore` de mi proyecto

Archivo de texto que le dice a Git qué **no** subir nunca:

```
# Entorno virtual (cada computador crea el suyo)
.venv/

# Archivos temporales que Python genera solo
__pycache__/
*.pyc

# Checkpoints automaticos de Jupyter
.ipynb_checkpoints/

# Claves y contrasenas (nunca se suben)
.env

# Datos: pesan mucho y pueden ser privados
*.csv
```

**Por qué importa:** en un caso de salud, el historial de un paciente nunca debe terminar en un repositorio público. En retail, un CSV de clientes tiene datos personales. El `.gitignore` es la red de seguridad.

---

## 5. Errores que me salieron y qué aprendí

| Error                                                    | Causa                                                        | Lección                                                                                                             |
| -------------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- |
| `python -m venv` dio un mensaje sobre Microsoft Store    | Fuera del entorno, `python` en mi PC es un atajo a la tienda | Fuera del entorno uso **`py`**. Dentro del entorno, `python` funciona normal                                        |
| `ls Force` → "no existe la ruta"                         | Faltó el guion: `Force` se leyó como nombre de carpeta       | Las opciones llevan guion: `ls -Force`                                                                              |
| `git config -- global` → `fatal: not in a git directory` | Espacio entre `--` y `global`                                | `--global` va **pegado**. Además, aún no había hecho `git init`                                                     |
| `.gitignore` con `@'` y `'@` adentro                     | Pegué en el editor las "tapas" de un comando de la terminal  | Lo que va en la terminal y lo que va en un archivo son cosas distintas. Siempre releer el archivo con `Get-Content` |
| `git status` no mostró `.venv`                           | Python 3.13 crea un `.gitignore` propio dentro de `.venv`    | No todo lo que espero ver aparece: verificar antes de asumir                                                        |

---

## 6. Datos del día

- Primer commit: `f6cbec9` — "Agrega .gitignore inicial"
- Rama: `main` (la de GitHub; Git traía `master` por defecto)
- El `Set-ExecutionPolicy` que ejecuta VS Code al abrir la terminal es VS Code activando mi entorno automáticamente.

---

## 7. Con mis palabras _(completar a mano)_

> Esta sección la escribo yo. Lo que explico con mis palabras es lo que realmente recuerdo.

**¿Por qué `.venv` no se sube a GitHub, y cómo recupera otra persona mis librerías?**

No subo .venv porque es un entorno local pesado y dependiente del sistema operativo o versión de Python; para replicarlo subo requirements.txt o un lockfile, y la otra persona crea su entorno y corre pip install -r requirements.txt.

Un lockfile es un archivo autogenerado que fija las versiones exactas de todas las dependencias —directas e indirectas— para garantizar instalaciones idénticas y reproducibles en cualquier equipo.

**¿Qué diferencia hay entre `git add` y `git commit`?**

git add selecciona y prepara los cambios en el staging area para el próximo guardado; git commit consolida esa preparación como una versión permanente en el historial del repositorio.

**Si una variable es una etiqueta, ¿qué pasa cuando pego dos etiquetas al mismo objeto?**

Cuando dos variables apuntan al mismo objeto en Python, si lo modificas por dentro se nota en ambas, pero si reasignas una con = solo mueves esa etiqueta; por ejemplo, con a = ["pan", "leche"] y b = a, b.append("queso") cambia a a y b, mientras que b = ["agua"] solo mueve b y deja a igual, y con x = 10, y = x, y = 20, x sigue en 10.

---



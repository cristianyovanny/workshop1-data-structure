# Matriz Binaria 100k × 100k

Programa en Python que genera una matriz de **100.000 × 100.000** entradas de ceros y unos, la almacena en disco como archivo binario (`.bin`) y la convierte a texto (`.txt`).

---

## Requisitos técnicos

### Hardware mínimo

| Componente | Mínimo | Recomendado |
|---|---|---|
| RAM | 4 GB disponibles | 8–16 GB |
| Disco libre | 30 GB | 50 GB (`.bin` ~9.3 GB + `.txt` ~20 GB) |
| CPU | cualquier x86-64 | 4+ núcleos (para paralelismo) |
| Tipo de disco | HDD | SSD (escritura mucho más rápida) |

> El programa usa escritura por bloques, por lo que **no necesita cargar los 9.3 GB en RAM de una vez**. Con `CHUNK = 2_000` y `WORKERS = 4` el consumo máximo de RAM es ~800 MB.

### Software

| Requisito | Versión mínima | Versión recomendada |
|---|---|---|
| Python | 3.6 | 3.9+ |
| NumPy | 1.17 | 1.24+ |

---

## Instalación

### 1. Clonar o descargar el proyecto

```bash
git clone <url-del-repositorio>
cd <carpeta-del-proyecto>
```

O simplemente descargar el archivo `matriz_optimizado.py`.

### 2. Crear entorno virtual (opcional pero recomendado)

```bash
python -m venv venv

# Activar en Linux/macOS
source venv/bin/activate

# Activar en Windows
venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install numpy
```

Verificar instalación:

```bash
python --version
python -c "import numpy; print(numpy.__version__)"
```

---

## Configuración

Antes de ejecutar, ajusta estas variables al inicio del archivo `matriz_optimizado.py`:

```python
ARCHIVO_BIN = "matriz.bin"   # nombre del archivo binario de salida
ARCHIVO_TXT = "matriz.txt"   # nombre del archivo de texto de salida
SHAPE       = (100_000, 100_000)  # dimensiones de la matriz
CHUNK       = 2_000           # filas procesadas por bloque (↓ = menos RAM, ↑ = más rápido)
WORKERS     = 4               # hilos paralelos (ajustar según núcleos del CPU)
```

### ¿Cuántos WORKERS usar?

Ejecuta este comando para saber cuántos núcleos tiene tu CPU:

```bash
python -c "import os; print(os.cpu_count())"
```

Usa ese número o la mitad si quieres dejar recursos para el sistema operativo.

### ¿Cómo reducir el uso de RAM?

Baja el valor de `CHUNK` y `WORKERS`:

| RAM disponible | CHUNK recomendado | WORKERS recomendado | RAM usada aprox. |
|---|---|---|---|
| 2 GB | 500 | 2 | ~100 MB |
| 4 GB | 1_000 | 2 | ~200 MB |
| 8 GB | 2_000 | 4 | ~800 MB |
| 16 GB+ | 5_000 | 8 | ~4 GB |

---

## Ejecución

```bash
python matriz_optimizado.py
```

### Salida esperada en consola

```
Creando matriz.bin en paralelo...
  Progreso: 100.0%
✓ .bin creado: 9.31 GB

Leyendo matriz.bin...
Fila 0 (primeros 20)        : [0 1 1 0 0 1 0 1 1 0 1 0 1 1 0 0 1 0 1 1]
Columna 0 (primeros 20)     : [0 1 0 1 1 0 1 0 0 1 1 0 1 0 0 1 0 1 1 0]
Celda [500, 300]            : 1
Bloque 5x5:
 [[0 1 0 1 0]
  [1 0 1 0 1]
  [0 1 1 0 1]
  [1 0 0 1 0]
  [0 1 0 0 1]]
Total 1s    : 4,999,987,432
Proporción  : 0.5000

Convirtiendo a matriz.txt...
  Progreso: 100.0%
✓ .txt creado: 19.99 GB
```

---

## Archivos generados

| Archivo | Tamaño aprox. | Descripción |
|---|---|---|
| `matriz.bin` | ~9.31 GB | Archivo binario, 1 byte por valor (uint8) |
| `matriz.txt` | ~19–20 GB | Texto plano, valores separados por espacios |

---

## Tiempos de ejecución estimados

> [Inferencia] Basado en velocidades típicas de hardware.

| Fase | SSD NVMe | SSD SATA | HDD |
|---|---|---|---|
| Crear `.bin` | 2–5 min | 15–25 min | 50–90 min |
| Convertir a `.txt` | 5–10 min | 30–50 min | 2–4 horas |

---

## Cómo leer el archivo `.bin` posteriormente

```python
import numpy as np

m = np.memmap("matriz.bin", dtype=np.uint8, mode="r", shape=(100_000, 100_000))

print(m[0, :20])       # primeros 20 valores de la fila 0
print(m[500, 300])     # valor en fila 500, columna 300
print(m[0:5, 0:5])     # submatriz 5x5
```

---

## Estructura del proyecto

```
proyecto/
│
├── matriz_optimizado.py   # script principal
├── README.md              # este archivo
├── matriz.bin             # generado al ejecutar (~9.31 GB)
└── matriz.txt             # generado al ejecutar (~20 GB)
```

---

## Solución de errores comunes

### `_ArrayMemoryError: Unable to allocate X GiB`
**Causa:** No hay suficiente RAM disponible.  
**Solución:** Reducir `CHUNK` y `WORKERS` en la configuración.

### `OSError: [Errno 28] No space left on device`
**Causa:** No hay suficiente espacio en disco.  
**Solución:** Liberar al menos 30 GB antes de ejecutar.

### `ModuleNotFoundError: No module named 'numpy'`
**Causa:** NumPy no está instalado.  
**Solución:**
```bash
pip install numpy
```
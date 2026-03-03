import numpy as np
import os
from concurrent.futures import ThreadPoolExecutor

ARCHIVO_BIN = "matriz.bin"
ARCHIVO_TXT = "matriz.txt"
SHAPE       = (100_000, 100_000)
CHUNK       = 2_000        # filas por bloque (~190 MB RAM máximo)
WORKERS     = 4            # hilos paralelos (ajusta según tus núcleos de CPU)

# ─────────────────────────────
#  CREAR .BIN (paralelo)
# ─────────────────────────────
print("Creando matriz.bin en paralelo...")
fp = np.memmap(ARCHIVO_BIN, dtype=np.uint8, mode="w+", shape=SHAPE)

def escribir_bloque(i):
    rng = np.random.default_rng()                                    # RNG más rápido
    fp[i:i+CHUNK, :] = rng.integers(0, 2, size=(CHUNK, SHAPE[1]), dtype=np.uint8)

rangos = list(range(0, SHAPE[0], CHUNK))

with ThreadPoolExecutor(max_workers=WORKERS) as ex:
    for n, _ in enumerate(ex.map(escribir_bloque, rangos), 1):
        print(f"\r  Progreso: {n / len(rangos) * 100:.1f}%", end="", flush=True)

fp.flush()
del fp
print(f"\r✓ .bin creado: {os.path.getsize(ARCHIVO_BIN) / 1e9:.2f} GB")

# ─────────────────────────────
#  LEER .BIN
# ─────────────────────────────
print("\nLeyendo matriz.bin...")
m = np.memmap(ARCHIVO_BIN, dtype=np.uint8, mode="r", shape=SHAPE)

print("Fila 0 (primeros 20)        :", m[0, :20])
print("Columna 0 (primeros 20)     :", m[:20, 0])
print("Celda [500, 300]            :", m[500, 300])
print("Bloque 5x5:\n", m[0:5, 0:5])

total_unos = sum(int(m[i:i+CHUNK, :].sum()) for i in range(0, SHAPE[0], CHUNK))
print(f"Total 1s    : {total_unos:,}")
print(f"Proporción  : {total_unos / (SHAPE[0] * SHAPE[1]):.4f}")

# ─────────────────────────────
#  CONVERTIR .BIN → .TXT
# ─────────────────────────────
print("\nConvirtiendo a matriz.txt...")

# Tabla de traducción: byte 0 → b"0", byte 1 → b"1"
tabla = np.frombuffer(b"01", dtype=np.uint8)

with open(ARCHIVO_TXT, "wb") as f:                                   # modo binario = más rápido
    for i in range(0, SHAPE[0], CHUNK):
        bloque = m[i:i+CHUNK, :]                                     # (CHUNK, 100_000) uint8
        chars  = tabla[bloque]                                        # mapea 0→'0', 1→'1'
        # insertar espacio entre columnas y newline al final de cada fila
        separado = np.hstack([
            chars,
            np.full((chars.shape[0], 1), ord('\n'), dtype=np.uint8)
        ])
        # intercalar espacios entre columnas
        with_spaces = np.repeat(separado, 2, axis=1)
        with_spaces[:, 1::2] = ord(' ')
        with_spaces[:, -1]   = ord('\n')
        f.write(with_spaces.tobytes())
        print(f"\r  Progreso: {i / SHAPE[0] * 100:.1f}%", end="", flush=True)

print(f"\r✓ .txt creado: {os.path.getsize(ARCHIVO_TXT) / 1e9:.2f} GB")
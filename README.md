# CORBD — Gestor de Múltiples Diccionarios

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white) ![Dependencies](https://img.shields.io/badge/Dependencias-Ninguna%20\(stdlib\)-2E9E6B) ![Platform](https://img.shields.io/badge/Plataforma-Windows%20CMD%20%7C%20PowerShell-0078D6)

**CORBD** es una aplicación de escritorio **monolítica y portable** escrita en un único archivo (`app.py`) usando exclusivamente módulos nativos de Python (`tkinter`, `json`, `os`). No requiere `pip install`, entornos virtuales ni carpetas adicionales: se copia el script, se ejecuta desde la CMD y funciona de inmediato.

---

## Tabla de contenidos

* [Características](#caracter%C3%ADsticas)
* [Requisitos](#requisitos)
* [Inicio rápido](#inicio-r%C3%A1pido)
* [Guía de uso](#gu%C3%ADa-de-uso)
* [Formato de datos JSON](#formato-de-datos-json)
* [Arquitectura interna](#arquitectura-interna)
* [Dataset de prueba (opcional)](#dataset-de-prueba-opcional)
* [Limitaciones conocidas](#limitaciones-conocidas)
* [Licencia](#licencia)

---

## Características

* **Portabilidad total:** un solo script (`app.py`) sin dependencias de terceros.
* **Múltiples diccionarios:** crea diccionarios independientes dentro de un mismo archivo JSON y alterna entre ellos desde el selector.
* **Correlativos autoincrementales (`+1`) y re-indexación:** al insertar datos se asigna el siguiente correlativo; al eliminar cualquiera, se valida y compacta automáticamente la secuencia `1..N` sin huecos.
* **Consulta con ventana de 11 posiciones:** muestra el contexto alrededor del registro buscado (`centro - 5` a `centro + 5`). Si no existe en el diccionario activo, realiza búsqueda cruzada en los demás.
* **Sugerencias en tiempo real:** filtra coincidencias mientras escribes y permite seleccionar o consultar con clic / doble clic.
* **Eliminación directa y menú contextual flotante:** clic o clic derecho sobre cualquier dato (en la ventana de 11 posiciones o en el árbol) para **Copiar dato** o **Eliminar dato**, además del botón **Eliminar seleccionado**.
* **Dashboard y gráfica de barras con zoom:** muestra el total de diccionarios (`CORBD`), el total global de registros, resumen por diccionario y barras con zoom (`Ctrl + Rueda`, `+`, `-`, `1:1`).
* **Gráfico de árbol emergente (`Árbol dict`):** ventana secundaria con toolbar funcional sincronizada que ordena los diccionarios en **columnas de hasta 20 diccionarios hacia abajo** para mantener el orden con volúmenes grandes.
* **Respaldo y cambio de base:** **Exportar JSON** guarda una copia del estado actual y **Cargar JSON** cambia la ruta activa a otro archivo `.json`.
* **4 temas integrados:** `Azul Oscuro`, `Esmeralda Oscuro`, `Grafito` y `Océano Claro`.

---

## Requisitos

* **Python 3.x** con soporte estándar de `tkinter` (incluido en el instalador oficial de Python en Windows).

---

## Inicio rápido

1. Descarga o clona `app.py` en la carpeta que prefieras.
2. Abre la CMD o PowerShell en esa carpeta.
3. Ejecuta:

```cmd
python app.py
```

Al iniciar por primera vez, si no existe `datos.json` en la carpeta actual, el script lo crea automáticamente con la estructura base `{"general": {}}`.

---

## Guía de uso

### Barra de herramientas (Toolbar)

| Botón | Acción |
| :--- | :--- |
| **Crear dict** | Crea un nuevo diccionario usando el nombre escrito en `Nombre nuevo dict`. |
| **Guardar** | Inserta el dato del campo `Ingresar dato (+1)` en el diccionario activo con su correlativo. |
| **Eliminar** | Elimina el dato exacto escrito en `Eliminar específico` y re-indexa correlativos. |
| **Eliminar todo** | Vacía todos los registros del diccionario activo (pide confirmación). |
| **Consultar** | Muestra la ventana de 11 posiciones centrada en el dato consultado. |
| **Exportar JSON** | Guarda una copia normalizada del estado actual en la ruta que elijas. |
| **Cargar JSON** | Abre otro archivo `.json`, normaliza sus correlativos y lo convierte en la base activa. |
| **Árbol dict** | Abre la ventana emergente con el gráfico de árbol ordenado en columnas de 20 diccionarios. |
| **Tema** | Cambia la paleta de colores de toda la interfaz en tiempo real. |

### Controles rápidos

* **Enter** en `Nombre nuevo dict` → Crear diccionario.
* **Enter** en `Ingresar dato (+1)` → Guardar dato.
* **Enter** en `Eliminar específico` → Eliminar dato.
* **Enter** en `Consultar dato` → Consultar dato.
* **Ctrl + Rueda del ratón** sobre la gráfica de barras → Zoom in / out.
* **Clic / Clic derecho** sobre un registro (ventana de 11 posiciones o árbol) → Menú flotante con **Copiar dato** y **Eliminar dato**.

---

## Formato de datos JSON

El archivo JSON utiliza un objeto raíz donde cada clave es el nombre de un diccionario y su valor es un diccionario `dato -> correlativo (int)`:

```json
{
  "general": {},
  "enero": {
    "REG-001": 1,
    "REG-002": 2,
    "REG-003": 3
  }
}
```

---

## Arquitectura interna

Todo reside en `app.py`, organizado en funciones puras y clases ligeras:

* **`cargar_todo` / `guardar_todo`:** lectura y escritura en JSON usando `RUTA_JSON`.
* **`crear_generador_correlativo`:** closure que mantiene el contador autoincremental por diccionario.
* **`validar_y_actualizar_correlativos`:** detecta huecos o desfases tras eliminaciones y re-indexa secuencialmente desde `1`.
* **`obtener_ventana_11`:** calcula el rango de 11 posiciones (`centro - 5` a `centro + 5`).
* **`buscar_en_otros_diccionarios`:** realiza búsqueda cruzada cuando un dato no está en el diccionario activo.
* **`TablaScrollable`:** componente reutilizable de tabla con scroll vertical por rueda del ratón.
* **`MenuOpcionesSeleccion`:** ventana flotante sin bordes (`Toplevel`) para acciones rápidas de copiar y eliminar.
* **`VentanaArbolDiccionarios`:** vista emergente en árbol agrupada en columnas de máximo 20 diccionarios.
* **`App`:** clase principal que integra UI, eventos, temas, gráfica con zoom y sincronización de ventanas.

---

## Dataset de prueba (opcional)

Si quieres probar el rendimiento y el árbol con **100 diccionarios × 2,000 datos** (200,000 registros), crea y ejecuta este script temporal:

```python
import json

data = {
    f"dict_{d:03d}": {f"dato_{d:03d}_{i:04d}": i for i in range(1, 2001)}
    for d in range(1, 101)
}
with open("prueba_100x2000.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)
```

Luego usa **Cargar JSON** en la toolbar y selecciona `prueba_100x2000.json`.

---

## Limitaciones conocidas

* **Rendimiento visual en el árbol:** para mantener fluidez con cientos de miles de registros en un `Canvas` de Tkinter, cada diccionario muestra hasta **8 datos visibles** (`... +N datos más`) y se agrupa en columnas de hasta **20 diccionarios**.
* **Ruta activa en memoria:** al usar **Cargar JSON**, la variable global `RUTA_JSON` cambia al archivo seleccionado durante esa sesión.
* **Geometría fija:** la ventana principal está configurada en `1360x660` no redimensionable.

---

## Licencia

Este proyecto se distribuye bajo la licencia **MIT**. Puedes usarlo, modificarlo y compartirlo libremente.
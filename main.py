import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox

# Carpeta actual desde donde se abrió la CMD
RUTA_JSON = os.path.join(os.getcwd(), "datos.json")

TEMAS = {
    "Azul Oscuro": {
        "bg_oscuro": "#0B192C",
        "bg_panel": "#122640",
        "bg_dashboard": "#0E2038",
        "bg_fila_par": "#132946",
        "bg_fila_impar": "#0F223A",
        "bg_fila_activa": "#1D4475",
        "bg_input": "#1E3A5F",
        "bg_input_verde": "#174634",
        "borde_input_verde": "#2E9E6B",
        "bg_input_rojo": "#4B1C24",
        "borde_input_rojo": "#C94A5A",
        "bg_boton": "#16325B",
        "bg_boton_activo": "#254E8A",
        "bg_lista": "#0F223A",
        "bg_seleccion": "#2B5B9E",
        "fg_claro": "#E6F1FF",
        "fg_suave": "#9BB8DC",
        "fg_acento": "#7CC6FE",
        "barra_normal": "#2B6CB0",
        "barra_activa": "#63B3ED",
        "borde_input": "#3A6EA5",
        "foco_input": "#5AA9E6",
    },
    "Esmeralda Oscuro": {
        "bg_oscuro": "#091E1A",
        "bg_panel": "#102E28",
        "bg_dashboard": "#0C2520",
        "bg_fila_par": "#12332C",
        "bg_fila_impar": "#0D2722",
        "bg_fila_activa": "#1A5246",
        "bg_input": "#18463C",
        "bg_input_verde": "#144D36",
        "borde_input_verde": "#34B87A",
        "bg_input_rojo": "#4C1D24",
        "borde_input_rojo": "#D05363",
        "bg_boton": "#133C33",
        "bg_boton_activo": "#1F5E50",
        "bg_lista": "#0D2722",
        "bg_seleccion": "#236B5B",
        "fg_claro": "#E8FFF9",
        "fg_suave": "#9AD4C5",
        "fg_acento": "#64DFBF",
        "barra_normal": "#238C74",
        "barra_activa": "#56CFE1",
        "borde_input": "#2E7D6B",
        "foco_input": "#48BFE3",
    },
    "Grafito": {
        "bg_oscuro": "#121417",
        "bg_panel": "#1B1F24",
        "bg_dashboard": "#161A1E",
        "bg_fila_par": "#1E2329",
        "bg_fila_impar": "#181C21",
        "bg_fila_activa": "#2D3642",
        "bg_input": "#272E37",
        "bg_input_verde": "#1A3B2E",
        "borde_input_verde": "#38A169",
        "bg_input_rojo": "#3F1D24",
        "borde_input_rojo": "#C53030",
        "bg_boton": "#222831",
        "bg_boton_activo": "#364150",
        "bg_lista": "#181C21",
        "bg_seleccion": "#3B4859",
        "fg_claro": "#F1F5F9",
        "fg_suave": "#A8B3C2",
        "fg_acento": "#90CDF4",
        "barra_normal": "#4A5568",
        "barra_activa": "#718096",
        "borde_input": "#4A5568",
        "foco_input": "#90CDF4",
    },
    "Océano Claro": {
        "bg_oscuro": "#DCEBFA",
        "bg_panel": "#EDF5FC",
        "bg_dashboard": "#E3EFFB",
        "bg_fila_par": "#EBF4FD",
        "bg_fila_impar": "#F5FAFF",
        "bg_fila_activa": "#BFD9F5",
        "bg_input": "#C8E0F8",
        "bg_input_verde": "#CBEEDB",
        "borde_input_verde": "#2F9E66",
        "bg_input_rojo": "#FAD2D7",
        "borde_input_rojo": "#C93B4B",
        "bg_boton": "#B5D3F2",
        "bg_boton_activo": "#9AC2EC",
        "bg_lista": "#F5FAFF",
        "bg_seleccion": "#A9CCF0",
        "fg_claro": "#0F2537",
        "fg_suave": "#3B5B78",
        "fg_acento": "#0B5FA5",
        "barra_normal": "#2B7BBA",
        "barra_activa": "#0B5FA5",
        "borde_input": "#7FAEDB",
        "foco_input": "#1E6BB8",
    },
}


def crear_generador_correlativo(inicio=0):
    _correlativo = inicio

    def siguiente():
        nonlocal _correlativo
        _correlativo += 1
        return _correlativo

    return siguiente


def cargar_todo(ruta=None):
    objetivo = ruta or RUTA_JSON
    if not os.path.exists(objetivo):
        inicial = {"general": {}}
        with open(objetivo, "w", encoding="utf-8") as f:
            json.dump(inicial, f, ensure_ascii=False, indent=2)
        return inicial

    with open(objetivo, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, dict) or not data:
        data = {"general": {}}
        guardar_todo(data, objetivo)
    return data


def guardar_todo(data, ruta=None):
    objetivo = ruta or RUTA_JSON
    with open(objetivo, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def validar_y_actualizar_correlativos(data: dict) -> dict:
    if not data:
        return {}

    ordenados = sorted(data.items(), key=lambda item: item[1])

    necesita_actualizar = ordenados[0][1] != 1
    if not necesita_actualizar:
        for i in range(len(ordenados) - 1):
            _, corr_actual = ordenados[i]
            _, corr_siguiente = ordenados[i + 1]
            if (corr_siguiente - corr_actual) != 1:
                necesita_actualizar = True
                break

    if not necesita_actualizar:
        return data

    actualizado = {}
    for idx, (clave, _) in enumerate(ordenados, start=1):
        actualizado[clave] = idx

    return actualizado


def obtener_ventana_11(data: dict, dato_consultado: str):
    if dato_consultado not in data:
        return None, None

    correlativo_to_dato = {v: k for k, v in data.items()}
    centro = data[dato_consultado]
    rango = list(range(centro - 5, centro + 6))

    resultado = []
    for idx_pos, pos in enumerate(rango, start=1):
        existe = pos in correlativo_to_dato
        val = correlativo_to_dato[pos] if existe else "(vacío)"
        corr_str = str(pos) if existe else "-"
        resultado.append((idx_pos, pos, val, corr_str, existe))
    return centro, resultado


def buscar_en_otros_diccionarios(todo: dict, dict_actual: str, dato: str):
    encontrados = []
    for nombre_dict, subdict in todo.items():
        if nombre_dict != dict_actual and isinstance(subdict, dict) and dato in subdict:
            encontrados.append((nombre_dict, subdict[dato]))
    return encontrados


class TablaScrollable:
    """Contenedor tipo tabla con scroll vertical por rueda del ratón sin barras visibles innecesarias."""

    def __init__(self, parent, tema: dict, alto_fijo=None):
        self.outer = tk.Frame(
            parent,
            bg=tema["bg_lista"],
            highlightbackground=tema["borde_input"],
            highlightthickness=1,
        )
        if alto_fijo is not None:
            self.outer.config(height=alto_fijo)
            self.outer.pack_propagate(False)

        self.canvas = tk.Canvas(
            self.outer,
            bg=tema["bg_lista"],
            highlightthickness=0,
            bd=0,
            height=alto_fijo if alto_fijo is not None else 120,
        )
        self.canvas.pack(fill="both", expand=True)

        self.inner = tk.Frame(self.canvas, bg=tema["bg_lista"])
        self.window_id = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")

        self.inner.bind("<Configure>", self._on_inner_configure)
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        for widget in (self.outer, self.canvas, self.inner):
            widget.bind("<Enter>", self._bind_wheel)
            widget.bind("<Leave>", self._unbind_wheel)

    def aplicar_tema(self, tema: dict):
        self.outer.config(bg=tema["bg_lista"], highlightbackground=tema["borde_input"])
        self.canvas.config(bg=tema["bg_lista"])
        self.inner.config(bg=tema["bg_lista"])

    def _on_inner_configure(self, event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(self.window_id, width=event.width)

    def _on_mousewheel(self, event):
        if self.canvas.bbox("all") is None:
            return
        paso = int(-1 * (event.delta / 120)) if event.delta else 0
        if paso == 0 and hasattr(event, "num"):
            paso = -1 if event.num == 4 else 1
        if paso != 0:
            self.canvas.yview_scroll(paso, "units")

    def _bind_wheel(self, event=None):
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)

    def _unbind_wheel(self, event=None):
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")

    def bind_wheel_recursivo(self, widget):
        widget.bind("<Enter>", self._bind_wheel)
        widget.bind("<Leave>", self._unbind_wheel)
        for child in widget.winfo_children():
            self.bind_wheel_recursivo(child)

    def limpiar(self):
        for widget in self.inner.winfo_children():
            widget.destroy()
        self.canvas.yview_moveto(0)


class MenuOpcionesSeleccion:
    """Lista emergente flotante estilo selección de texto con acciones de Copiar y Eliminar."""

    def __init__(self, root, tema: dict):
        self.root = root
        self.tema = tema
        self.popup = tk.Toplevel(root)
        self.popup.withdraw()
        self.popup.overrideredirect(True)
        self.popup.attributes("-topmost", True)

        self.marco = tk.Frame(
            self.popup,
            highlightthickness=1,
            padx=4,
            pady=4,
        )
        self.marco.pack(fill="both", expand=True)

        self.lbl_info = tk.Label(
            self.marco,
            text="",
            font=("Segoe UI", 8, "bold"),
            anchor="w",
            padx=8,
            pady=4,
        )
        self.lbl_info.pack(fill="x")

        self.btn_copiar = tk.Button(
            self.marco,
            text="Copiar dato",
            relief="flat",
            anchor="w",
            padx=10,
            pady=5,
            cursor="hand2",
            font=("Segoe UI", 9),
        )
        self.btn_copiar.pack(fill="x", pady=(2, 2))

        self.btn_eliminar = tk.Button(
            self.marco,
            text="Eliminar dato",
            relief="flat",
            anchor="w",
            padx=10,
            pady=5,
            cursor="hand2",
            font=("Segoe UI", 9, "bold"),
        )
        self.btn_eliminar.pack(fill="x", pady=(0, 2))

        self.btn_cerrar = tk.Button(
            self.marco,
            text="Cancelar",
            relief="flat",
            anchor="w",
            padx=10,
            pady=4,
            cursor="hand2",
            font=("Segoe UI", 8),
            command=self.ocultar,
        )
        self.btn_cerrar.pack(fill="x")

        self.aplicar_tema(tema)

    def aplicar_tema(self, tema: dict):
        self.tema = tema
        self.popup.configure(bg=tema["borde_input"])
        self.marco.config(bg=tema["bg_panel"], highlightbackground=tema["borde_input"])
        self.lbl_info.config(bg=tema["bg_dashboard"], fg=tema["fg_acento"])
        self.btn_copiar.config(
            bg=tema["bg_boton"],
            fg=tema["fg_claro"],
            activebackground=tema["bg_boton_activo"],
            activeforeground=tema["fg_claro"],
        )
        self.btn_eliminar.config(
            bg=tema["bg_input_rojo"],
            fg=tema["fg_claro"],
            activebackground=tema["borde_input_rojo"],
            activeforeground=tema["fg_claro"],
        )
        self.btn_cerrar.config(
            bg=tema["bg_lista"],
            fg=tema["fg_suave"],
            activebackground=tema["bg_seleccion"],
            activeforeground=tema["fg_claro"],
        )

    def mostrar(self, x_root: int, y_root: int, nombre_dict: str, dato: str, on_copiar, on_eliminar):
        self.lbl_info.config(text=f'[{nombre_dict}] "{dato}"')
        self.btn_copiar.config(command=lambda: self._ejecutar(on_copiar, nombre_dict, dato))
        self.btn_eliminar.config(command=lambda: self._ejecutar(on_eliminar, nombre_dict, dato))

        self.popup.update_idletasks()
        w = self.popup.winfo_reqwidth()
        h = self.popup.winfo_reqheight()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        pos_x = min(max(x_root, 8), max(sw - w - 8, 8))
        pos_y = min(max(y_root, 8), max(sh - h - 8, 8))
        self.popup.geometry(f"+{pos_x}+{pos_y}")
        self.popup.deiconify()
        self.popup.lift()

    def _ejecutar(self, callback, nombre_dict: str, dato: str):
        self.ocultar()
        callback(nombre_dict, dato)

    def ocultar(self):
        if self.popup.winfo_exists():
            self.popup.withdraw()


class VentanaArbolDiccionarios:
    """Ventana emergente con gráfico de árbol ordenado en columnas de hasta 20 diccionarios."""

    MAX_DICTS_POR_COLUMNA = 20
    MAX_DATOS_VISIBLES_POR_DICT = 8

    def __init__(self, app: "App"):
        self.app = app
        self.tema = app.tema
        self.win = tk.Toplevel(app.root)
        self.win.title("Gráfico de Árbol - Diccionarios y Datos (Bloques de 20)")
        self.win.geometry("1240x720")
        self.win.protocol("WM_DELETE_WINDOW", self._cerrar)

        self.botones_toolbar = []
        self._construir_toolbar()

        self.cuerpo = tk.Frame(self.win, padx=10, pady=8)
        self.cuerpo.pack(fill="both", expand=True)

        self.cabecera = tk.Frame(self.cuerpo, padx=10, pady=6, highlightthickness=1)
        self.cabecera.pack(fill="x", pady=(0, 8))

        self.lbl_titulo = tk.Label(
            self.cabecera,
            text="ÁRBOL ORDENADO (MÁX. 20 DICCIONARIOS HACIA ABAJO POR COLUMNA)",
            font=("Segoe UI", 10, "bold"),
            anchor="w",
        )
        self.lbl_titulo.pack(side="left")

        self.lbl_ayuda = tk.Label(
            self.cabecera,
            text="Clic o clic derecho sobre un dato para Copiar / Eliminar",
            font=("Segoe UI", 8),
            anchor="e",
        )
        self.lbl_ayuda.pack(side="right")

        self.marco_canvas = tk.Frame(self.cuerpo, highlightthickness=1)
        self.marco_canvas.pack(fill="both", expand=True)

        self.v_scroll = tk.Scrollbar(self.marco_canvas, orient="vertical")
        self.v_scroll.pack(side="right", fill="y")

        self.h_scroll = tk.Scrollbar(self.marco_canvas, orient="horizontal")
        self.h_scroll.pack(side="bottom", fill="x")

        self.canvas = tk.Canvas(
            self.marco_canvas,
            highlightthickness=0,
            yscrollcommand=self.v_scroll.set,
            xscrollcommand=self.h_scroll.set,
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        self.v_scroll.config(command=self.canvas.yview)
        self.h_scroll.config(command=self.canvas.xview)

        self.canvas.bind("<Enter>", self._bind_wheel)
        self.canvas.bind("<Leave>", self._unbind_wheel)

        self.aplicar_tema(self.tema)
        self.refrescar()

    def _construir_toolbar(self):
        self.toolbar = tk.Frame(self.win, bd=1, relief="flat", padx=8, pady=6)
        self.toolbar.pack(fill="x")

        acciones = [
            ("Crear dict", self.app.crear_dict),
            ("Guardar", self.app.guardar),
            ("Eliminar", self.app.eliminar_especifico),
            ("Eliminar todo", self.app.eliminar_todo),
            ("Consultar", self.app.consultar),
            ("Exportar JSON", self.app.exportar_json),
            ("Cargar JSON", self.app.cargar_json),
            ("Refrescar árbol", self.refrescar),
        ]
        for texto, cmd in acciones:
            btn = tk.Button(
                self.toolbar,
                text=texto,
                width=12,
                command=cmd,
                relief="flat",
                cursor="hand2",
            )
            btn.pack(side="left", padx=(0, 6))
            self.botones_toolbar.append(btn)

        self.lbl_tema = tk.Label(self.toolbar, text="Tema:", font=("Segoe UI", 9, "bold"))
        self.lbl_tema.pack(side="left", padx=(10, 6))

        self.menu_tema = tk.OptionMenu(self.toolbar, self.app.tema_actual, *TEMAS.keys())
        self.menu_tema.config(width=14, anchor="w", relief="flat", cursor="hand2")
        self.menu_tema.pack(side="left")

    def aplicar_tema(self, tema: dict):
        self.tema = tema
        self.win.configure(bg=tema["bg_oscuro"])
        self.toolbar.config(bg=tema["bg_panel"])
        self.cuerpo.config(bg=tema["bg_oscuro"])
        self.cabecera.config(bg=tema["bg_panel"], highlightbackground=tema["borde_input"])
        self.marco_canvas.config(bg=tema["bg_lista"], highlightbackground=tema["borde_input"])
        self.canvas.config(bg=tema["bg_lista"])

        self.lbl_titulo.config(bg=tema["bg_panel"], fg=tema["fg_acento"])
        self.lbl_ayuda.config(bg=tema["bg_panel"], fg=tema["fg_suave"])
        self.lbl_tema.config(bg=tema["bg_panel"], fg=tema["fg_claro"])

        for btn in self.botones_toolbar:
            btn.config(
                bg=tema["bg_boton"],
                fg=tema["fg_claro"],
                activebackground=tema["bg_boton_activo"],
                activeforeground=tema["fg_claro"],
            )

        self.menu_tema.config(
            bg=tema["bg_input"],
            fg=tema["fg_claro"],
            activebackground=tema["bg_boton_activo"],
            activeforeground=tema["fg_claro"],
            highlightbackground=tema["borde_input"],
        )
        self.menu_tema["menu"].config(
            bg=tema["bg_panel"],
            fg=tema["fg_claro"],
            activebackground=tema["bg_seleccion"],
            activeforeground=tema["fg_claro"],
        )

    def _on_mousewheel(self, event):
        if self.canvas.bbox("all") is None:
            return
        paso = int(-1 * (event.delta / 120)) if event.delta else 0
        if paso == 0 and hasattr(event, "num"):
            paso = -1 if event.num == 4 else 1
        if paso != 0:
            self.canvas.yview_scroll(paso * 4, "units")

    def _bind_wheel(self, event=None):
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)

    def _unbind_wheel(self, event=None):
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")

    def refrescar(self, todo: dict = None):
        if not self.win.winfo_exists():
            return
        if todo is None:
            todo = self.app._normalizar_todo(cargar_todo())

        c = self.canvas
        c.delete("all")

        all_dicts = list(todo.items())
        total_dicts = len(all_dicts)
        total_datos = sum(len(v) for _, v in all_dicts if isinstance(v, dict))

        if not all_dicts:
            c.create_text(
                250,
                160,
                text="Sin diccionarios",
                fill=self.tema["fg_suave"],
                font=("Segoe UI", 10),
            )
            c.configure(scrollregion=(0, 0, 500, 320))
            return

        # Dividir en columnas de máximo 20 diccionarios hacia abajo
        columnas = [
            all_dicts[i : i + self.MAX_DICTS_POR_COLUMNA]
            for i in range(0, len(all_dicts), self.MAX_DICTS_POR_COLUMNA)
        ]

        alto_fila = 20
        separacion_dict = 10
        ancho_columna_bloque = 440
        x_raiz = 95
        x_base_col = 290

        dict_activo = self.app.dict_actual.get()
        seleccion_actual = self.app._dato_seleccionado

        # Calcular altura máxima de una columna de hasta 20 diccionarios
        alturas_por_col = []
        for col in columnas:
            h_col = 30
            for _, subdict in col:
                n_items = len(subdict) if isinstance(subdict, dict) else 0
                mostrados = min(max(n_items, 1), self.MAX_DATOS_VISIBLES_POR_DICT + (1 if n_items > self.MAX_DATOS_VISIBLES_POR_DICT else 0))
                h_col += mostrados * alto_fila + separacion_dict
            alturas_por_col.append(h_col)

        altura_max = max(alturas_por_col) + 40
        y_raiz = max(altura_max / 2, 80)

        # Nodo raíz CORBD
        c.create_rectangle(
            x_raiz - 70,
            y_raiz - 24,
            x_raiz + 70,
            y_raiz + 24,
            fill=self.tema["bg_dashboard"],
            outline=self.tema["fg_acento"],
            width=2,
        )
        c.create_text(
            x_raiz,
            y_raiz - 7,
            text="CORBD",
            fill=self.tema["fg_acento"],
            font=("Segoe UI", 10, "bold"),
        )
        c.create_text(
            x_raiz,
            y_raiz + 9,
            text=f"{total_dicts} dicts • {total_datos} datos",
            fill=self.tema["fg_suave"],
            font=("Segoe UI", 7),
        )

        max_x = x_base_col + len(columnas) * ancho_columna_bloque + 60

        for idx_col, col in enumerate(columnas):
            x_col_inicio = x_base_col + idx_col * ancho_columna_bloque
            x_dict = x_col_inicio + 75
            x_datos = x_col_inicio + 180
            y_actual = 25

            rango_fin = min((idx_col + 1) * self.MAX_DICTS_POR_COLUMNA, total_dicts)
            rango_ini = idx_col * self.MAX_DICTS_POR_COLUMNA + 1
            c.create_text(
                x_dict,
                12,
                text=f"Columna {idx_col + 1} (Dicts {rango_ini}..{rango_fin})",
                fill=self.tema["fg_suave"],
                font=("Segoe UI", 8, "bold"),
            )

            for idx_en_col, (nombre_dict, subdict) in enumerate(col):
                idx_global = idx_col * self.MAX_DICTS_POR_COLUMNA + idx_en_col
                items = sorted(subdict.items(), key=lambda x: x[1]) if isinstance(subdict, dict) else []
                n_total_dict = len(items)
                hay_mas = n_total_dict > self.MAX_DATOS_VISIBLES_POR_DICT
                items_visibles = items[: self.MAX_DATOS_VISIBLES_POR_DICT]
                filas_bloque = max(len(items_visibles), 1) + (1 if hay_mas else 0)
                alto_bloque = filas_bloque * alto_fila
                y_centro_dict = y_actual + alto_bloque / 2

                es_dict_activo = nombre_dict == dict_activo

                # Conectar raíz hacia la columna de diccionarios
                c.create_line(
                    x_raiz + 70,
                    y_raiz,
                    x_dict - 62,
                    y_centro_dict,
                    fill=self.tema["fg_acento"] if es_dict_activo else self.tema["borde_input"],
                    width=2 if es_dict_activo else 1,
                )

                # Nodo Diccionario
                c.create_rectangle(
                    x_dict - 62,
                    y_centro_dict - 12,
                    x_dict + 62,
                    y_centro_dict + 12,
                    fill=self.tema["bg_fila_activa"] if es_dict_activo else self.tema["bg_panel"],
                    outline=self.tema["fg_acento"] if es_dict_activo else self.tema["borde_input"],
                    width=2 if es_dict_activo else 1,
                )
                etiqueta_d = nombre_dict if len(nombre_dict) <= 14 else nombre_dict[:12] + ".."
                c.create_text(
                    x_dict,
                    y_centro_dict - 3,
                    text=etiqueta_d,
                    fill=self.tema["fg_claro"],
                    font=("Segoe UI", 7, "bold"),
                )
                c.create_text(
                    x_dict,
                    y_centro_dict + 6,
                    text=f"({n_total_dict})",
                    fill=self.tema["fg_acento"] if es_dict_activo else self.tema["fg_suave"],
                    font=("Segoe UI", 6),
                )

                if not items_visibles:
                    c.create_line(
                        x_dict + 62,
                        y_centro_dict,
                        x_datos,
                        y_centro_dict,
                        fill=self.tema["borde_input"],
                        dash=(2, 2),
                    )
                    c.create_text(
                        x_datos + 6,
                        y_centro_dict,
                        text="(vacío)",
                        anchor="w",
                        fill=self.tema["fg_suave"],
                        font=("Segoe UI", 7, "italic"),
                    )
                else:
                    for i_item, (dato, corr) in enumerate(items_visibles):
                        y_nodo = y_actual + i_item * alto_fila + alto_fila / 2
                        es_sel = (
                            seleccion_actual is not None
                            and seleccion_actual[0] == nombre_dict
                            and seleccion_actual[1] == dato
                        )

                        c.create_line(
                            x_dict + 62,
                            y_centro_dict,
                            x_datos,
                            y_nodo,
                            fill=self.tema["fg_acento"] if es_sel else self.tema["borde_input"],
                            width=2 if es_sel else 1,
                        )

                        texto_nodo = f"#{corr} • {dato}"
                        if len(texto_nodo) > 26:
                            texto_nodo = texto_nodo[:24] + ".."
                        ancho_pill = max(len(texto_nodo) * 6 + 14, 95)
                        max_x = max(max_x, x_datos + ancho_pill + 35)

                        tag_nodo = f"nodo_{idx_global}_{i_item}"
                        c.create_rectangle(
                            x_datos,
                            y_nodo - 8,
                            x_datos + ancho_pill,
                            y_nodo + 8,
                            fill=self.tema["bg_fila_activa"] if es_sel else self.tema["bg_fila_par"],
                            outline=self.tema["fg_acento"] if es_sel else self.tema["borde_input"],
                            width=2 if es_sel else 1,
                            tags=(tag_nodo,),
                        )
                        c.create_text(
                            x_datos + 7,
                            y_nodo,
                            text=texto_nodo,
                            anchor="w",
                            fill=self.tema["fg_claro"],
                            font=("Segoe UI", 7, "bold" if es_sel else "normal"),
                            tags=(tag_nodo,),
                        )

                        c.tag_bind(
                            tag_nodo,
                            "<Button-1>",
                            lambda e, d_nom=nombre_dict, val=dato: self.app._abrir_menu_dato(
                                e.x_root, e.y_root, d_nom, val
                            ),
                        )
                        c.tag_bind(
                            tag_nodo,
                            "<Button-3>",
                            lambda e, d_nom=nombre_dict, val=dato: self.app._abrir_menu_dato(
                                e.x_root, e.y_root, d_nom, val
                            ),
                        )

                    if hay_mas:
                        y_mas = y_actual + len(items_visibles) * alto_fila + alto_fila / 2
                        c.create_text(
                            x_datos + 8,
                            y_mas,
                            text=f"... +{n_total_dict - self.MAX_DATOS_VISIBLES_POR_DICT} datos más",
                            anchor="w",
                            fill=self.tema["fg_suave"],
                            font=("Segoe UI", 7, "italic"),
                        )

                y_actual += alto_bloque + separacion_dict

        c.configure(scrollregion=(0, 0, max_x, max(altura_max, 450)))

    def enfocar(self):
        if self.win.winfo_exists():
            self.win.deiconify()
            self.win.lift()
            self.refrescar()

    def _cerrar(self):
        self._unbind_wheel()
        self.win.destroy()


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Múltiples Diccionarios - Ingreso y Consulta")
        self.root.geometry("1360x660")
        self.root.resizable(False, False)

        self.generadores = {}
        self._sugerencia_seleccionada = None
        self._ultima_consulta = None
        self._dato_seleccionado = None
        self._zoom_grafica = 1.0
        self.ventana_arbol = None

        self.tema_actual = tk.StringVar(value="Azul Oscuro")
        self.tema = TEMAS[self.tema_actual.get()]
        self.menu_opciones = MenuOpcionesSeleccion(self.root, self.tema)

        todo = self._normalizar_todo(cargar_todo())
        guardar_todo(todo)

        nombres = list(todo.keys())
        self.dict_actual = tk.StringVar(value=nombres[0])
        self.dict_actual.trace_add("write", self._al_cambiar_dict)
        self.tema_actual.trace_add("write", self._al_cambiar_tema)

        # --- Toolbar superior ---
        self.toolbar = tk.Frame(root, bd=1, relief="flat", padx=8, pady=6)
        self.toolbar.pack(fill="x")

        self.botones_toolbar = []
        for texto, cmd in [
            ("Crear dict", self.crear_dict),
            ("Guardar", self.guardar),
            ("Eliminar", self.eliminar_especifico),
            ("Eliminar todo", self.eliminar_todo),
            ("Consultar", self.consultar),
            ("Exportar JSON", self.exportar_json),
            ("Cargar JSON", self.cargar_json),
            ("Árbol dict", self.abrir_ventana_arbol),
        ]:
            btn = tk.Button(
                self.toolbar,
                text=texto,
                width=12,
                command=cmd,
                relief="flat",
                cursor="hand2",
            )
            btn.pack(side="left", padx=(0, 6))
            self.botones_toolbar.append(btn)

        # Selector de tema en la toolbar
        self.lbl_tema = tk.Label(self.toolbar, text="Tema:", font=("Segoe UI", 9, "bold"))
        self.lbl_tema.pack(side="left", padx=(14, 6))

        self.menu_tema = tk.OptionMenu(self.toolbar, self.tema_actual, *TEMAS.keys())
        self.menu_tema.config(width=15, anchor="w", relief="flat", cursor="hand2")
        self.menu_tema.pack(side="left")

        # --- Área principal en grilla ---
        self.area_principal = tk.Frame(root, padx=12, pady=10)
        self.area_principal.pack(fill="both", expand=True)
        self.area_principal.grid_columnconfigure(0, weight=1, uniform="cols")
        self.area_principal.grid_columnconfigure(1, weight=0)
        self.area_principal.grid_columnconfigure(2, weight=1, uniform="cols")
        self.area_principal.grid_rowconfigure(0, weight=1)

        # Columna 0: Tarjeta superior (controles + sugerencias) + Tabla de 11 posiciones debajo
        self.contenedor = tk.Frame(self.area_principal)
        self.contenedor.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        self.contenedor.grid_columnconfigure(0, weight=1)
        self.contenedor.grid_rowconfigure(1, weight=1)

        self.tarjeta_controles = tk.Frame(
            self.contenedor,
            padx=12,
            pady=10,
            highlightthickness=1,
        )
        self.tarjeta_controles.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        self.tarjeta_controles.grid_columnconfigure(1, weight=1)

        # Columna 1: Banner CORBD (total diccionarios) + Dashboard + Tabla no interactiva scrollable
        self.panel_derecho = tk.Frame(
            self.area_principal,
            width=265,
            padx=10,
            pady=10,
            highlightthickness=1,
        )
        self.panel_derecho.grid(row=0, column=1, sticky="ns", padx=(0, 10))
        self.panel_derecho.grid_propagate(False)

        # Columna 2: Banner TOTAL DE DATOS + Gráfica con zoom a la derecha del dashboard
        self.panel_grafica = tk.Frame(
            self.area_principal,
            padx=10,
            pady=10,
            highlightthickness=1,
        )
        self.panel_grafica.grid(row=0, column=2, sticky="nsew")

        # --- Banner superior izquierdo: CORBD en grande + total de diccionarios ---
        self.banner_corbd_izq = tk.Frame(self.panel_derecho, padx=10, pady=8, highlightthickness=1)
        self.banner_corbd_izq.pack(fill="x", pady=(0, 10))

        self.lbl_corbd_izq_tag = tk.Label(
            self.banner_corbd_izq,
            text="CORBD",
            font=("Segoe UI", 16, "bold"),
            anchor="w",
        )
        self.lbl_corbd_izq_tag.pack(side="left")

        self.lbl_corbd_izq_valor = tk.Label(
            self.banner_corbd_izq,
            text="0",
            font=("Segoe UI", 20, "bold"),
            anchor="e",
        )
        self.lbl_corbd_izq_valor.pack(side="right")

        # --- Banner superior derecho: TOTAL DE DATOS + suma total ---
        self.banner_corbd_der = tk.Frame(self.panel_grafica, padx=12, pady=8, highlightthickness=1)
        self.banner_corbd_der.pack(fill="x", pady=(0, 10))

        self.lbl_corbd_der_tag = tk.Label(
            self.banner_corbd_der,
            text="TOTAL DE DATOS",
            font=("Segoe UI", 11, "bold"),
            anchor="w",
        )
        self.lbl_corbd_der_tag.pack(side="left")

        self.lbl_corbd_der_valor = tk.Label(
            self.banner_corbd_der,
            text="0",
            font=("Segoe UI", 22, "bold"),
            anchor="e",
        )
        self.lbl_corbd_der_valor.pack(side="right")

        self.lbl_titulo_gestion = tk.Label(
            self.tarjeta_controles,
            text="GESTIÓN Y CONSULTA",
            font=("Segoe UI", 9, "bold"),
            anchor="w",
        )
        self.lbl_titulo_gestion.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))

        self.labels_normales = []
        self.labels_suaves = []
        self.inputs = []

        def crear_label(padre, texto, fila, col=0, colspan=1, pady=4, ancho=18, suave=False):
            lbl = tk.Label(
                padre,
                text=texto,
                width=ancho if colspan == 1 else None,
                anchor="w",
                font=("Segoe UI", 8 if suave else 9),
            )
            lbl.grid(row=fila, column=col, columnspan=colspan, padx=(0, 8), pady=pady, sticky="w")
            if suave:
                self.labels_suaves.append((lbl, padre))
            else:
                self.labels_normales.append((lbl, padre))
            return lbl

        def crear_input(padre, fila, variante="normal"):
            ent = tk.Entry(
                padre,
                highlightthickness=1,
                relief="flat",
                font=("Segoe UI", 9),
            )
            ent.grid(row=fila, column=1, pady=4, ipady=3, sticky="ew")
            self.inputs.append((ent, variante))
            return ent

        crear_label(self.tarjeta_controles, "Nombre nuevo dict:", 1)
        self.entry_nuevo_dict = crear_input(self.tarjeta_controles, 1, "normal")
        self.entry_nuevo_dict.bind("<Return>", lambda e: self.crear_dict())

        crear_label(self.tarjeta_controles, "Diccionario activo:", 2)
        self.menu_dict = tk.OptionMenu(self.tarjeta_controles, self.dict_actual, *nombres)
        self.menu_dict.config(anchor="w", highlightthickness=1, relief="flat", font=("Segoe UI", 9))
        self.menu_dict.grid(row=2, column=1, pady=4, ipady=2, sticky="ew")

        crear_label(self.tarjeta_controles, "Ingresar dato (+1):", 3)
        self.entry_ingreso = crear_input(self.tarjeta_controles, 3, "verde")
        self.entry_ingreso.bind("<Return>", lambda e: self.guardar())

        crear_label(self.tarjeta_controles, "Eliminar específico:", 4)
        self.entry_eliminar = crear_input(self.tarjeta_controles, 4, "rojo")
        self.entry_eliminar.bind("<Return>", lambda e: self.eliminar_especifico())

        crear_label(self.tarjeta_controles, "Consultar dato:", 5)
        self.entry_consulta = crear_input(self.tarjeta_controles, 5, "normal")
        self.entry_consulta.bind("<KeyRelease>", self._actualizar_sugerencias)
        self.entry_consulta.bind("<Return>", lambda e: self.consultar())

        crear_label(self.tarjeta_controles, "Sugerencias:", 6, colspan=2, pady=(6, 3), suave=True)
        self.tabla_sugerencias = TablaScrollable(self.tarjeta_controles, self.tema, alto_fijo=108)
        self.tabla_sugerencias.outer.grid(row=7, column=0, columnspan=2, pady=(0, 2), sticky="ew")

        self.bloque_ventana = tk.Frame(self.contenedor)
        self.bloque_ventana.grid(row=1, column=0, sticky="nsew")
        self.bloque_ventana.grid_columnconfigure(0, weight=1)
        self.bloque_ventana.grid_rowconfigure(1, weight=1)

        self.barra_ventana_11 = tk.Frame(self.bloque_ventana)
        self.barra_ventana_11.grid(row=0, column=0, sticky="ew", pady=(0, 4))
        self.barra_ventana_11.grid_columnconfigure(0, weight=1)

        self.lbl_titulo_ventana_11 = tk.Label(
            self.barra_ventana_11,
            text="Ventana de 11 posiciones (5 izq / 5 der):",
            anchor="w",
            font=("Segoe UI", 9),
        )
        self.lbl_titulo_ventana_11.grid(row=0, column=0, sticky="w")

        self.btn_eliminar_sel_11 = tk.Button(
            self.barra_ventana_11,
            text="Eliminar seleccionado",
            command=self.eliminar_seleccionado_ventana_11,
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=2,
        )
        self.btn_eliminar_sel_11.grid(row=0, column=1, sticky="e")

        self.tabla_ventana_11 = TablaScrollable(self.bloque_ventana, self.tema)
        self.tabla_ventana_11.outer.grid(row=1, column=0, sticky="nsew")

        # --- Dashboard + Tabla no interactiva scrollable (columna 1) ---
        self.lbl_titulo_dash = tk.Label(
            self.panel_derecho,
            text="DASHBOARD DE DICCIONARIOS",
            font=("Segoe UI", 9, "bold"),
            anchor="w",
        )
        self.lbl_titulo_dash.pack(fill="x", pady=(0, 6))

        self.tarjetas = tk.Frame(self.panel_derecho, padx=8, pady=8)
        self.tarjetas.pack(fill="x", pady=(0, 10))

        self.lbl_total_dicts = tk.Label(
            self.tarjetas,
            text="Diccionarios: 0",
            font=("Segoe UI", 9, "bold"),
            anchor="w",
        )
        self.lbl_total_dicts.pack(fill="x")

        self.lbl_total_datos = tk.Label(
            self.tarjetas,
            text="Total de datos: 0",
            font=("Segoe UI", 9),
            anchor="w",
        )
        self.lbl_total_datos.pack(fill="x", pady=(2, 0))

        self.lbl_resumen_sub = tk.Label(
            self.panel_derecho,
            text="Resumen por diccionario (solo lectura):",
            font=("Segoe UI", 8),
            anchor="w",
        )
        self.lbl_resumen_sub.pack(fill="x", pady=(0, 4))

        self.tabla_resumen = TablaScrollable(self.panel_derecho, self.tema)
        self.tabla_resumen.outer.pack(fill="both", expand=True)

        # --- Gráfica de barras con zoom (columna 2) ---
        self.fila_titulo_graf = tk.Frame(self.panel_grafica)
        self.fila_titulo_graf.pack(fill="x", pady=(0, 2))

        self.lbl_titulo_graf = tk.Label(
            self.fila_titulo_graf,
            text="CANTIDAD DE DATOS POR DICCIONARIO",
            font=("Segoe UI", 9, "bold"),
            anchor="w",
        )
        self.lbl_titulo_graf.pack(side="left")

        self.controles_zoom = tk.Frame(self.fila_titulo_graf)
        self.controles_zoom.pack(side="right")

        self.btn_zoom_menos = tk.Button(
            self.controles_zoom,
            text="-",
            width=3,
            command=lambda: self._ajustar_zoom(-0.2),
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 8, "bold"),
        )
        self.btn_zoom_menos.pack(side="left", padx=(0, 2))

        self.lbl_zoom_pct = tk.Label(
            self.controles_zoom,
            text="100%",
            font=("Segoe UI", 8, "bold"),
            width=5,
            anchor="center",
        )
        self.lbl_zoom_pct.pack(side="left", padx=(0, 2))

        self.btn_zoom_mas = tk.Button(
            self.controles_zoom,
            text="+",
            width=3,
            command=lambda: self._ajustar_zoom(0.2),
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 8, "bold"),
        )
        self.btn_zoom_mas.pack(side="left", padx=(0, 2))

        self.btn_zoom_reset = tk.Button(
            self.controles_zoom,
            text="1:1",
            width=3,
            command=self._reset_zoom,
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 8),
        )
        self.btn_zoom_reset.pack(side="left")

        self.lbl_sub_graf = tk.Label(
            self.panel_grafica,
            text="Orden según JSON • Ctrl+Rueda o +/- para zoom",
            font=("Segoe UI", 8),
            anchor="w",
        )
        self.lbl_sub_graf.pack(fill="x", pady=(0, 6))

        self.marco_grafica = tk.Frame(self.panel_grafica, highlightthickness=1)
        self.marco_grafica.pack(fill="both", expand=True)

        self.graf_v_scroll = tk.Scrollbar(self.marco_grafica, orient="vertical")
        self.graf_v_scroll.pack(side="right", fill="y")

        self.graf_h_scroll = tk.Scrollbar(self.marco_grafica, orient="horizontal")
        self.graf_h_scroll.pack(side="bottom", fill="x")

        self.canvas_grafica = tk.Canvas(
            self.marco_grafica,
            highlightthickness=0,
            yscrollcommand=self.graf_v_scroll.set,
            xscrollcommand=self.graf_h_scroll.set,
        )
        self.canvas_grafica.pack(side="left", fill="both", expand=True)
        self.graf_v_scroll.config(command=self.canvas_grafica.yview)
        self.graf_h_scroll.config(command=self.canvas_grafica.xview)

        self.canvas_grafica.bind("<Enter>", self._bind_wheel_grafica)
        self.canvas_grafica.bind("<Leave>", self._unbind_wheel_grafica)

        self._aplicar_tema(self.tema)
        self._actualizar_sugerencias()
        self._refrescar_dashboard_y_tabla(todo)
        self._mostrar_mensaje_ventana_11(f'Diccionario activo: "{self.dict_actual.get()}"')

    def _ajustar_zoom(self, delta: float):
        nuevo = round(min(max(self._zoom_grafica + delta, 0.5), 3.0), 2)
        self._zoom_grafica = nuevo
        self.lbl_zoom_pct.config(text=f"{int(round(self._zoom_grafica * 100))}%")
        todo = self._normalizar_todo(cargar_todo())
        self._dibujar_grafica(todo, self.dict_actual.get())

    def _reset_zoom(self):
        self._zoom_grafica = 1.0
        self.lbl_zoom_pct.config(text="100%")
        todo = self._normalizar_todo(cargar_todo())
        self._dibujar_grafica(todo, self.dict_actual.get())

    def _on_wheel_grafica(self, event):
        if event.state & 0x0004:  # Ctrl presionado -> zoom
            if event.delta > 0 or getattr(event, "num", None) == 4:
                self._ajustar_zoom(0.15)
            elif event.delta < 0 or getattr(event, "num", None) == 5:
                self._ajustar_zoom(-0.15)
            return "break"
        if self.canvas_grafica.bbox("all") is None:
            return
        paso = int(-1 * (event.delta / 120)) if event.delta else 0
        if paso == 0 and hasattr(event, "num"):
            paso = -1 if event.num == 4 else 1
        if paso != 0:
            self.canvas_grafica.yview_scroll(paso * 3, "units")

    def _bind_wheel_grafica(self, event=None):
        self.canvas_grafica.bind_all("<MouseWheel>", self._on_wheel_grafica)
        self.canvas_grafica.bind_all("<Button-4>", self._on_wheel_grafica)
        self.canvas_grafica.bind_all("<Button-5>", self._on_wheel_grafica)

    def _unbind_wheel_grafica(self, event=None):
        self.canvas_grafica.unbind_all("<MouseWheel>")
        self.canvas_grafica.unbind_all("<Button-4>")
        self.canvas_grafica.unbind_all("<Button-5>")

    def abrir_ventana_arbol(self):
        if self.ventana_arbol is not None and self.ventana_arbol.win.winfo_exists():
            self.ventana_arbol.enfocar()
            return
        self.ventana_arbol = VentanaArbolDiccionarios(self)

    def _refrescar_arbol_si_abierto(self, todo: dict):
        if self.ventana_arbol is not None and self.ventana_arbol.win.winfo_exists():
            self.ventana_arbol.refrescar(todo)

    def _copiar_dato(self, nombre_dict: str, dato: str):
        self.root.clipboard_clear()
        self.root.clipboard_append(str(dato))
        self.root.update()
        messagebox.showinfo("Copiado", f'Dato "{dato}" de "{nombre_dict}" copiado al portapapeles.')

    def _eliminar_dato_directo(self, nombre_dict: str, dato: str, pedir_confirmacion: bool = True):
        todo = self._normalizar_todo(cargar_todo())
        subdict = todo.get(nombre_dict, {})
        if not isinstance(subdict, dict) or dato not in subdict:
            messagebox.showwarning("No encontrado", f'"{dato}" no existe en "{nombre_dict}".')
            return

        if pedir_confirmacion:
            ok = messagebox.askyesno("Confirmar eliminación", f'¿Eliminar "{dato}" de "{nombre_dict}"?')
            if not ok:
                return

        del subdict[dato]
        todo[nombre_dict] = validar_y_actualizar_correlativos(subdict)
        guardar_todo(todo)

        if self._dato_seleccionado == (nombre_dict, dato):
            self._dato_seleccionado = None

        self._actualizar_sugerencias()
        self._refrescar_dashboard_y_tabla(todo)
        self._refrescar_arbol_si_abierto(todo)

        if self._ultima_consulta is not None:
            self._mostrar_resultado_consulta(self._ultima_consulta, todo)
        else:
            self._mostrar_mensaje_ventana_11(f'Eliminado "{dato}" de "{nombre_dict}".')

    def _abrir_menu_dato(self, x_root: int, y_root: int, nombre_dict: str, dato: str):
        self._dato_seleccionado = (nombre_dict, dato)
        self.entry_eliminar.delete(0, tk.END)
        self.entry_eliminar.insert(0, str(dato))
        self._refrescar_arbol_si_abierto(self._normalizar_todo(cargar_todo()))
        if self._ultima_consulta is not None:
            todo = self._normalizar_todo(cargar_todo())
            centro, ventana = obtener_ventana_11(todo.get(self.dict_actual.get(), {}), self._ultima_consulta)
            if ventana is not None:
                self._renderizar_tabla_ventana_11(ventana, centro)

        self.menu_opciones.mostrar(
            x_root,
            y_root,
            nombre_dict,
            str(dato),
            on_copiar=self._copiar_dato,
            on_eliminar=lambda d_n, val: self._eliminar_dato_directo(d_n, val, pedir_confirmacion=True),
        )

    def eliminar_seleccionado_ventana_11(self):
        if self._dato_seleccionado is None:
            messagebox.showinfo(
                "Sin selección",
                "Haz clic sobre un dato en la ventana de 11 posiciones para seleccionarlo y eliminarlo.",
            )
            return
        d_nom, dato = self._dato_seleccionado
        self._eliminar_dato_directo(d_nom, dato, pedir_confirmacion=True)

    def exportar_json(self):
        ruta_destino = filedialog.asksaveasfilename(
            title="Exportar JSON actual",
            initialdir=os.path.dirname(RUTA_JSON) or os.getcwd(),
            initialfile="respaldo_datos.json",
            defaultextension=".json",
            filetypes=[("Archivos JSON", "*.json"), ("Todos los archivos", "*.*")],
        )
        if not ruta_destino:
            return

        try:
            todo = self._normalizar_todo(cargar_todo())
            guardar_todo(todo, ruta_destino)
            messagebox.showinfo("Exportado", f'JSON exportado en:\n"{ruta_destino}"')
        except Exception as exc:
            messagebox.showerror("Error al exportar", f"No se pudo exportar el JSON:\n{exc}")

    def cargar_json(self):
        global RUTA_JSON
        ruta_origen = filedialog.askopenfilename(
            title="Cargar otro archivo JSON",
            initialdir=os.path.dirname(RUTA_JSON) or os.getcwd(),
            filetypes=[("Archivos JSON", "*.json"), ("Todos los archivos", "*.*")],
        )
        if not ruta_origen:
            return

        try:
            with open(ruta_origen, "r", encoding="utf-8") as f:
                raw_data = json.load(f)
            if not isinstance(raw_data, dict):
                raise ValueError("El archivo JSON debe tener un objeto raíz con diccionarios.")

            self.generadores.clear()
            todo = self._normalizar_todo(raw_data if raw_data else {"general": {}})
            RUTA_JSON = ruta_origen
            guardar_todo(todo, RUTA_JSON)

            nombres = list(todo.keys())
            self._refrescar_selector(nombres, seleccionar=nombres[0])
            self._sugerencia_seleccionada = None
            self._ultima_consulta = None
            self._dato_seleccionado = None
            self._actualizar_sugerencias()
            self._refrescar_dashboard_y_tabla(todo)
            self._refrescar_arbol_si_abierto(todo)
            self._mostrar_mensaje_ventana_11(
                f'Cargado "{os.path.basename(RUTA_JSON)}" • Diccionario activo: "{self.dict_actual.get()}"'
            )
            messagebox.showinfo("Cargado", f'Se cargó el archivo:\n"{RUTA_JSON}"')
        except Exception as exc:
            messagebox.showerror("Error al cargar", f"No se pudo cargar el archivo JSON:\n{exc}")

    def _aplicar_tema(self, tema: dict):
        self.root.configure(bg=tema["bg_oscuro"])
        self.toolbar.config(bg=tema["bg_panel"])
        self.area_principal.config(bg=tema["bg_oscuro"])
        self.contenedor.config(bg=tema["bg_oscuro"])
        self.bloque_ventana.config(bg=tema["bg_oscuro"])
        self.barra_ventana_11.config(bg=tema["bg_oscuro"])
        self.lbl_titulo_ventana_11.config(bg=tema["bg_oscuro"], fg=tema["fg_claro"])
        self.btn_eliminar_sel_11.config(
            bg=tema["bg_input_rojo"],
            fg=tema["fg_claro"],
            activebackground=tema["borde_input_rojo"],
            activeforeground=tema["fg_claro"],
        )

        self.tarjeta_controles.config(bg=tema["bg_panel"], highlightbackground=tema["borde_input"])
        self.panel_derecho.config(bg=tema["bg_panel"], highlightbackground=tema["borde_input"])
        self.panel_grafica.config(bg=tema["bg_panel"], highlightbackground=tema["borde_input"])
        self.fila_titulo_graf.config(bg=tema["bg_panel"])
        self.controles_zoom.config(bg=tema["bg_panel"])
        self.tarjetas.config(bg=tema["bg_dashboard"])
        self.marco_grafica.config(bg=tema["bg_lista"], highlightbackground=tema["borde_input"])
        self.canvas_grafica.config(bg=tema["bg_lista"])

        for z_btn in (self.btn_zoom_menos, self.btn_zoom_mas, self.btn_zoom_reset):
            z_btn.config(
                bg=tema["bg_boton"],
                fg=tema["fg_claro"],
                activebackground=tema["bg_boton_activo"],
                activeforeground=tema["fg_claro"],
            )
        self.lbl_zoom_pct.config(bg=tema["bg_panel"], fg=tema["fg_acento"])

        for banner in (self.banner_corbd_izq, self.banner_corbd_der):
            banner.config(bg=tema["bg_dashboard"], highlightbackground=tema["borde_input"])

        self.lbl_corbd_izq_tag.config(bg=tema["bg_dashboard"], fg=tema["fg_claro"])
        self.lbl_corbd_izq_valor.config(bg=tema["bg_dashboard"], fg=tema["fg_acento"])
        self.lbl_corbd_der_tag.config(bg=tema["bg_dashboard"], fg=tema["fg_suave"])
        self.lbl_corbd_der_valor.config(bg=tema["bg_dashboard"], fg=tema["fg_acento"])

        for btn in self.botones_toolbar:
            btn.config(
                bg=tema["bg_boton"],
                fg=tema["fg_claro"],
                activebackground=tema["bg_boton_activo"],
                activeforeground=tema["fg_claro"],
            )

        self.lbl_tema.config(bg=tema["bg_panel"], fg=tema["fg_claro"])
        self.menu_tema.config(
            bg=tema["bg_input"],
            fg=tema["fg_claro"],
            activebackground=tema["bg_boton_activo"],
            activeforeground=tema["fg_claro"],
            highlightbackground=tema["borde_input"],
        )
        self.menu_tema["menu"].config(
            bg=tema["bg_panel"],
            fg=tema["fg_claro"],
            activebackground=tema["bg_seleccion"],
            activeforeground=tema["fg_claro"],
        )

        self.menu_dict.config(
            bg=tema["bg_input"],
            fg=tema["fg_claro"],
            activebackground=tema["bg_boton_activo"],
            activeforeground=tema["fg_claro"],
            highlightbackground=tema["borde_input"],
        )
        self.menu_dict["menu"].config(
            bg=tema["bg_panel"],
            fg=tema["fg_claro"],
            activebackground=tema["bg_seleccion"],
            activeforeground=tema["fg_claro"],
        )

        for lbl, padre in self.labels_normales:
            lbl.config(bg=padre["bg"], fg=tema["fg_claro"])
        for lbl, padre in self.labels_suaves:
            lbl.config(bg=padre["bg"], fg=tema["fg_suave"])

        for ent, variante in self.inputs:
            if variante == "verde":
                bg_ent = tema["bg_input_verde"]
                borde_ent = tema["borde_input_verde"]
                foco_ent = tema["borde_input_verde"]
            elif variante == "rojo":
                bg_ent = tema["bg_input_rojo"]
                borde_ent = tema["borde_input_rojo"]
                foco_ent = tema["borde_input_rojo"]
            else:
                bg_ent = tema["bg_input"]
                borde_ent = tema["borde_input"]
                foco_ent = tema["foco_input"]

            ent.config(
                bg=bg_ent,
                fg=tema["fg_claro"],
                insertbackground=tema["fg_claro"],
                highlightbackground=borde_ent,
                highlightcolor=foco_ent,
            )

        for titulo_lbl in (self.lbl_titulo_gestion, self.lbl_titulo_dash, self.lbl_titulo_graf):
            titulo_lbl.config(bg=tema["bg_panel"], fg=tema["fg_acento"])

        self.lbl_total_dicts.config(bg=tema["bg_dashboard"], fg=tema["fg_claro"])
        self.lbl_total_datos.config(bg=tema["bg_dashboard"], fg=tema["fg_suave"])
        self.lbl_resumen_sub.config(bg=tema["bg_panel"], fg=tema["fg_suave"])
        self.lbl_sub_graf.config(bg=tema["bg_panel"], fg=tema["fg_suave"])

        self.tabla_sugerencias.aplicar_tema(tema)
        self.tabla_ventana_11.aplicar_tema(tema)
        self.tabla_resumen.aplicar_tema(tema)
        self.menu_opciones.aplicar_tema(tema)

    def _al_cambiar_tema(self, *_):
        self.tema = TEMAS[self.tema_actual.get()]
        self._aplicar_tema(self.tema)
        todo = self._normalizar_todo(cargar_todo())
        self._actualizar_sugerencias()
        self._refrescar_dashboard_y_tabla(todo)
        self._refrescar_arbol_si_abierto(todo)
        if self._ultima_consulta is not None:
            self._mostrar_resultado_consulta(self._ultima_consulta, todo)
        else:
            self._mostrar_mensaje_ventana_11(f'Diccionario activo: "{self.dict_actual.get()}"')

    def _limpiar_ventana_11(self):
        self.tabla_ventana_11.limpiar()

    def _mostrar_mensaje_ventana_11(self, mensaje: str):
        self._ultima_consulta = None
        self._limpiar_ventana_11()
        tk.Label(
            self.tabla_ventana_11.inner,
            text=mensaje,
            bg=self.tema["bg_lista"],
            fg=self.tema["fg_claro"],
            font=("Segoe UI", 8),
            anchor="w",
            padx=8,
            pady=8,
        ).pack(fill="x")
        self.tabla_ventana_11.bind_wheel_recursivo(self.tabla_ventana_11.inner)

    def _renderizar_tabla_ventana_11(self, ventana: list, centro: int):
        self._limpiar_ventana_11()
        parent = self.tabla_ventana_11.inner
        nombre_dict = self.dict_actual.get()

        encabezados = [
            ("Pos", "w", 0),
            ("Dato", "w", 1),
            ("Correlativo", "e", 0),
        ]
        for col_idx, (titulo, ancla, peso) in enumerate(encabezados):
            tk.Label(
                parent,
                text=titulo,
                bg=self.tema["bg_boton"],
                fg=self.tema["fg_claro"],
                font=("Segoe UI", 8, "bold"),
                anchor=ancla,
                padx=8,
                pady=4,
            ).grid(row=0, column=col_idx, sticky="ew")
            parent.grid_columnconfigure(col_idx, weight=peso)

        for idx_pos, pos, val, corr_str, existe in ventana:
            es_centro = pos == centro
            es_sel = existe and self._dato_seleccionado == (nombre_dict, str(val))
            bg_fila = (
                self.tema["bg_seleccion"]
                if es_sel
                else (
                    self.tema["bg_fila_activa"]
                    if es_centro
                    else (self.tema["bg_fila_par"] if idx_pos % 2 == 0 else self.tema["bg_fila_impar"])
                )
            )
            marca_pos = f"▶ {idx_pos:02d}" if (es_centro or es_sel) else f"  {idx_pos:02d}"

            lbl_pos = tk.Label(
                parent,
                text=marca_pos,
                bg=bg_fila,
                fg=self.tema["fg_acento"] if (es_centro or es_sel) else self.tema["fg_suave"],
                font=("Segoe UI", 8, "bold" if (es_centro or es_sel) else "normal"),
                anchor="w",
                padx=8,
                pady=2,
                cursor="hand2" if existe else "",
            )
            lbl_pos.grid(row=idx_pos, column=0, sticky="ew")

            lbl_val = tk.Label(
                parent,
                text=str(val),
                bg=bg_fila,
                fg=self.tema["fg_claro"],
                font=("Segoe UI", 8, "bold" if (es_centro or es_sel) else "normal"),
                anchor="w",
                padx=8,
                pady=2,
                cursor="hand2" if existe else "",
            )
            lbl_val.grid(row=idx_pos, column=1, sticky="ew")

            lbl_corr = tk.Label(
                parent,
                text=corr_str,
                bg=bg_fila,
                fg=self.tema["fg_acento"] if (es_centro or es_sel) else self.tema["fg_claro"],
                font=("Segoe UI", 8, "bold"),
                anchor="e",
                padx=8,
                pady=2,
                cursor="hand2" if existe else "",
            )
            lbl_corr.grid(row=idx_pos, column=2, sticky="ew")

            if existe:
                for lbl in (lbl_pos, lbl_val, lbl_corr):
                    lbl.bind(
                        "<Button-1>",
                        lambda e, d_n=nombre_dict, v=str(val): self._abrir_menu_dato(e.x_root, e.y_root, d_n, v),
                    )
                    lbl.bind(
                        "<Button-3>",
                        lambda e, d_n=nombre_dict, v=str(val): self._abrir_menu_dato(e.x_root, e.y_root, d_n, v),
                    )

        self.tabla_ventana_11.bind_wheel_recursivo(parent)

    def _normalizar_todo(self, todo: dict) -> dict:
        normalizado = {}
        for nombre, subdict in todo.items():
            if not isinstance(subdict, dict):
                subdict = {}
            validado = validar_y_actualizar_correlativos(subdict)
            normalizado[nombre] = validado
            max_corr = max(validado.values()) if validado else 0
            if nombre not in self.generadores:
                self.generadores[nombre] = crear_generador_correlativo(inicio=max_corr)
        return normalizado

    def _refrescar_dashboard_y_tabla(self, todo: dict):
        activo = self.dict_actual.get()
        total_dicts = len(todo)
        total_datos = sum(len(sub) for sub in todo.values() if isinstance(sub, dict))

        self.lbl_corbd_izq_valor.config(text=str(total_dicts))
        self.lbl_corbd_der_valor.config(text=str(total_datos))
        self.lbl_total_dicts.config(text=f"Diccionarios: {total_dicts}")
        self.lbl_total_datos.config(text=f"Total de datos: {total_datos}")

        self.tabla_resumen.limpiar()
        parent = self.tabla_resumen.inner

        tk.Label(
            parent,
            text="Diccionario",
            bg=self.tema["bg_boton"],
            fg=self.tema["fg_claro"],
            font=("Segoe UI", 8, "bold"),
            anchor="w",
            padx=8,
            pady=5,
        ).grid(row=0, column=0, sticky="ew")

        tk.Label(
            parent,
            text="Datos",
            bg=self.tema["bg_boton"],
            fg=self.tema["fg_claro"],
            font=("Segoe UI", 8, "bold"),
            anchor="e",
            padx=8,
            pady=5,
        ).grid(row=0, column=1, sticky="ew")

        parent.grid_columnconfigure(0, weight=1)
        parent.grid_columnconfigure(1, weight=0)

        for idx, (nombre_dict, subdict) in enumerate(todo.items(), start=1):
            cantidad = len(subdict) if isinstance(subdict, dict) else 0
            es_activo = nombre_dict == activo
            bg_fila = (
                self.tema["bg_fila_activa"]
                if es_activo
                else (self.tema["bg_fila_par"] if idx % 2 == 0 else self.tema["bg_fila_impar"])
            )
            etiqueta_nombre = f"▶ {nombre_dict}" if es_activo else f"  {nombre_dict}"

            tk.Label(
                parent,
                text=etiqueta_nombre,
                bg=bg_fila,
                fg=self.tema["fg_claro"],
                font=("Segoe UI", 8, "bold" if es_activo else "normal"),
                anchor="w",
                padx=8,
                pady=4,
            ).grid(row=idx, column=0, sticky="ew")

            tk.Label(
                parent,
                text=str(cantidad),
                bg=bg_fila,
                fg=self.tema["fg_acento"] if es_activo else self.tema["fg_claro"],
                font=("Segoe UI", 8, "bold"),
                anchor="e",
                padx=8,
                pady=4,
            ).grid(row=idx, column=1, sticky="ew")

        self.tabla_resumen.bind_wheel_recursivo(parent)
        self._dibujar_grafica(todo, activo)

    def _dibujar_grafica(self, todo: dict, activo: str):
        c = self.canvas_grafica
        c.delete("all")
        c.update_idletasks()

        z = self._zoom_grafica
        ancho_base = max(c.winfo_width(), 240)
        alto_base = max(c.winfo_height(), 300)

        items = [(k, len(v) if isinstance(v, dict) else 0) for k, v in todo.items()]
        if not items:
            c.create_text(
                ancho_base // 2,
                alto_base // 2,
                text="Sin diccionarios",
                fill=self.tema["fg_suave"],
                font=("Segoe UI", 9),
            )
            c.configure(scrollregion=(0, 0, ancho_base, alto_base))
            return

        max_datos = max(cant for _, cant in items)
        margen_izq = int(105 * z)
        margen_der = int(52 * z)
        margen_sup = int(12 * z)
        margen_inf = int(12 * z)

        paso_y = max(24 * z, 12)
        alto_total = max(int(margen_sup + margen_inf + len(items) * paso_y), alto_base)
        ancho_util = max(int((ancho_base - margen_izq - margen_der) * z), 60)
        grosor_barra = max(min(paso_y * 0.62, 28 * z), 6)
        tam_fuente = max(int(round(8 * z)), 6)

        for i, (nombre, cant) in enumerate(items):
            y_centro = margen_sup + (i + 0.5) * paso_y
            y0 = y_centro - grosor_barra / 2
            y1 = y_centro + grosor_barra / 2

            etiqueta = nombre if len(nombre) <= 15 else nombre[:13] + ".."
            es_activo = nombre == activo
            c.create_text(
                margen_izq - 8,
                y_centro,
                text=etiqueta,
                anchor="e",
                fill=self.tema["fg_acento"] if es_activo else self.tema["fg_claro"],
                font=("Segoe UI", tam_fuente, "bold" if es_activo else "normal"),
            )

            largo_barra = (cant / max_datos) * ancho_util if max_datos > 0 else 0
            x0 = margen_izq
            x1 = x0 + largo_barra

            c.create_rectangle(x0, y0, x0 + ancho_util, y1, fill=self.tema["bg_dashboard"], outline="")

            if largo_barra > 0:
                c.create_rectangle(
                    x0,
                    y0,
                    x1,
                    y1,
                    fill=self.tema["barra_activa"] if es_activo else self.tema["barra_normal"],
                    outline="",
                )

            c.create_text(
                x1 + 6,
                y_centro,
                text=str(cant),
                anchor="w",
                fill=self.tema["fg_claro"],
                font=("Segoe UI", tam_fuente, "bold"),
            )

        ancho_scroll = max(int(margen_izq + ancho_util + margen_der), ancho_base)
        c.configure(scrollregion=(0, 0, ancho_scroll, alto_total))

    def _refrescar_selector(self, nombres: list, seleccionar: str = None):
        menu = self.menu_dict["menu"]
        menu.delete(0, "end")
        for nombre in nombres:
            menu.add_command(label=nombre, command=lambda valor=nombre: self.dict_actual.set(valor))
        if seleccionar and seleccionar in nombres:
            self.dict_actual.set(seleccionar)

    def _al_cambiar_dict(self, *_):
        self._dato_seleccionado = None
        self._mostrar_mensaje_ventana_11(f'Diccionario activo: "{self.dict_actual.get()}"')
        self._actualizar_sugerencias()
        todo = self._normalizar_todo(cargar_todo())
        self._refrescar_dashboard_y_tabla(todo)
        self._refrescar_arbol_si_abierto(todo)

    def _actualizar_sugerencias(self, event=None):
        texto = self.entry_consulta.get().lower()
        todo = self._normalizar_todo(cargar_todo())
        nombre_dict = self.dict_actual.get()
        subdict = todo.get(nombre_dict, {})

        coincidencias = []
        for k, corr in subdict.items():
            if texto in k.lower():
                coincidencias.append((k, nombre_dict, str(corr), True))

        for d_nombre, d_sub in todo.items():
            if d_nombre != nombre_dict and isinstance(d_sub, dict):
                for k, corr in d_sub.items():
                    if texto in k.lower() and not any(
                        item[0] == k and item[1] == nombre_dict for item in coincidencias
                    ):
                        coincidencias.append((k, d_nombre, str(corr), False))

        self._renderizar_tabla_sugerencias(coincidencias[:25])

    def _renderizar_tabla_sugerencias(self, filas: list):
        self.tabla_sugerencias.limpiar()
        parent = self.tabla_sugerencias.inner

        encabezados = [
            ("#", "w", 0),
            ("Dato", "w", 1),
            ("Diccionario", "w", 0),
            ("Corr", "e", 0),
        ]
        for col_idx, (titulo, ancla, peso) in enumerate(encabezados):
            tk.Label(
                parent,
                text=titulo,
                bg=self.tema["bg_boton"],
                fg=self.tema["fg_claro"],
                font=("Segoe UI", 8, "bold"),
                anchor=ancla,
                padx=8,
                pady=3,
            ).grid(row=0, column=col_idx, sticky="ew")
            parent.grid_columnconfigure(col_idx, weight=peso)

        if not filas:
            tk.Label(
                parent,
                text="Sin coincidencias",
                bg=self.tema["bg_lista"],
                fg=self.tema["fg_suave"],
                font=("Segoe UI", 8),
                anchor="w",
                padx=8,
                pady=4,
            ).grid(row=1, column=0, columnspan=4, sticky="ew")
            self.tabla_sugerencias.bind_wheel_recursivo(parent)
            return

        for idx, (clave, dic_nom, corr_str, es_activo_dict) in enumerate(filas, start=1):
            es_sel = self._sugerencia_seleccionada == clave
            bg_fila = (
                self.tema["bg_fila_activa"]
                if es_sel
                else (self.tema["bg_fila_par"] if idx % 2 == 0 else self.tema["bg_fila_impar"])
            )
            marca_idx = f"▶ {idx:02d}" if es_sel else f"  {idx:02d}"
            color_dic = self.tema["fg_acento"] if es_activo_dict else self.tema["fg_suave"]

            celdas = [
                (marca_idx, "w", self.tema["fg_acento"] if es_sel else self.tema["fg_suave"], es_sel),
                (clave, "w", self.tema["fg_claro"], es_sel),
                (dic_nom, "w", color_dic, es_activo_dict),
                (corr_str, "e", self.tema["fg_acento"] if es_sel else self.tema["fg_claro"], True),
            ]
            for c_idx, (txt, ancla, fg_col, bold) in enumerate(celdas):
                lbl = tk.Label(
                    parent,
                    text=txt,
                    bg=bg_fila,
                    fg=fg_col,
                    font=("Segoe UI", 8, "bold" if bold else "normal"),
                    anchor=ancla,
                    padx=8,
                    pady=2,
                    cursor="hand2",
                )
                lbl.grid(row=idx, column=c_idx, sticky="ew")
                lbl.bind("<Button-1>", lambda e, k=clave: self._elegir_sugerencia(k, consultar_ahora=False))
                lbl.bind("<Double-Button-1>", lambda e, k=clave: self._elegir_sugerencia(k, consultar_ahora=True))

        self.tabla_sugerencias.bind_wheel_recursivo(parent)

    def _elegir_sugerencia(self, clave: str, consultar_ahora: bool = False):
        self._sugerencia_seleccionada = clave
        self.entry_consulta.delete(0, tk.END)
        self.entry_consulta.insert(0, clave)
        self._actualizar_sugerencias()
        if consultar_ahora:
            self.consultar()

    def crear_dict(self):
        nombre = self.entry_nuevo_dict.get()
        if nombre == "":
            return

        todo = self._normalizar_todo(cargar_todo())
        if nombre in todo:
            messagebox.showwarning("Ya existe", f'El diccionario "{nombre}" ya existe.')
            return

        todo[nombre] = {}
        self.generadores[nombre] = crear_generador_correlativo(inicio=0)
        guardar_todo(todo)
        self.entry_nuevo_dict.delete(0, tk.END)
        self._refrescar_selector(list(todo.keys()), seleccionar=nombre)
        self._refrescar_dashboard_y_tabla(todo)
        self._refrescar_arbol_si_abierto(todo)
        messagebox.showinfo("Creado", f'Diccionario "{nombre}" creado.')

    def guardar(self):
        dato = self.entry_ingreso.get()
        if dato == "":
            return

        nombre_dict = self.dict_actual.get()
        todo = self._normalizar_todo(cargar_todo())
        subdict = todo.setdefault(nombre_dict, {})

        if dato not in subdict:
            subdict[dato] = self.generadores[nombre_dict]()

        todo[nombre_dict] = validar_y_actualizar_correlativos(subdict)
        guardar_todo(todo)

        self.entry_ingreso.delete(0, tk.END)
        self._actualizar_sugerencias()
        self._refrescar_dashboard_y_tabla(todo)
        self._refrescar_arbol_si_abierto(todo)
        messagebox.showinfo("Guardado", f'[{nombre_dict}] "{dato}" -> correlativo {todo[nombre_dict][dato]}')

    def eliminar_especifico(self):
        dato = self.entry_eliminar.get()
        if dato == "":
            return

        nombre_dict = self.dict_actual.get()
        todo = self._normalizar_todo(cargar_todo())
        subdict = todo.setdefault(nombre_dict, {})

        if dato not in subdict:
            messagebox.showwarning("No encontrado", f'"{dato}" no existe en "{nombre_dict}".')
            return

        del subdict[dato]
        todo[nombre_dict] = validar_y_actualizar_correlativos(subdict)
        guardar_todo(todo)

        if self._dato_seleccionado == (nombre_dict, dato):
            self._dato_seleccionado = None

        self.entry_eliminar.delete(0, tk.END)
        self._actualizar_sugerencias()
        self._refrescar_dashboard_y_tabla(todo)
        self._refrescar_arbol_si_abierto(todo)
        if self._ultima_consulta is not None:
            self._mostrar_resultado_consulta(self._ultima_consulta, todo)
        messagebox.showinfo("Eliminado", f'"{dato}" eliminado de "{nombre_dict}".')

    def eliminar_todo(self):
        nombre_dict = self.dict_actual.get()
        confirmar = messagebox.askyesno("Confirmar", f'¿Eliminar todos los datos de "{nombre_dict}"?')
        if not confirmar:
            return

        todo = self._normalizar_todo(cargar_todo())
        todo[nombre_dict] = {}
        guardar_todo(todo)

        if self._dato_seleccionado is not None and self._dato_seleccionado[0] == nombre_dict:
            self._dato_seleccionado = None

        self._mostrar_mensaje_ventana_11(f'Diccionario "{nombre_dict}" vaciado.')
        self._actualizar_sugerencias()
        self._refrescar_dashboard_y_tabla(todo)
        self._refrescar_arbol_si_abierto(todo)

    def _mostrar_resultado_consulta(self, dato: str, todo: dict):
        nombre_dict = self.dict_actual.get()
        subdict = todo.get(nombre_dict, {})
        centro, ventana = obtener_ventana_11(subdict, dato)

        if ventana is None:
            otros = buscar_en_otros_diccionarios(todo, nombre_dict, dato)
            if otros:
                lineas = [f'"{dato}" no está en "{nombre_dict}", pero sí se encontró en:']
                for d_encontrado, corr_encontrado in otros:
                    lineas.append(f'  -> Diccionario "{d_encontrado}" (correlativo {corr_encontrado})')
                self._mostrar_mensaje_ventana_11("\n".join(lineas))
                self._ultima_consulta = dato
            else:
                self._mostrar_mensaje_ventana_11(f'"{dato}" no existe en "{nombre_dict}" ni en otros diccionarios.')
                self._ultima_consulta = dato
            return

        self._renderizar_tabla_ventana_11(ventana, centro)
        self._ultima_consulta = dato

    def consultar(self):
        dato = self.entry_consulta.get()
        todo = self._normalizar_todo(cargar_todo())
        guardar_todo(todo)
        self._refrescar_dashboard_y_tabla(todo)
        self._refrescar_arbol_si_abierto(todo)
        self._mostrar_resultado_consulta(dato, todo)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()

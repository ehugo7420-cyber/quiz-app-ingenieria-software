import tkinter as tk
from tkinter import messagebox


# ==========================================
# PREGUNTAS DEL CUESTIONARIO
# ==========================================

preguntas = [
    {
        "pregunta": "¿Cuál es la capital de México?",
        "opciones": [
            "Guadalajara",
            "Ciudad de México",
            "Monterrey",
            "Puebla"
        ],
        "respuesta": "Ciudad de México"
    },
    {
        "pregunta": "¿Cuánto es 5 + 7?",
        "opciones": [
            "10",
            "11",
            "12",
            "13"
        ],
        "respuesta": "12"
    },
    {
        "pregunta": "¿Cuál es el planeta más cercano al Sol?",
        "opciones": [
            "Venus",
            "Marte",
            "Mercurio",
            "Júpiter"
        ],
        "respuesta": "Mercurio"
    }
]


# ==========================================
# VARIABLES
# ==========================================

indice_pregunta = 0
puntuacion = 0
respuesta_seleccionada = None


# ==========================================
# COLORES
# ==========================================

COLOR_FONDO = "#F2F5F9"
COLOR_TARJETA = "#FFFFFF"
COLOR_PRINCIPAL = "#183B66"
COLOR_SECUNDARIO = "#2F6FA3"
COLOR_TEXTO = "#1F2937"
COLOR_CIRCULO = "#263238"
COLOR_BORDE = "#94A3B8"


# ==========================================
# VENTANA
# ==========================================

ventana = tk.Tk()

ventana.title("Quiz App")
ventana.geometry("650x520")
ventana.resizable(False, False)
ventana.configure(bg=COLOR_FONDO)


# ==========================================
# FUNCIONES
# ==========================================

def iniciar_cuestionario():

    global indice_pregunta, puntuacion

    indice_pregunta = 0
    puntuacion = 0

    boton_iniciar.pack_forget()

    mostrar_pregunta()


def seleccionar_respuesta(indice):

    global respuesta_seleccionada

    respuesta_seleccionada = indice

    # Primero todos los círculos vuelven a estar vacíos
    for i in range(len(circulos)):
        circulos[i].config(
            text="○",
            fg=COLOR_BORDE
        )

    # Solo el círculo seleccionado se oscurece
    circulos[indice].config(
        text="●",
        fg=COLOR_CIRCULO
    )


def mostrar_pregunta():

    global respuesta_seleccionada

    respuesta_seleccionada = None

    pregunta_actual = preguntas[indice_pregunta]

    texto_pregunta.config(
        text=pregunta_actual["pregunta"]
    )

    numero_pregunta.config(
        text=f"Pregunta {indice_pregunta + 1} de {len(preguntas)}"
    )

    # Actualizar las opciones
    for i in range(4):

        textos_respuesta[i].config(
            text=pregunta_actual["opciones"][i]
        )

        # Todas comienzan sin seleccionar
        circulos[i].config(
            text="○",
            fg=COLOR_BORDE
        )

        filas[i].pack(
            fill="x",
            padx=45,
            pady=5
        )

    boton_continuar.pack(pady=20)


def continuar():

    global indice_pregunta, puntuacion

    # Comprobar que se seleccionó una respuesta
    if respuesta_seleccionada is None:

        messagebox.showwarning(
            "Respuesta requerida",
            "Selecciona una respuesta antes de continuar."
        )

        return

    pregunta_actual = preguntas[indice_pregunta]

    respuesta_usuario = pregunta_actual["opciones"][respuesta_seleccionada]

    # Comprobar respuesta correcta
    if respuesta_usuario == pregunta_actual["respuesta"]:
        puntuacion += 1

    indice_pregunta += 1

    # Mostrar siguiente pregunta
    if indice_pregunta < len(preguntas):

        mostrar_pregunta()

    else:

        mostrar_resultado()


def mostrar_resultado():

    texto_pregunta.config(
        text=(
            "¡Cuestionario terminado!\n\n"
            f"Tu puntuación es:\n"
            f"{puntuacion} de {len(preguntas)}"
        )
    )

    numero_pregunta.config(
        text="RESULTADOS"
    )

    for fila in filas:
        fila.pack_forget()

    boton_continuar.pack_forget()

    boton_reiniciar.pack(pady=20)


def reiniciar():

    global indice_pregunta, puntuacion, respuesta_seleccionada

    indice_pregunta = 0
    puntuacion = 0
    respuesta_seleccionada = None

    texto_pregunta.config(
        text="Presiona el botón para comenzar"
    )

    numero_pregunta.config(
        text=""
    )

    for fila in filas:
        fila.pack_forget()

    boton_reiniciar.pack_forget()

    boton_iniciar.pack(pady=20)


# ==========================================
# ENCABEZADO
# ==========================================

titulo = tk.Label(
    ventana,
    text="QUIZ APP",
    font=("Arial", 28, "bold"),
    bg=COLOR_FONDO,
    fg=COLOR_PRINCIPAL
)

titulo.pack(pady=(25, 5))


subtitulo = tk.Label(
    ventana,
    text="Pon a prueba tus conocimientos",
    font=("Arial", 12),
    bg=COLOR_FONDO,
    fg="#64748B"
)

subtitulo.pack(pady=(0, 20))


# ==========================================
# TARJETA
# ==========================================

tarjeta = tk.Frame(
    ventana,
    bg=COLOR_TARJETA,
    highlightthickness=1,
    highlightbackground="#D8DEE6"
)

tarjeta.pack(
    padx=40,
    fill="both",
    expand=True
)


# ==========================================
# PREGUNTA
# ==========================================

texto_pregunta = tk.Label(
    tarjeta,
    text="Presiona el botón para comenzar",
    font=("Arial", 17, "bold"),
    bg=COLOR_TARJETA,
    fg=COLOR_TEXTO,
    wraplength=520,
    justify="center"
)

texto_pregunta.pack(pady=(30, 20))


# ==========================================
# NÚMERO DE PREGUNTA
# ==========================================

numero_pregunta = tk.Label(
    tarjeta,
    text="",
    font=("Arial", 11, "bold"),
    bg=COLOR_TARJETA,
    fg=COLOR_SECUNDARIO
)

numero_pregunta.pack(pady=(0, 15))


# ==========================================
# CREAR OPCIONES
# ==========================================

filas = []
circulos = []
textos_respuesta = []


for i in range(4):

    fila = tk.Frame(
        tarjeta,
        bg=COLOR_TARJETA,
        cursor="hand2"
    )

    fila.bind(
        "<Button-1>",
        lambda evento, indice=i: seleccionar_respuesta(indice)
    )

    # Círculo vacío
    circulo = tk.Label(
        fila,
        text="○",
        font=("Arial", 22),
        bg=COLOR_TARJETA,
        fg=COLOR_BORDE,
        cursor="hand2"
    )

    circulo.pack(
        side="left",
        padx=(0, 10)
    )

    circulo.bind(
        "<Button-1>",
        lambda evento, indice=i: seleccionar_respuesta(indice)
    )

    # Texto de respuesta
    texto = tk.Label(
        fila,
        text="",
        font=("Arial", 12),
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        anchor="w",
        cursor="hand2"
    )

    texto.pack(
        side="left",
        fill="x"
    )

    texto.bind(
        "<Button-1>",
        lambda evento, indice=i: seleccionar_respuesta(indice)
    )

    filas.append(fila)
    circulos.append(circulo)
    textos_respuesta.append(texto)


# ==========================================
# BOTÓN INICIAR
# ==========================================

boton_iniciar = tk.Button(
    tarjeta,
    text="Iniciar cuestionario",
    command=iniciar_cuestionario,
    font=("Arial", 12, "bold"),
    bg=COLOR_PRINCIPAL,
    fg="white",
    activebackground=COLOR_SECUNDARIO,
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=25,
    pady=10
)

boton_iniciar.pack(pady=20)


# ==========================================
# BOTÓN CONTINUAR
# ==========================================

boton_continuar = tk.Button(
    tarjeta,
    text="Continuar",
    command=continuar,
    font=("Arial", 12, "bold"),
    bg=COLOR_PRINCIPAL,
    fg="white",
    activebackground=COLOR_SECUNDARIO,
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=35,
    pady=10
)


# ==========================================
# BOTÓN REINICIAR
# ==========================================

boton_reiniciar = tk.Button(
    tarjeta,
    text="Reiniciar cuestionario",
    command=reiniciar,
    font=("Arial", 12, "bold"),
    bg=COLOR_SECUNDARIO,
    fg="white",
    activebackground=COLOR_PRINCIPAL,
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=25,
    pady=10
)


# ==========================================
# EJECUTAR
# ==========================================

ventana.mainloop()
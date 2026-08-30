# Diagrama de flujo - Quiz App

## Descripción

El siguiente diagrama representa el flujo principal de funcionamiento de la aplicación Quiz App, desde el inicio del cuestionario hasta la presentación de los resultados.

```mermaid
flowchart TD
    A([INICIO]) --> B[Iniciar cuestionario]
    B --> C[Inicializar preguntas y puntuación]
    C --> D[Mostrar pregunta y opciones de respuesta]
    D --> E[Seleccionar respuesta]
    E --> F{¿Se seleccionó una respuesta?}
    
    F -- NO --> E
    F -- SÍ --> G[Registrar respuesta]
    
    G --> H{¿Hay más preguntas?}
    
    H -- SÍ --> D
    H -- NO --> I[Calcular puntuación]
    
    I --> J[Mostrar pantalla de resultados]
    J --> K[Mostrar puntuación obtenida]
    K --> L[Mostrar respuestas correctas]
    L --> M[Mostrar total de preguntas]
    M --> N([FIN])
```

## Relación con las User Stories

El diagrama representa las principales funcionalidades definidas mediante las User Stories del proyecto:

* **US-01:** Iniciar e inicializar el cuestionario.
* **US-02:** Mostrar preguntas, opciones y número de pregunta.
* **US-03:** Seleccionar y registrar respuestas.
* **US-04:** Validar la selección y continuar con la siguiente pregunta.
* **US-05:** Detectar el final, calcular la puntuación y mostrar los resultados.
* **US-06:** Mostrar puntuación, respuestas correctas y total de preguntas.

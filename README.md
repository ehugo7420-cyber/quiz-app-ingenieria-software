# Quiz App

## Descripción del proyecto

Quiz App es una aplicación web de cuestionarios interactivos que permite al usuario responder preguntas de opción múltiple y conocer su resultado al finalizar el cuestionario.

La aplicación será desarrollada como un mini-proyecto de la asignatura de Fundamentos de Ingeniería de Software, aplicando las diferentes fases del proceso de desarrollo de software y una metodología ágil.

## Necesidad que resuelve

La aplicación busca proporcionar una forma sencilla e interactiva de evaluar conocimientos mediante cuestionarios de opción múltiple.

Quiz App permitirá que el usuario responda una serie de preguntas, seleccione sus respuestas y obtenga una puntuación al finalizar el cuestionario.

## Objetivo

Desarrollar una aplicación web de cuestionarios que permita a los usuarios responder preguntas de opción múltiple y consultar su resultado, aplicando conceptos de Ingeniería de Software, trabajo colaborativo, control de versiones y metodología ágil.

## Alcance del proyecto

La primera versión de Quiz App contará con las siguientes funciones:

* Iniciar un cuestionario.
* Mostrar preguntas de opción múltiple.
* Seleccionar una respuesta.
* Avanzar entre las preguntas.
* Finalizar el cuestionario.
* Calcular la puntuación obtenida.
* Mostrar el resultado final.

## Metodología

Para el desarrollo del proyecto se utilizará una metodología ágil, debido a que permite organizar el trabajo mediante tareas, realizar avances de manera incremental y facilitar la colaboración entre los integrantes del equipo.

## Tecnologías

* Python
* Flask
* HTML
* CSS
* JavaScript

## Herramientas

* GitHub
* GitHub Projects
* Visual Studio Code
* draw.io

## Integrantes

* Espinosa Pérez José Hugo
* Martínez Pérez Yadira
* Hernández Banda Oscar
  
## User Stories

### US-01 — Iniciar cuestionario

**Como usuario, quiero iniciar un cuestionario para comenzar a responder las preguntas.**

**Criterios de aceptación:**

- Debe existir un botón para iniciar el cuestionario.
- Al presionar el botón, debe mostrarse la primera pregunta.
- El cuestionario debe comenzar con una puntuación de cero.

### US-02 — Visualizar pregunta

**Como usuario, quiero visualizar una pregunta con varias opciones para poder seleccionar una respuesta.**

**Criterios de aceptación:**

- Debe mostrarse una pregunta.
- Deben mostrarse varias opciones de respuesta.
- Debe indicarse el número de pregunta actual.

### US-03 — Seleccionar respuesta

**Como usuario, quiero seleccionar una respuesta para contestar la pregunta actual.**

**Criterios de aceptación:**

- El usuario debe poder seleccionar una opción.
- Solo debe poder seleccionarse una respuesta por pregunta.
- La respuesta seleccionada debe quedar registrada.

### US-04 — Avanzar a la siguiente pregunta

**Como usuario, quiero avanzar a la siguiente pregunta después de seleccionar una respuesta.**

**Criterios de aceptación:**

- Debe existir un botón para continuar.
- El usuario debe haber seleccionado una respuesta antes de continuar.
- Al continuar debe mostrarse la siguiente pregunta.

### US-05 — Finalizar cuestionario

**Como usuario, quiero finalizar el cuestionario después de responder todas las preguntas.**

**Criterios de aceptación:**

- El cuestionario debe terminar después de responder la última pregunta.
- El sistema debe calcular la puntuación obtenida.
- Debe mostrarse la pantalla de resultados.

### US-06 — Consultar resultado

**Como usuario, quiero visualizar mi resultado para conocer cuántas respuestas fueron correctas.**

**Criterios de aceptación:**

- Debe mostrarse la puntuación obtenida.
- Debe mostrarse el número de respuestas correctas.
- Debe mostrarse el total de preguntas.

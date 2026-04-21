# Sistema de Diagnóstico ISSBC - Arquitectura MVC

**Integrantes del Equipo:** 
- Alejandro Gallardo Marqués  
- José Pablo de la Haba Márquez  
- Manuel Delgado Márquez  

**Asignatura:** Ingeniería de Sistemas y Software Basados en Conocimiento (ISSBC)  
**Universidad:** Universidad de Córdoba (Curso 2025/2026)  

---

## 1. Dominio Elegido y Breve Descripción
El dominio de conocimiento seleccionado para esta aplicación es el **Diagnóstico de Mecánica en Motores de Combustión Interna**. 

El sistema está diseñado para asistir a operarios mecánicos en la identificación de averías en vehículos. A través de una interfaz parametrizable, el usuario puede introducir observables físicos (como nivel de ruido, temperatura) y síntomas específicos (humos, vibraciones, pérdida de potencia) categorizados por el tipo de motor y el sistema sospechoso. La aplicación actúa como puente hacia un Modelo de Lenguaje (LLM) que evalúa estos datos para generar hipótesis rankeadas, una justificación trazable y un diagnóstico final con recomendaciones de actuación.

---

## 2. Instrucciones de Ejecución
Para ejecutar la aplicación correctamente, es necesario disponer de un entorno con **Python 3** y la librería gráfica **PyQt5**.

**Pasos para la ejecución:**
1. Abra una terminal o consola de comandos en el directorio del proyecto.
2. Instale la librería gráfica (si no dispone de ella) ejecutando:
   `pip install PyQt5`
3. Ejecute el archivo lanzador principal:
   `python appDiagnostico.py`

---

## 3. Descripción de la Arquitectura MVC Usada
El código fuente ha sido estructurado estrictamente por nuestro equipo bajo el paradigma **Modelo-Vista-Controlador (MVC)**, garantizando una separación clara de responsabilidades:

* **Modelo (`modeloDiagnostico.py`):** Mantiene el estado y los datos. Se encarga de leer la ontología del dominio desde el archivo `config_sintomas.json`, gestionar la lista de PDFs aportados extrayendo sus metadatos, y contiene un *stub* que simula las respuestas del LLM. No realiza operaciones gráficas.
* **Controlador (`controladorDiagnostico.py`):** Coordina el flujo. Recibe los eventos de la vista, invoca al modelo para simular la petición al LLM y decide qué datos se retornan a la interfaz.
* **Vista (`vistaDiagnostico.py`):** Interfaz gráfica desarrollada en PyQt5. Captura la entrada del usuario y presenta los datos del modelo. No realiza inferencias.

---

## 4. Explicación del Modo Local/Web y su Reflejo en la UI
La aplicación permite seleccionar el modo de conocimiento que utilizará el LLM, lo cual tiene un reflejo directo en la Interfaz de Usuario (UI):

* **Modo Local ("Usar Sólo PDFs locales"):** El sistema limita el contexto del LLM estrictamente a los documentos PDF proporcionados por el usuario. En la interfaz, tras generar el diagnóstico, el botón de "Fuentes Web Utilizadas" permanece deshabilitado.
* **Modo Web ("Toda la información fiable (PDFs y Web)"):** El sistema permite al LLM incorporar información fiable de internet además de los PDFs locales. En la UI, tras el diagnóstico, el botón "Fuentes Web Utilizadas" se habilita. Al pulsarlo, se abre una ventana que muestra de forma ordenada y trazable las fuentes consultadas (Título, URL, fragmento usado y fecha de acceso).
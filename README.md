💬 Chat Local con LLM — Ollama + Python + Tkinter

Aplicación de escritorio desarrollada en Python que permite interactuar con modelos de lenguaje (LLM) ejecutados localmente mediante Ollama, medir el tiempo de respuesta y comparar el rendimiento entre distintos modelos.

📌 Características

La aplicación permite:

Enviar mensajes a modelos de IA ejecutados localmente

Seleccionar el modelo desde la interfaz gráfica

Medir el tiempo de respuesta automáticamente

Comparar rendimiento entre modelos pequeños, medianos y grandes

Generar una gráfica comparativa de rendimiento

🧠 Modelos evaluados

En el proyecto se evaluaron los siguientes modelos:

gemma2:2b → Muy rápido, ideal para tareas simples

llama3.2:3b → Buen equilibrio entre velocidad y calidad

llama3.1:8b → Mejor calidad de respuesta, pero más lento

🛠️ Tecnologías utilizadas

Python 3

Tkinter (interfaz gráfica)

Requests (consumo de la API de Ollama)

Ollama (ejecución local de modelos LLM)

Matplotlib (gráfica de resultados)

Markdown (documentación)

💻 Requisitos del sistema

Para ejecutar correctamente el proyecto se recomienda:

Windows 10 o superior

Python 3.9 o superior

8 GB de RAM (recomendado)

Ollama instalado
📥 Instalación de Ollama

Descargar Ollama desde el sitio oficial:

https://ollama.com/download

Luego descargar los modelos:

ollama pull gemma2:2b
ollama pull llama3.2:3b
ollama pull llama3.1:8b
⚙️ Instalación del proyecto

Clonar el repositorio:

git clone https://github.com/TU_USUARIO/mi-chat-llm.git

Entrar a la carpeta:

cd mi-chat-llm

Crear entorno virtual:

python -m venv venv

Activar entorno virtual (Windows):

venv\Scripts\activate

Instalar dependencias:

pip install -r requirements.txt
▶️ Ejecución de la aplicación

Ejecutar el chat local:

python main.py

Luego podrás:

Escribir un mensaje

Seleccionar el modelo

Enviar la solicitud

Ver el tiempo de respuesta en pantalla

📊 Gráfica de rendimiento

El proyecto incluye un archivo para generar una gráfica comparativa de los modelos:

python grafica.py

La gráfica muestra el tiempo de respuesta de cada modelo según la complejidad del prompt.

📄 Análisis de rendimiento

El análisis completo se encuentra en el archivo:

ANALISIS.md

En este documento se comparan:

Tiempo de respuesta

Complejidad del prompt

Calidad de respuesta

Rendimiento general de los modelos

🎯 Objetivo del proyecto

El objetivo principal de este proyecto es analizar el rendimiento de modelos de lenguaje ejecutados localmente y demostrar cómo se pueden integrar en aplicaciones reales desarrolladas en Python.

👩‍💻 Autor

Proyecto desarrollado para la Actividad 3
Curso: Aplicación de Apps de IA
SENA 

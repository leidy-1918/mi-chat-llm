Análisis de rendimiento de modelos LLM en entorno local
1. Modelos evaluados

En este experimento se evaluaron tres modelos de lenguaje ejecutados localmente mediante Ollama, con el objetivo de analizar su rendimiento en tiempo de respuesta y calidad de salida.

Los modelos evaluados fueron:

gemma2:2b

llama3.2:3b

llama3.1:8b

Todos los modelos fueron probados utilizando exactamente los mismos prompts, garantizando así una comparación justa entre ellos.

2. Prompts utilizados

Para evaluar el comportamiento de los modelos, se definieron tres niveles de complejidad:

Prompt simple

Explica en una oración qué es Machine Learning.

Prompt medio

Explica la diferencia entre una red neuronal de una capa y una red profunda con 10 capas.

Prompt complejo

Escribe un código en Python de aproximadamente 20 líneas que utilice la librería requests para consumir la API de Ollama.

3. Tabla general de resultados
Modelo	   Parámetros	Prompt simple	Prompt medio	Prompt complejo	  Calidad (1-5)
gemma2:2b	~2B	        ___  seg	    46.87 seg        108.59 seg	       3
llama3.2:3b	~3B	        ___ seg	        100.83 seg	     83.19 seg	       4
llama3.1:8b	~8B	        ___ seg	        154.39 seg	     248.29 seg	       5

4. Resultados por tipo de prompt
Prompt medio
Modelo	          Tiempo promedio
gemma2:2b	       46.87 seg
llama3.2:3b	       100.83 seg
llama3.1:8b	       154.39 seg

Prompt complejo
Modelo	          Tiempo promedio
gemma2:2b	       108.59 seg
llama3.2:3b	       83.19 seg
llama3.1:8b	       248.29 seg

5. Análisis de rendimiento

A partir de los resultados obtenidos, se puede observar que el tiempo de respuesta aumenta a medida que crece el tamaño del modelo (número de parámetros).

El modelo gemma2:2b presentó el mejor rendimiento en prompts simples y de complejidad media, siendo el más rápido en responder. Sin embargo, cuando el prompt requiere mayor procesamiento, como en la generación de código, su tiempo de respuesta aumenta.

El modelo llama3.2:3b mostró un comportamiento más equilibrado, manteniendo tiempos aceptables incluso en prompts complejos, lo que lo convierte en una opción intermedia entre velocidad y calidad.

El modelo llama3.1:8b generó respuestas más completas y detalladas, pero presentó el mayor tiempo de respuesta, lo cual puede afectar su uso en entornos donde se requiere interacción rápida.

6. Comparación general
Modelo	    Velocidad	 Calidad de respuesta	 Rendimiento general
gemma2:2b	 Alta	         Media	               Ideal para tareas simples
llama3.2:3b	 Media	         Alta	               Buen equilibrio
llama3.1:8b	 Baja	        Muy alta	           Potente pero lento en local

7. Conclusión

Existe una relación directa entre el tamaño del modelo y el tiempo de respuesta cuando se ejecutan modelos LLM en un entorno local.

Los modelos pequeños ofrecen respuestas más rápidas y son adecuados para tareas simples o chat básico.
Los modelos intermedios representan un equilibrio entre velocidad y calidad.
Los modelos grandes ofrecen respuestas más completas y precisas, pero requieren mayor tiempo de procesamiento.
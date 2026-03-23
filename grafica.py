import matplotlib.pyplot as plt
import numpy as np

modelos = ['gemma2:2b', 'llama3.2:3b', 'llama3.1:8b']

t_simple = [10.9, 5.37, 72.46]   # cambia si quieres
t_medio = [0, 0, 0]               # aquí pones tus datos
t_complejo = [0, 0, 0]            # aquí pones tus datos

x = np.arange(len(modelos))
width = 0.25

plt.figure(figsize=(10,6))

plt.bar(x - width, t_simple, width, label='Prompt simple')
plt.bar(x, t_medio, width, label='Prompt medio')
plt.bar(x + width, t_complejo, width, label='Prompt complejo')

plt.xlabel('Modelo')
plt.ylabel('Tiempo (segundos)')
plt.title('Tiempo de respuesta vs Modelo y Complejidad')

plt.xticks(x, modelos)
plt.legend()

plt.tight_layout()
plt.savefig('grafica_tiempos.png')

plt.show()
import pandas as pd
import matplotlib.pyplot as plt

# Cargar CSV de BehaviorSpace (saltando las primeras 6 filas de metadatos de NetLogo)
df = pd.read_csv('segregacion_espacial.csv', skiprows=6)

# Renombrar columnas para facilitar manejo (ajustar nombres exactos según tu exportación)
df = df.rename(columns={
    'umbral_similitud': 'umbral',
    '%_similitud_real': 'similitud_real',
    '[step]': 'ticks'
})

# Agrupar por umbral y calcular media y desviación estándar
stats = df.groupby('umbral').agg(
    sim_mean=('similitud_real', 'mean'),
    sim_std=('similitud_real', 'std'),
    ticks_mean=('ticks', 'mean'),
    ticks_std=('ticks', 'std')
).reset_index()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Gráfica 1: Umbral vs Similitud Real
ax1.errorbar(stats['umbral'], stats['sim_mean'], yerr=stats['sim_std'],
             fmt='-o', capsize=5, label='Similitud Real Promedio')
ax1.plot([10, 80], [10, 80], '--', color='gray', label='Referencia y = x')
ax1.set_title('Tolerancia Individual vs. Segregación Macroscópica')
ax1.set_xlabel('Umbral de Similitud (%)')
ax1.set_ylabel('% Similitud Real Promedio')
ax1.grid(True, alpha=0.3)
ax1.legend()

# Gráfica 2: Umbral vs Ticks de Convergencia
ax2.errorbar(stats['umbral'], stats['ticks_mean'], yerr=stats['ticks_std'],
             fmt='-s', color='darkorange', capsize=5)
ax2.set_title('Tiempo de Convergencia según Umbral')
ax2.set_xlabel('Umbral de Similitud (%)')
ax2.set_ylabel('Ticks Promedio hasta Convergencia')
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('graficas_schelling.png', dpi=300)
plt.show()
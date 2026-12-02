import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('comportamiento_colectivo.csv', skiprows=6)
df = df.rename(columns={
    'peso_alineacion': 'alineacion',
    'polarizacion': 'pol',
    'vecinos_promedio': 'vecinos'
})

stats = df.groupby('alineacion').agg(
    pol_mean=('pol', 'mean'),
    pol_std=('pol', 'std'),
    vec_mean=('vecinos', 'mean'),
    vec_std=('vecinos', 'std')
).reset_index()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Gráfica 1: Transición de fase Orden-Desorden
ax1.errorbar(stats['alineacion'], stats['pol_mean'], yerr=stats['pol_std'],
             fmt='-o', capsize=5, color='navy', label='Polarización Promedio')
ax1.axhline(0.85, color='red', linestyle='--', label='Umbral Sincronización (0.85)')
ax1.set_title('Transición de Fase: Orden vs. Desorden')
ax1.set_xlabel('Peso de Alineación')
ax1.set_ylabel('Polarización Global (0 a 1)')
ax1.set_ylim(0, 1.05)
ax1.grid(True, alpha=0.3)
ax1.legend()

# Gráfica 2: Agrupamiento espacial
ax2.errorbar(stats['alineacion'], stats['vec_mean'], yerr=stats['vec_std'],
             fmt='-s', capsize=5, color='teal')
ax2.set_title('Cohesión Espacial según Peso de Alineación')
ax2.set_xlabel('Peso de Alineación')
ax2.set_ylabel('Vecinos Promedio en Radio de Visión')
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('graficas_boids.png', dpi=300)
plt.show()

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('hormigas_resultados.csv', skiprows=6)
df = df.rename(columns={
    'tasa_evaporacion': 'evap',
    'comida_recolectada': 'comida',
    '%_visitas_A': 'pct_A',
    '%_visitas_B': 'pct_B'
})

stats = df.groupby('evap').agg(
    comida_mean=('comida', 'mean'),
    comida_std=('comida', 'std'),
    A_mean=('pct_A', 'mean'),
    A_std=('pct_A', 'std'),
    B_mean=('pct_B', 'mean')
).reset_index()

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Gráfica 1: Tasa de evaporación vs Comida recolectada
ax1.errorbar(stats['evap'], stats['comida_mean'], yerr=stats['comida_std'],
             fmt='-o', capsize=5, color='forestgreen')
ax1.set_title('Eficiencia de Recolección vs. Evaporación')
ax1.set_xlabel('Tasa de Evaporación')
ax1.set_ylabel('Comida Recolectada Promedio')
ax1.grid(True, alpha=0.3)

# Gráfica 2: Barras comparativas Fuente A vs Fuente B
x = np.arange(len(stats['evap']))
width = 0.35
ax2.bar(x - width/2, stats['A_mean'], width, label='Fuente A (Cercana: 12,12)', color='royalblue')
ax2.bar(x + width/2, stats['B_mean'], width, label='Fuente B (Lejana: -20,-20)', color='coral')
ax2.set_xticks(x)
ax2.set_xticklabels(stats['evap'])
ax2.set_title('Explotación Relativa: Fuente Cercana vs. Lejana')
ax2.set_xlabel('Tasa de Evaporación')
ax2.set_ylabel('% de Viajes Realizados')
ax2.legend()
ax2.grid(True, axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('graficas_hormigas.png', dpi=300)
plt.show()

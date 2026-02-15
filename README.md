# ajuste-lab02

Ajuste lineal de M (magnificación) en función de di (distancia imagen) para el laboratorio 2 de Óptica y Ondas.

Genera un gráfico con los datos experimentales, la recta de ajuste y la recta teórica, e imprime los resultados del ajuste (pendiente, intercepto, R², f computada, R computado y error porcentual).

## Ejecutar

Con uv:

```bash
uv run python main.py
```

uv se encarga de crear el entorno virtual e instalar las dependencias automáticamente.

Sin uv:

```bash
pip install numpy matplotlib scipy
python main.py
```
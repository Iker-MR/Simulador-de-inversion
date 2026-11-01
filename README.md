# Simulador de inversión

Dashboard en Streamlit que calcula cómo evoluciona una inversión con interés compuesto, la representa en gráficas y permite descargar los resultados en CSV.

## Qué hace

- Calcula el capital año a año a partir de la inversión inicial, el rendimiento y el plazo.
- Muestra la evolución en una gráfica interactiva y resume el valor final y la ganancia total.
- Formatea los importes en euros con convención europea.
- Exporta la tabla de resultados a CSV.

## Decisiones técnicas

- **Lógica separada de la interfaz:** los cálculos viven en `calculos.py` y el formato en `formato.py`, así que se prueban sin arrancar Streamlit.
- **Formato sin `locale`:** `formato_eur` evita `locale.setlocale`, que cambia un estado global del proceso y puede no estar disponible en contenedores.
- **Tests:** 14 tests con pytest cubren los cálculos, el formato y la aplicación.

## Tecnologías

Python · Streamlit · Pandas · NumPy · Plotly · pytest

## Ejecutar en local

```bash
git clone https://github.com/Iker-MR/Simulador-de-inversion.git
cd Simulador-de-inversion
python -m venv .venv
source .venv/bin/activate      # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Tests

```bash
python -m pytest
```

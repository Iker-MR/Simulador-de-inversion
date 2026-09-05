"""Pure investment-calculation helpers, independent of any UI framework."""


def calcular_evolucion(inversion_inicial: float, rendimiento: float, años: int) -> list[float]:
    """Compute the compound-interest evolution series.

    Reproduces the original inline loop from app.py: starts at
    ``inversion_inicial`` and, for each of ``años`` additional years,
    multiplies the running capital by ``(1 + rendimiento / 100)``.

    Returns a list with exactly ``años + 1`` elements, where element 0
    equals ``inversion_inicial`` and each following element equals the
    previous one multiplied by ``(1 + rendimiento / 100)``.
    """
    valores = []
    capital = inversion_inicial
    for _ in range(años + 1):
        valores.append(capital)
        capital = capital * (1 + rendimiento / 100)
    return valores

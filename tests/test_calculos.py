import pytest

from calculos import calcular_evolucion


def test_cero_anos():
    """0 years: range(0 + 1) yields a single iteration -> one element."""
    resultado = calcular_evolucion(inversion_inicial=1000, rendimiento=7, años=0)
    assert resultado == [1000]


def test_un_ano():
    resultado = calcular_evolucion(inversion_inicial=1000, rendimiento=10, años=1)
    assert resultado == pytest.approx([1000, 1100.0])


def test_crecimiento_multi_anio():
    resultado = calcular_evolucion(inversion_inicial=1000, rendimiento=7, años=10)
    assert len(resultado) == 11
    for i in range(1, len(resultado)):
        assert resultado[i] == pytest.approx(resultado[i - 1] * 1.07)


def test_rendimiento_cero_por_ciento():
    resultado = calcular_evolucion(inversion_inicial=500, rendimiento=0, años=5)
    assert resultado == pytest.approx([500] * 6)


def test_rendimiento_diez_por_ciento():
    resultado = calcular_evolucion(inversion_inicial=1000, rendimiento=10, años=3)
    assert resultado == pytest.approx([1000, 1100.0, 1210.0, 1331.0])


def test_inversion_inicial_minima():
    resultado = calcular_evolucion(inversion_inicial=50, rendimiento=7, años=1)
    assert resultado == pytest.approx([50, 53.5])


def test_inversion_inicial_maxima():
    resultado = calcular_evolucion(inversion_inicial=2000, rendimiento=7, años=1)
    assert resultado == pytest.approx([2000, 2140.0])

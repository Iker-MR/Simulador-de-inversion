from formato import formato_eur


def test_formato_eur_mil():
    assert formato_eur(1000.0) == "1.000,00 €"


def test_formato_eur_cero():
    assert formato_eur(0.0) == "0,00 €"


def test_formato_eur_decimales():
    assert formato_eur(1234.5) == "1.234,50 €"


def test_formato_eur_millon():
    assert formato_eur(1000000.0) == "1.000.000,00 €"

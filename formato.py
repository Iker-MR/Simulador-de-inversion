"""Pure EU-locale currency formatting helpers, independent of any UI framework.

Deliberately avoids ``locale.setlocale`` because it mutates process-global
state (unsafe under concurrent/threaded servers and often unavailable on
containers where the ``es_ES``/``de_DE`` locale is not installed).
"""


def formato_eur(valor: float) -> str:
    """Format ``valor`` as an EU-style euro amount, e.g. ``1.000,00 €``.

    Uses ``.`` as the thousands separator and ``,`` as the decimal separator,
    with the euro sign suffixed after a space.
    """
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "_").replace(".", ",").replace("_", ".")
    return f"{texto} €"

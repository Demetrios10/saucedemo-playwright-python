"""Converte rótulos monetários do SauceDemo em centavos comparáveis."""

from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

CENT = Decimal("0.01")


def money(text: str) -> Decimal:
    amount = Decimal(text.rsplit("$", 1)[-1].strip())
    if not amount.is_finite():
        raise InvalidOperation("O valor monetário deve ser finito.")
    # O site pode exibir resíduos de ponto flutuante no subtotal.
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)

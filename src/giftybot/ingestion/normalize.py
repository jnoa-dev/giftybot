from decimal import Decimal, InvalidOperation


def parse_price(raw: str) -> Decimal:
    """Convierte un precio en texto (por ejemplo '1,199.90') a Decimal positivo."""
    texto = raw.strip().replace(",", "")
    try:
        valor = Decimal(texto)
    except InvalidOperation as exc:
        raise ValueError(f"precio invalido {raw!r}") from exc
    if valor <= 0:
        raise ValueError(f"precio no positivo {raw!r}")
    return valor

def should_retry(status_code: int) -> bool:
    """Diz se vale a pena repetir a requisição."""
    return status_code == 429 or 500 <= status_code <= 599


def backoff_delay(attempt: int) -> int:
    """Segundos de espera depois da tentativa de número `attempt`."""

    return 2 ** (attempt - 1) # Exponencial: 1, 2, 4, 8, ...
 


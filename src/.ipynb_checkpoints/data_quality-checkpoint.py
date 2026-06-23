def validar_cpf(cpf: str) -> bool:
    """
    Valida se um CPF possui 11 dígitos numéricos.
    Esta validação é simplificada para fins didáticos.
    """
    if cpf is None:
        return False
    cpf = "".join(filter(str.isdigit, str(cpf)))
    return len(cpf) == 11


def validar_valor_transacao(valor: float) -> bool:
    """
    Garante que o valor da transação seja positivo.
    """
    try:
        return float(valor) > 0
    except (TypeError, ValueError):
        return False


def validar_status_conta(status: str) -> bool:
    """
    Verifica se o status da conta é válido.
    """
    return status in {"ativa", "inativa"}

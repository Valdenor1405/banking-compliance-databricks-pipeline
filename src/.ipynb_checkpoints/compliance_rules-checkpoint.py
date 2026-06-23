from datetime import datetime

def flag_valor_alto(valor: float, limite: float = 10000) -> bool:
    return float(valor) > limite


def flag_conta_inativa(status_conta: str) -> bool:
    return status_conta == "inativa"


def flag_cliente_alto_risco(perfil_risco: str) -> bool:
    return perfil_risco == "alto"


def flag_fora_horario(hora: str) -> bool:
    """
    Considera fora do horário comercial transações antes das 08:00 ou após 18:00.
    """
    h = datetime.strptime(hora, "%H:%M:%S").hour
    return h < 8 or h > 18


def calcular_score(valor_alto, conta_inativa, alto_risco, fora_horario, multiplas):
    return (
        int(valor_alto) * 30 +
        int(conta_inativa) * 40 +
        int(alto_risco) * 20 +
        int(fora_horario) * 10 +
        int(multiplas) * 15
    )


def classificar_alerta(score: int) -> str:
    if score >= 70:
        return "critico"
    if score >= 40:
        return "alto"
    if score >= 20:
        return "medio"
    return "baixo"

from src.compliance_rules import (
    flag_valor_alto,
    flag_conta_inativa,
    flag_cliente_alto_risco,
    flag_fora_horario,
    calcular_score,
    classificar_alerta,
)

def test_flags_compliance():
    assert flag_valor_alto(15000) is True
    assert flag_conta_inativa("inativa") is True
    assert flag_cliente_alto_risco("alto") is True
    assert flag_fora_horario("03:15:00") is True

def test_score_e_classificacao():
    score = calcular_score(True, True, True, False, False)
    assert score == 90
    assert classificar_alerta(score) == "critico"

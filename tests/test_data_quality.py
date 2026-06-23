from src.data_quality import validar_cpf, validar_valor_transacao, validar_status_conta

def test_validar_cpf():
    assert validar_cpf("12345678901") is True
    assert validar_cpf("123") is False

def test_validar_valor_transacao():
    assert validar_valor_transacao(100) is True
    assert validar_valor_transacao(-10) is False

def test_validar_status_conta():
    assert validar_status_conta("ativa") is True
    assert validar_status_conta("bloqueada") is False

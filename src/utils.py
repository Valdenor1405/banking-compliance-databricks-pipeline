def normalizar_colunas(colunas):
    """
    Normaliza nomes de colunas para padrão snake_case simplificado.
    """
    return [c.strip().lower().replace(" ", "_") for c in colunas]

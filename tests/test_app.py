import os


def validar_conteudo_feedback(texto: str) -> bool:
    if not texto or not texto.strip():
        return False
    return len(texto.strip()) <= 1000


def classificar_categoria_feedback(categoria: str) -> str:
    categorias_validas = {"elogio", "sugestao", "reclamacao", "duvida"}
    chave = (categoria or "").strip().lower()
    return chave if chave in categorias_validas else "geral"


def test_validar_conteudo_feedback():
    assert validar_conteudo_feedback("Melhorar iluminação da sala 102") is True
    assert validar_conteudo_feedback("   ") is False
    assert validar_conteudo_feedback("") is False


def test_classificar_categoria_feedback():
    assert classificar_categoria_feedback("Sugestao") == "sugestao"
    assert classificar_categoria_feedback("ELOGIO") == "elogio"
    assert classificar_categoria_feedback("inexistente") == "geral"
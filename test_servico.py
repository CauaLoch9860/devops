# test_servico.py
import pytest
from servico import cadastrar_usuario

def test_cadastro_usuario_valido():
    resultado = cadastrar_usuario("João")
    assert resultado[1] == "João"

def test_cadastro_usuario_invalido():
    with pytest.raises(ValueError):
        cadastrar_usuario(None)

    with pytest.raises(ValueError):
        cadastrar_usuario(123)

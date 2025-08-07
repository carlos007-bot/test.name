import funcao_pytest

def test_soma():
    assert funcao_pytest.soma(2, 3) == 5
    assert funcao_pytest.soma(-1, 1) == 0


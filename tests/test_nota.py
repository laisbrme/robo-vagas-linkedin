import pytest

from avaliar_vagas import calcular_score


@pytest.mark.parametrize(
    "stack, senioridade, localizacao, evita, esperado",
    [
        ("alta", "junior", "ok", False, 85),
        ("media", "junior", "ok", False, 60),
        ("alta", "acima", "ok", False, 39),  # acima de júnior nunca é enviada
        ("alta", "junior", "ok", True, 55),  # tecnologia evitada só perde pontos
        ("alta", "junior", "incompativel", False, 35),
    ],
)
def test_calcular_score(stack, senioridade, localizacao, evita, esperado):
    resposta = {
        "stack": stack,
        "senioridade": senioridade,
        "localizacao": localizacao,
        "evita_tecnologia": evita,
    }
    assert calcular_score(resposta) == esperado
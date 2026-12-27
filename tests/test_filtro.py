import pytest

from filtrar_vagas import passa_no_filtro


@pytest.mark.parametrize(
    "titulo, esperado",
    [
        ("Full-Stack Engineer", True),
        ("Engenheiro(a) de Software Jr", True),
        ("Analista de Sistemas Júnior", True),
        ("Cientista de Dados Júnior", True),
        ("Desenvolvedora Sr.", False),
        ("Desenvolvedor Jr/Pl", False),
        ("Desenvolvedor ASP.NET", False),
        ("Desenvolvedor Golang", False),
    ],
)
def test_filtro_por_titulo(titulo, esperado):
    assert passa_no_filtro({"title": titulo}) is esperado


@pytest.mark.parametrize(
    "empresa, esperado",
    [
        ("Alignerr", False),
        ("BAIRESDEV", False),
        ("Outra Empresa", True),
    ],
)
def test_filtro_por_empresa(empresa, esperado):
    vaga = {"title": "Desenvolvedor Jr", "companyName": empresa}
    assert passa_no_filtro(vaga) is esperado
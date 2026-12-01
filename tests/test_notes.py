import pytest

from gestion_notes.notes import (
    admis,
    mention,
    moyenne,
    moyenne_promotion,
    taux_reussite,
)


def test_moyenne_simple():
    assert moyenne([10, 12, 14]) == 12


def test_mentions():
    assert mention(8) == "Ajourné"
    assert mention(11) == "Passable"
    assert mention(13) == "Assez bien"
    assert mention(15) == "Bien"
    assert mention(17.5) == "Très bien"


def test_admis():
    assert admis(10)
    assert not admis(9.99)


def test_moyenne_ponderee():
    assert moyenne([10, 20], [1, 3]) == 17.5


def test_coefficients_et_notes_de_longueurs_differentes():
    with pytest.raises(ValueError, match="autant de coefficients"):
        moyenne([10, 12], [1])


def test_taux_reussite():
    # 3 étudiants sur 4 ont 10 ou plus -> 75 %
    assert taux_reussite([8, 10, 12, 15]) == 75


def test_moyenne_promotion():
    assert moyenne_promotion([10, 12, 14]) == 12

def test_moyenne_liste_vide_leve_value_error():
    with pytest.raises(ValueError):
        moyenne([])


def test_mention_frontiere_17_99_et_18():
    assert mention(17.99) == "Très bien"
    assert mention(18) == "Excellent"
    assert mention(18.0) == "Excellent"

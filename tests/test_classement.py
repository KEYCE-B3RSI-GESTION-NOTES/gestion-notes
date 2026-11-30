from gestion_notes.classement import classer


def test_premier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[0] == (1, "Carine", 17)


def test_dernier():
    etudiants = {"Abena": [12, 14], "Carine": [16, 18], "Daouda": [9, 8]}
    assert classer(etudiants)[-1][1] == "Daouda"


def test_ex_aequo_classes_par_ordre_alphabetique():
    etudiants = {"Bruno": [14], "Alice": [14], "Carine": [17]}
    noms = [ligne[1] for ligne in classer(etudiants)]
    assert noms == ["Carine", "Alice", "Bruno"]

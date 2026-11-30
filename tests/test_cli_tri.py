from gestion_notes.__main__ import main

DONNEES = "Abena;12;14\nCarine;16;18\nBella;10;11\n"


def noms_affiches(capsys):
    lignes = capsys.readouterr().out.splitlines()[:3]
    return [ligne.split()[1] for ligne in lignes]


def test_tri_par_moyenne_par_defaut(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text(DONNEES, encoding="utf-8")
    main([str(fichier)])
    assert noms_affiches(capsys) == ["Carine", "Abena", "Bella"]


def test_tri_par_nom(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text(DONNEES, encoding="utf-8")
    main([str(fichier), "--tri", "nom"])
    assert noms_affiches(capsys) == ["Abena", "Bella", "Carine"]

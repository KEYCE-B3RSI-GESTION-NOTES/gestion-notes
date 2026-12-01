import json

from gestion_notes.__main__ import main


def test_option_json(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nCarine;16;18\n", encoding="utf-8")
    sortie = tmp_path / "classement.json"
    main([str(fichier), "--json", str(sortie)])
    donnees = json.loads(sortie.read_text(encoding="utf-8"))
    assert [ligne["nom"] for ligne in donnees] == ["Carine", "Abena"]

from gestion_notes.__main__ import main


def test_cli_ignore_etudiant_sans_note_et_ecrit_sur_stderr(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text(
        "Abena;12;14\nSansNote;\nCarine;16;18\n",
        encoding="utf-8",
    )

    main([str(fichier)])
    captured = capsys.readouterr()

    assert "Carine" in captured.out
    assert "Abena" in captured.out
    assert "SansNote" not in captured.out
    assert "SansNote" in captured.err
    assert captured.err.strip() != ""

"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention ,moyenne_promotion, taux_reussite



def afficher(lignes):
    """Affiche les lignes (rang, nom, moyenne) du classement."""
    for rang, nom, moy in lignes:
        statut = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy):<10} {statut}")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="gestion_notes", description="Classement d'une promotion")
    parser.add_argument("fichier", help="fichier CSV de notes (nom;note1;note2;...)")
    parser.add_argument("--export", metavar="FICHIER", help="exporter le classement en CSV")
    parser.add_argument("--json", metavar="FICHIER", help="exporter le classement en JSON")
    parser.add_argument(
        "--tri", choices=["nom", "moyenne"], default="moyenne", help="ordre d'affichage"
    )
    args = parser.parse_args(argv)

    donnees = lire_csv(args.fichier)
    donnees_valides = {}
    for nom, notes in donnees.items():
        if not notes:
            print(
                f"Avertissement : {nom} n'a aucune note, étudiant ignoré.",
                file=sys.stderr,
            )
            continue
        donnees_valides[nom] = notes
    lignes = classer(donnees_valides)
    if args.tri == "nom":
        lignes = sorted(lignes, key=lambda ligne: ligne[1])
    afficher(lignes)
    moyennes = [moy for _, _, moy in lignes]
    if moyennes:
        print(
            f"Promotion : moyenne {moyenne_promotion(moyennes):.2f}, "
            f"réussite {taux_reussite(moyennes):.0f} %"
        )
    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")
    if args.json:
        exporter_json(lignes, args.json)
        print(f"Classement exporté dans {args.json}")


if __name__ == "__main__":
    main()

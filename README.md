# gestion-notes

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

C'est le dépôt de départ du TP final du cours « Versionning avec Git et GitHub » (Bachelor 3, KEYCE). Le code est volontairement simple : ce qui compte dans ce TP, c'est la façon dont votre équipe le fait évoluer avec Git et GitHub.

## Installation

Prérequis : Python 3.10 ou plus récent et Git.

```bash
git clone https://github.com/KEYCE-B3RSI-GESTION-NOTES/gestion-notes.git
cd gestion-notes
```

Créez ensuite un environnement virtuel et installez le projet, selon votre système.

**Windows (Git Bash)**

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -e ".[dev]"
```

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

**Linux et macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --tri nom
python -m gestion_notes donnees/exemple.csv --export classement.csv --json classement.json
```

| Option | Rôle |
|---|---|
| `--tri nom` ou `--tri moyenne` | ordre d'affichage (par moyenne par défaut) |
| `--export FICHIER` | exporte le classement en CSV |
| `--json FICHIER` | exporte le classement en JSON |

Exemple de sortie :

```text
  1  Carine        17.00  Très bien  Admis
  2  Emmanuel      15.00  Bien       Admis
  3  Abena         13.00  Assez bien Admis
  4  Bella         13.00  Assez bien Admis
  5  Fanta         11.00  Passable   Admis
  6  Daouda         9.33  Ajourné    Ajourné
Promotion : moyenne 13.05 | médiane 13.00 | écart 7.67 | réussite 83.3 %
```

Un étudiant sans aucune note est ignoré avec un avertissement.

## Site du projet

Les dernières versions et la liste des changements sont sur le site du projet :
https://keyce-b3rsi-gestion-notes.github.io/gestion-notes/

## Tests

```bash
pytest
ruff check .
```

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `gestion_notes/` | le code (notes, classement, statistiques, lecture et export CSV) |
| `tests/` | les tests pytest |
| `donnees/` | un fichier de notes d'exemple |
| `site/` | le modèle de la page GitHub Pages du projet |
| `outils/` | création des labels, milestones et issues ; génération du site |

## Pour l'équipe

1. Complétez `EQUIPE.md`.
2. Créez les labels, milestones et issues : `python outils/initialiser_github.py --repo <organisation>/<depot>`.
3. Lisez l'énoncé du TP : les règles de branches, de commits et de revue y sont décrites.

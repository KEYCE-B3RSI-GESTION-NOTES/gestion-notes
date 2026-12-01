# Guide de contribution

## Branches (GitFlow)
- `main` : versions publiées, protégée.
- `develop` : intégration, protégée.
- `feature/<numéro>-<sujet>` ou `fix/<numéro>-<sujet>` : créées depuis `develop`.
- `release/<version>` : créée depuis `develop` pour préparer une version.
- `hotfix/<version>` : créée depuis `main` pour corriger la production.

Personne ne pousse directement sur `main` ni `develop`. Pas de `git push --force` sur une branche partagée.

## Messages de commit (Conventional Commits)
Format : `type(portée): description`

Types : `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`.
Exemple : `feat(notes): moyenne pondérée`

Un commit = une modification logique. Pas de commit « wip » ni « correction typo ».

## Pull requests et revues
1. Nettoyer la branche avec `git rebase -i develop` avant la revue.
2. Viser `develop` et écrire `Closes #<numéro>` dans la description.
3. Signaler dans la description tout code écrit avec une IA.
4. La PR est relue par un autre membre, avec de vrais commentaires.
5. La CI doit être verte avant la fusion.

## Hooks partagés
Chaque membre active les hooks versionnés après le clonage :

    git config core.hooksPath .githooks

## Sécurité
Aucun secret (mot de passe, clé, fichier `.env`) dans le dépôt, même pour un essai.

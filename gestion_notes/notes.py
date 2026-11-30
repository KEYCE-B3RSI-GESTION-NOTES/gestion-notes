"""Calcul des moyennes et des mentions."""


def moyenne(notes, coefficients=None):
    """Moyenne d'une liste de notes sur 20, pondérée si des coefficients sont fournis."""
    if not notes:
        raise ValueError("la liste de notes est vide")
    if coefficients is None:
        return round(sum(notes) / len(notes), 2)
    if len(coefficients) != len(notes):
        raise ValueError("il faut autant de coefficients que de notes")
    total = sum(note * coef for note, coef in zip(notes, coefficients, strict=True))
    return round(total / sum(coefficients), 2)


def mention(m):
    """Mention correspondant à une moyenne sur 20."""
    if m < 10:
        return "Ajourné"
    if m < 12:
        return "Passable"
    if m < 14:
        return "Assez bien"
    if m < 16:
        return "Bien"
    if m < 18:
        return "Très bien"
    return "Excellent"


def admis(m):
    """Un étudiant est admis à partir de 10 de moyenne."""
    return m >= 10


def moyenne_promotion(moyennes):
    """Moyenne de toutes les moyennes de la promotion."""
    return sum(moyennes) / len(moyennes)


def taux_reussite(moyennes):
    """Pourcentage d'étudiants admis (moyenne de 10 ou plus)."""
    nb_admis = sum(1 for m in moyennes if m >= 10)
    return nb_admis / len(moyennes) * 100

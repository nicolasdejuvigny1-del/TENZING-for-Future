"""Paramètres métier — modifiables sans toucher au reste du code."""

SCALE_MIN, SCALE_MAX = 1, 20

# Paliers de cotation (5 × 4 points) — hypothèses à ajuster
PROBABILITY_BANDS = {
    (1, 4): "Rare, quasi improbable (horizon 3 ans)",
    (5, 8): "Peu probable",
    (9, 12): "Possible",
    (13, 16): "Probable",
    (17, 20): "Quasi certain ou en cours",
}

IMPACT_BANDS = {
    (1, 4): "Négligeable (< 1 % du CA, pas de visibilité)",
    (5, 8): "Modéré (perte ponctuelle, presse locale)",
    (9, 12): "Significatif (marge touchée, presse nationale)",
    (13, 16): "Majeur (résultat annuel touché, dirigeants exposés)",
    (17, 20): "Critique (survie, continuité d'activité)",
}

# Zones de criticité (P × I, de 1 à 400) — seuil minimal, libellé
CRITICALITY_ZONES = [
    (250, "Critique"),
    (150, "Élevé"),
    (50, "Modéré"),
    (0, "Faible"),
]

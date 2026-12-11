"""Sensor data helpers used in TP1 (exercise 5)."""
import csv


def lire_mesures(chemin: str) -> list[dict]:
    """Read sensor measurements from a CSV file.

    :param chemin: path to the CSV file (header: horodatage,capteur,temperature_c,pression_bar)
    :return: one dict per line, keyed by column name
    """
    with open(chemin, newline="", encoding="utf-8") as fichier:
        return list(csv.DictReader(fichier))


def moyenne(valeurs: list[float]) -> float:
    """Return the mean of a list of numbers."""
    return sum(valeurs) / len(valeurs)


def depasse_seuil(valeur: float, seuil: float) -> bool:
    """Return True if the value is above the threshold."""
    return valeur > seuil

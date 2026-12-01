"""Sauvegarde du suivi et de la liste dans un salon Discord (webhook dédié)."""
import hashlib
import os
from datetime import datetime

import requests

from src.config import BACKUP_WEBHOOK_URL, BACKUP_HOUR, BASE_DIR, FICHIER_LISTE, FICHIER_SAUVEGARDE
from src.logger import log_error, log_info

ETAT = os.path.join(BASE_DIR, "data", ".derniere_sauvegarde")


def _hash_liste():
    with open(FICHIER_LISTE, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _lire_etat():
    try:
        with open(ETAT, encoding="utf-8") as f:
            jour, h = f.read().split()
            return jour, h
    except Exception:
        return "", ""


def sauvegarde_necessaire(maintenant=None):
    """Vrai à BACKUP_HOUR une fois par jour, ou si la liste de mangas a changé."""
    if not BACKUP_WEBHOOK_URL:
        return False
    maintenant = maintenant or datetime.now()
    jour, h = _lire_etat()
    if h != _hash_liste():
        return True
    return maintenant.hour == BACKUP_HOUR and jour != maintenant.strftime("%Y-%m-%d")


def envoyer_sauvegarde(nb_mangas, raison=""):
    maintenant = datetime.now()
    fichiers = {}
    handles = []
    try:
        for i, chemin in enumerate((FICHIER_SAUVEGARDE, FICHIER_LISTE)):
            if os.path.exists(chemin) and os.path.getsize(chemin) > 0:
                fh = open(chemin, "rb")
                handles.append(fh)
                fichiers[f"files[{i}]"] = (os.path.basename(chemin), fh)
        if not fichiers:
            log_error("Sauvegarde Discord : aucun fichier à envoyer")
            return False
        contenu = (
            f"💾 Sauvegarde du {maintenant.strftime('%d/%m/%Y %H:%M')} — "
            f"{nb_mangas} manga(s) suivi(s){' — ' + raison if raison else ''}"
        )
        r = requests.post(
            BACKUP_WEBHOOK_URL,
            data={"content": contenu, "username": "Japscan Backup"},
            files=fichiers,
            timeout=30,
        )
        if r.status_code >= 400:
            log_error(f"Echec sauvegarde Discord (status={r.status_code})")
            return False
    except Exception as e:
        log_error(f"Exception sauvegarde Discord : {e}")
        return False
    finally:
        for fh in handles:
            fh.close()

    with open(ETAT, "w", encoding="utf-8") as f:
        f.write(f"{maintenant.strftime('%Y-%m-%d')} {_hash_liste()}")
    log_info("Sauvegarde envoyée sur Discord")
    return True

import json
import os
from src.config import FICHIER_SAUVEGARDE


def sauvegarder_suivi(donnees):
    # Écriture atomique : on écrit dans un fichier temporaire puis on le renomme.
    # Si l'écriture échoue (disque plein, crash), l'ancien fichier reste intact.
    tmp = FICHIER_SAUVEGARDE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(donnees, f, indent=4, ensure_ascii=False)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, FICHIER_SAUVEGARDE)

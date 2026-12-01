import os


# --- CONFIGURATION ---
# Les valeurs viennent des variables d'environnement (fichier .env avec Docker).
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FICHIER_LISTE = os.path.join(BASE_DIR, "data", "mes_mangas.txt")
FICHIER_SAUVEGARDE = os.path.join(BASE_DIR, "data", "suivi_chapitres.json")
FLARESOLVERR_URL = os.environ.get("FLARESOLVERR_URL", "http://localhost:8191/v1")
DISCORD_WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL", "")
# Salon Discord dédié aux sauvegardes (vide = désactivé)
BACKUP_WEBHOOK_URL = os.environ.get("BACKUP_WEBHOOK_URL", "")
BACKUP_HOUR = int(os.environ.get("BACKUP_HOUR", "4"))


# --- COULEURS TERMINAL ---
VERT = "\033[92m"
JAUNE = "\033[93m"
ROUGE = "\033[91m"
BLEU = "\033[94m"
RESET = "\033[0m"

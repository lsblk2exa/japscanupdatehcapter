import os
import time
from datetime import datetime
from src.config import BASE_DIR


LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "japscan.log")
HTML_DEBUG_DIR = os.path.join(LOG_DIR, "html_debug")

LOG_MAX_OCTETS = 5 * 1024 * 1024  # au-delà, japscan.log -> japscan.log.1 (un seul ancien gardé)
HTML_DEBUG_MAX_JOURS = 7


def _rotation():
    try:
        if os.path.getsize(LOG_FILE) > LOG_MAX_OCTETS:
            os.replace(LOG_FILE, LOG_FILE + ".1")
    except OSError:
        pass


def nettoyer_logs():
    """Rotation du log et suppression des pages HTML de debug trop anciennes."""
    _rotation()
    limite = time.time() - HTML_DEBUG_MAX_JOURS * 86400
    try:
        for nom in os.listdir(HTML_DEBUG_DIR):
            chemin = os.path.join(HTML_DEBUG_DIR, nom)
            if os.path.isfile(chemin) and os.path.getmtime(chemin) < limite:
                os.remove(chemin)
    except OSError:
        pass


def _ecrire_log(niveau: str, message: str) -> None:
    os.makedirs(LOG_DIR, exist_ok=True)
    horodatage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ligne = f"[{horodatage}] {niveau.upper()} - {message}\n"
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(ligne)
    except Exception:
        # On évite de faire planter le script si le log échoue
        pass


def log_info(message: str) -> None:
    _ecrire_log("INFO", message)


def log_warning(message: str) -> None:
    _ecrire_log("WARNING", message)


def log_error(message: str) -> None:
    _ecrire_log("ERROR", message)

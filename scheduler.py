"""Lance scan_checker_discord.py toutes les heures (à HH:MM_RUN) dans le conteneur."""
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta

MINUTE = int(os.environ.get("RUN_MINUTE", "2"))
RUN_AT_START = os.environ.get("RUN_AT_START", "1") == "1"


def prochain_lancement(maintenant):
    cible = maintenant.replace(minute=MINUTE, second=0, microsecond=0)
    if cible <= maintenant:
        cible += timedelta(hours=1)
    return cible


def lancer():
    subprocess.run([sys.executable, "scan_checker_discord.py"], check=False)


if __name__ == "__main__":
    if RUN_AT_START:
        lancer()
    while True:
        cible = prochain_lancement(datetime.now())
        print(f"Prochain scan à {cible.strftime('%d/%m %H:%M')}", flush=True)
        time.sleep(max(0, (cible - datetime.now()).total_seconds()))
        lancer()

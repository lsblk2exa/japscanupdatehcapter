#!/bin/bash

CONTAINER_NAME="flaresolverr-japscan"

# --- 1. S'ASSURER QUE FLARESOLVERR TOURNE (persistant, réutilisé entre les runs) ---
echo "Vérification de FlareSolverr..."
if docker ps -a --format '{{.Names}}' | grep -q "^${CONTAINER_NAME}\$"; then
    # Existe déjà : on le démarre s'il est arrêté
    if ! docker ps --format '{{.Names}}' | grep -q "^${CONTAINER_NAME}\$"; then
        docker start "$CONTAINER_NAME"
    fi
else
    # N'existe pas : on le crée (persistant, shm 1g pour éviter les crashs Chromium/Xvfb)
    docker run -d --name "$CONTAINER_NAME" --restart always -p 8191:8191 \
        -e LOG_LEVEL=info --shm-size=1g \
        ghcr.io/flaresolverr/flaresolverr:latest
fi

# --- Attendre que l'API réponde (max ~30s) au lieu d'un sleep fixe ---
echo "Attente de FlareSolverr..."
for i in $(seq 1 15); do
    if curl -s -m 5 -o /dev/null -X POST http://localhost:8191/v1 \
        -H "Content-Type: application/json" -d '{"cmd":"sessions.list"}'; then
        echo "FlareSolverr prêt."
        break
    fi
    sleep 2
done

# --- 2. LANCEMENT DU SCRIPT PYTHON ---
echo "Lancement du script Python..."
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

./venv/bin/python scan_checker_discord.py

#!/bin/bash
# Lance l'appli sans Docker, sur n'importe quelle distribution Linux.
# Usage : bash lancer.sh [port]      (5000 par défaut)
cd "$(dirname "$0")"
export PORT=${1:-5000}

if ! command -v curl > /dev/null; then
  echo "Il manque curl. Installez-le avec :"
  echo "  Debian/Ubuntu : sudo apt-get install -y curl"
  echo "  Fedora        : sudo dnf install -y curl"
  echo "  Arch          : sudo pacman -S curl"
  echo "  openSUSE      : sudo zypper install -y curl"
  echo "  Alpine        : sudo apk add curl bash"
  exit 1
fi

if ! command -v uv > /dev/null; then
  echo "Installation de uv"
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
fi

uv sync --frozen
source .venv/bin/activate
bash install.sh
bash bin/run.sh

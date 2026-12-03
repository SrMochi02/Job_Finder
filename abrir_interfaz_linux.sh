#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
APP_DIR="$(pwd)"

echo "============================================================================"
echo "  JOB FINDER PC - INSTALADOR Y LANZADOR UNIVERSAL PARA LINUX"
echo "============================================================================"

# 1. Crear archivo .env inicial limpio si es la primera vez
if [ ! -f ".env" ] && [ -f ".env.example" ]; then
    cp ".env.example" ".env"
fi

# Helper para ejecutar con privilegios (sudo en terminal o pkexec si se abre con doble clic)
ejecutar_admin() {
    if [ "$(id -u)" -eq 0 ]; then
        "$@"
    elif [ -t 0 ] && command -v sudo >/dev/null 2>&1; then
        sudo "$@"
    elif command -v pkexec >/dev/null 2>&1; then
        pkexec "$@"
    elif command -v sudo >/dev/null 2>&1; then
        sudo "$@"
    else
        echo "Aviso: Ejecuta manualmente como administrador: $*"
        return 1
    fi
}

# 2. Verificar Python 3, venv y Tkinter en cualquier distribucion de Linux
verificar_dependencias_sistema() {
    if ! command -v python3 >/dev/null 2>&1 || ! python3 -c "import tkinter, venv, ensurepip" >/dev/null 2>&1; then
        echo "[1/3] Instalando dependencias de Python y Tkinter para tu distribucion de Linux..."
        if command -v apt-get >/dev/null 2>&1; then
            ejecutar_admin apt-get update
            ejecutar_admin apt-get install -y python3 python3-venv python3-pip python3-tk xdg-utils
        elif command -v dnf >/dev/null 2>&1; then
            ejecutar_admin dnf install -y python3 python3-pip python3-tkinter xdg-utils
        elif command -v yum >/dev/null 2>&1; then
            ejecutar_admin yum install -y python3 python3-pip python3-tkinter xdg-utils
        elif command -v pacman >/dev/null 2>&1; then
            ejecutar_admin pacman -Sy --noconfirm python python-pip tk xdg-utils
        elif command -v zypper >/dev/null 2>&1; then
            ejecutar_admin zypper --non-interactive install python3 python3-pip python3-tk xdg-utils
        elif command -v xbps-install >/dev/null 2>&1; then
            ejecutar_admin xbps-install -Sy python3 python3-pip python3-tkinter xdg-utils
        elif command -v apk >/dev/null 2>&1; then
            ejecutar_admin apk add python3 py3-pip py3-tkinter xdg-utils
        else
            echo "Aviso: Instala manualmente 'python3', 'python3-venv', 'python3-tk' y 'xdg-utils' en tu distribucion."
        fi
    fi
}

# Detectar si existe un navegador Chromium/Chrome/Brave/Edge nativo (no Snap)
tiene_navegador_nativo() {
    for bin_nav in google-chrome-stable google-chrome brave-browser microsoft-edge-stable microsoft-edge chromium chromium-browser; do
        if ruta="$(command -v "$bin_nav" 2>/dev/null)"; then
            if [[ "$ruta" != *"/snap/"* ]] && ! head -c 512 "$ruta" 2>/dev/null | grep -qi "snap"; then
                return 0
            fi
        fi
    done
    return 1
}

verificar_dependencias_sistema

# 3. Crear entorno virtual aislado (compatible con PEP 668 en Ubuntu 24.04 / Debian 12 / Arch / Fedora)
if [ ! -x "venv_linux/bin/python" ]; then
    echo "[2/3] Configurando entorno virtual para Linux por primera vez..."
    python3 -m venv venv_linux
    ./venv_linux/bin/pip install --upgrade pip
    ./venv_linux/bin/pip install -r requirements.txt

    if ! tiene_navegador_nativo; then
        echo "Descargando navegador Chromium para Playwright (solo la primera vez)..."
        ./venv_linux/bin/playwright install chromium
        # Instalar librerias de sistema de Chromium si es necesario (opcional, sin abortar si falla)
        ejecutar_admin ./venv_linux/bin/playwright install-deps chromium 2>/dev/null || true
    fi
fi

# 4. Crear acceso directo .desktop en el menu de aplicaciones y en el Escritorio de Linux
crear_acceso_directo_linux() {
    local DESKTOP_CONTENT
    DESKTOP_CONTENT="[Desktop Entry]
Version=1.0
Type=Application
Name=Job Finder PC
Comment=Asistente Automatico para Buscar Empleo
Exec=\"$APP_DIR/abrir_interfaz_linux.sh\"
Path=$APP_DIR
Icon=system-search
Terminal=false
Categories=Utility;Office;
"
    mkdir -p "$HOME/.local/share/applications"
    printf '%s' "$DESKTOP_CONTENT" > "$HOME/.local/share/applications/jobfinder-pc.desktop"
    chmod +x "$HOME/.local/share/applications/jobfinder-pc.desktop"

    for dir_desk in "$HOME/Desktop" "$HOME/Escritorio"; do
        if [ -d "$dir_desk" ]; then
            printf '%s' "$DESKTOP_CONTENT" > "$dir_desk/Job_Finder_PC.desktop"
            chmod +x "$dir_desk/Job_Finder_PC.desktop"
        fi
    done
}

crear_acceso_directo_linux

echo "[3/3] Abriendo Job Finder PC..."
if [ "${1:-}" = "--consola" ]; then
    exec ./venv_linux/bin/python interfaz_pc.py
else
    nohup ./venv_linux/bin/python interfaz_pc.py >"$APP_DIR/jobfinder_linux_boot.log" 2>&1 &
    echo "[OK] Job Finder PC se ha iniciado en tu escritorio."
fi

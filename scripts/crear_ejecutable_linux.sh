#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
APP_DIR="$(pwd)"

echo "============================================================================"
echo "  COMPILANDO EJECUTABLE NATIVO PARA LINUX (JobFinderPC_Linux.tar.gz)"
echo "============================================================================"

if [ ! -x "venv_linux/bin/python" ]; then
    echo "[1/4] Creando entorno virtual venv_linux..."
    python3 -m venv venv_linux
    ./venv_linux/bin/pip install --upgrade pip
    ./venv_linux/bin/pip install -r requirements.txt
fi

if [ ! -x "venv_linux/bin/pyinstaller" ]; then
    ./venv_linux/bin/pip install pyinstaller
fi

echo "[2/4] Compilando binario nativo JobFinderPC con PyInstaller..."
./venv_linux/bin/pyinstaller --noconfirm --clean --windowed \
    --workpath "/tmp/jobfinder_linux_build" \
    --distpath "release_linux" \
    --name "JobFinderPC" \
    --collect-all customtkinter \
    --collect-all darkdetect \
    --collect-all playwright \
    --hidden-import config \
    --hidden-import database \
    --hidden-import parser \
    --hidden-import scraper \
    --hidden-import mailer \
    --hidden-import whatsapp \
    --hidden-import main \
    interfaz_pc.py

echo "[3/4] Copiando plantilla limpia (.env.example), manual y creando instalador Linux..."
cp -f ".env.example" "release_linux/JobFinderPC/.env.example"
[ -f "README.md" ] && cp -f "README.md" "release_linux/JobFinderPC/LEEME_INSTRUCCIONES.txt"
[ -f "MANUAL_USUARIO.md" ] && cp -f "MANUAL_USUARIO.md" "release_linux/JobFinderPC/MANUAL_COMPLETO_DE_USUARIO.md"

cat <<'EOF' > "release_linux/JobFinderPC/Instalar_Acceso_Directo_Linux.sh"
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
APP_DIR="$(pwd)"

if [ ! -f ".env" ] && [ -f ".env.example" ]; then
    cp ".env.example" ".env"
fi

chmod +x "$APP_DIR/JobFinderPC"

DESKTOP_CONTENT="[Desktop Entry]
Version=1.0
Type=Application
Name=Job Finder PC
Comment=Asistente Automatico para Buscar Empleo
Exec=\"$APP_DIR/JobFinderPC\"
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

echo "[OK] Acceso directo 'Job Finder PC' creado en el menu de aplicaciones y Escritorio."
echo "[OK] Iniciando Job Finder PC..."
nohup "$APP_DIR/JobFinderPC" >/dev/null 2>&1 &
EOF

chmod +x "release_linux/JobFinderPC/Instalar_Acceso_Directo_Linux.sh"
chmod +x "release_linux/JobFinderPC/JobFinderPC"

echo "[4/4] Limpiando datos privados y generando paquete distribuible tar.gz..."
rm -f "JobFinderPC.spec"
rm -f release_linux/JobFinderPC/.env release_linux/JobFinderPC/*.pdf release_linux/JobFinderPC/*.db release_linux/JobFinderPC/*.csv release_linux/JobFinderPC/*.log
rm -rf release_linux/JobFinderPC/portal_session release_linux/JobFinderPC/whatsapp_session

tar -czf "release_linux/JobFinderPC_Linux.tar.gz" -C "release_linux" "JobFinderPC"

echo "============================================================================"
echo "  COMPILACION PARA LINUX COMPLETADA CON EXITO"
echo "  1. Ejecutable directo: release_linux/JobFinderPC/JobFinderPC"
echo "  2. Paquete para GitHub Release: release_linux/JobFinderPC_Linux.tar.gz"
echo "============================================================================"

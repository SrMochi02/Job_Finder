# LEER, POR FAVOR LEE SI USARAS LA APLICACION

# Job Finder PC (Windows 10/11 y Todas las Distribuciones de Linux)

**Job Finder PC** es una aplicacion de escritorio para Windows 10, Windows 11 y Linux (Ubuntu, Debian, Linux Mint, Pop!_OS, Fedora, Arch, Manjaro, openSUSE, Void, Alpine y derivados) que busca ofertas de trabajo en El Salvador, filtra los empleos segun lo que tu buscas, se postula automaticamente en Computrabajo y responde las preguntas de las empresas por ti.

**Manual completo de usuario:** [Haz clic aqui para leer el Manual de Usuario paso a paso (MANUAL_USUARIO.md)](MANUAL_USUARIO.md)

**Privacidad:** Todos tus datos personales, tu correo, tu CV en PDF y tu sesion de Computrabajo se guardan unicamente dentro de tu propia computadora. Nadie mas tiene acceso a ellos.

---

## Como Descargar e Instalar

### En Windows 10 y Windows 11
1. Entra a la seccion de **[Releases](https://github.com/SrMochi02/Job_Finder/releases)** en esta pagina de GitHub.
2. En la parte de abajo (**Assets**), haz clic en **`JobFinderPC_Windows10_11.zip`** para descargarlo.
3. Ve a tu carpeta de Descargas, haz clic derecho sobre el archivo `.zip` y selecciona **"Extraer todo..."** (Importante: no abras el programa desde adentro del zip sin descomprimirlo primero).
4. Abre la carpeta descomprimida y haz doble clic en **`Instalar_Acceso_Directo.bat`** (esto creara el acceso directo en tu Escritorio y abrira el programa) o abre directamente **`JobFinderPC.exe`**.

### En Linux (Ubuntu, Debian, Mint, Fedora, Arch, Manjaro, openSUSE y cualquier otra distro)
1. Descarga el proyecto (o clonalo con `git clone https://github.com/SrMochi02/Job_Finder.git` y entra a la carpeta `cd Job_Finder`).
2. Dale permiso de ejecucion y ejecuta el instalador universal:
```bash
chmod +x abrir_interfaz_linux.sh
./abrir_interfaz_linux.sh
```
3. El script instala automaticamente `python3-tk`/`python3-venv` segun tu gestor de paquetes (`apt`, `dnf`, `pacman`, `zypper`, `xbps` o `apk`), crea un entorno aislado (`venv_linux`), configura el navegador (usa tu Chrome/Brave/Edge/Chromium nativo o descarga Chromium automaticamente), agrega el icono **"Job Finder PC"** a tu menu de aplicaciones y Escritorio, y abre la ventana grafica.
4. *(Para compilar un paquete portable `.tar.gz` en Linux, ejecuta `chmod +x scripts/crear_ejecutable_linux.sh && ./scripts/crear_ejecutable_linux.sh`).*

---

## Como Usar el Programa en 3 Pasos

### Paso 1: Mis Datos, Estudios, Idiomas y CV
Ve a la pestana **"1. Mi Perfil, Idiomas y CV"**:
- Selecciona el archivo PDF de tu curriculum.
- Escribe tus datos basicos (nombre, telefono, edad, direccion, cuanto deseas ganar, estado civil, si tienes hijos y si tienes licencia o vehiculo).
- Selecciona tu **Nivel Academico** y tu **Nivel de Ingles** (tambien puedes agregar otros idiomas).
- Escribe un resumen corto de tu experiencia y tu carta de presentacion, y presiona **Guardar**.

### Paso 2: Que Empleo Quiero
Ve a la pestana **"2. Que Empleo Quiero"**:
- Elige tu **Departamento o Ciudad** en El Salvador.
- Si deseas, escribe el **Salario Minimo** que aceptas y los **Puestos Especificos** que te interesan.
- Marca en la lista de las **16 Categorias de Empleo de El Salvador** los rubros donde quieres trabajar (puedes desplegar cada categoria con el boton **"Ver puestos"** para elegir trabajos especificos).
- En la caja inferior puedes dejar escritas las palabras de empleos que **NO** quieres (por ejemplo: motorista, cocinero, gerente) y presionar **Guardar**.

### Paso 3: Conectar Cuentas y Buscar
Ve a la pestana **"3. Conectar Cuentas"**:
- Haz clic en **"Abrir Computrabajo (Iniciar Sesion o Registrarse)"**. Se abrira tu navegador normal (Chrome, Edge o Brave) sin bloqueos: puedes crear tu cuenta nueva, entrar con Google o con tu correo y contrasena.
- Cuando ya veas tu nombre o "Mi CV" arriba, **cierra esa ventana del navegador**. El programa comprobara automaticamente que tu sesion quedo activa (tambien tienes los botones **"Verificar Sesion"** y **"Reiniciar / Cambiar Cuenta"** si necesitas cambiar de usuario).
- (Opcional) Si quieres que el programa envie tu CV por correo cuando una oferta publique el correo de Recursos Humanos, escribe tu Gmail y tu codigo de 16 letras de Google.
- Finalmente, regresa a **"Panel de Inicio"** y presiona **"Buscar Trabajo y Postularme Ahora"**.

---

## Que Incluye Esta Version

- **Modo Ultra-Ligero (PCs de Bajos Recursos):** Optimizado para funcionar sin trabarse en computadoras con procesador Intel Celeron (2011 en adelante), 2 GB de memoria RAM y disco duro mecanico (HDD).
- **Busqueda por Interes y Salario:** Permite filtrar tanto por lo que SI quieres (puestos deseados y salario minimo) como por lo que NO quieres.
- **16 Categorias de Empleo de El Salvador:** Lista desplegable con todos los sectores laborales del pais.
- **Filtro por Nivel Academico e Idiomas:** Descarta automaticamente ofertas que pidan un titulo universitario superior al tuyo o ingles avanzado si tu nivel es basico.
- **Historial y Reporte de Errores:** Tabla de empresas postuladas exportable a Excel y ventana para enviar diagnostico de errores si ocurre algun fallo inesperado.

Para cualquier duda sobre cada boton o funcion, revisa el **[Manual de Usuario Completo (MANUAL_USUARIO.md)](MANUAL_USUARIO.md)**.

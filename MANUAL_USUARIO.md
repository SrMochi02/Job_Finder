# 📘 Manual Oficial de Usuario — Job Finder PC (Windows 10/11 y Linux)

> **Versión:** 1.0 (Pre-Release Ultra-Ligero Multiplataforma)  
> **Compatibilidad:** Windows 10/11 (64 bits) y todas las distribuciones de Linux (Ubuntu, Debian, Linux Mint, Pop!_OS, Fedora, Arch, Manjaro, openSUSE, Void, Alpine — X11 y Wayland). Optimizado desde equipos básicos (**Intel Celeron 2011+, 2 GB de RAM y Disco Duro Mecánico HDD**) hasta PCs modernas.  
> **Privacidad:** 100% Local. Ningún dato personal sale a servidores externos.

---

## 📑 Índice Completo de este Manual

1. [¿Qué es Job Finder PC y para qué sirve exactamente?](#1-qué-es-job-finder-pc-y-para-qué-sirve-exactamente)
2. [Privacidad y Seguridad: ¿Dónde se guardan mis datos?](#2-privacidad-y-seguridad-dónde-se-guardan-mis-datos)
3. [Requisitos del Sistema y Modo Ultra-Ligero (2 GB RAM / Celeron / HDD)](#3-requisitos-del-sistema-y-modo-ultra-ligero-2-gb-ram--celeron--hdd)
4. [Instalación Paso a Paso en Windows 10 y Windows 11](#4-instalación-paso-a-paso-en-windows-10-y-windows-11)
5. [Recorrido General por la Ventana Principal y Barra Lateral](#5-recorrido-general-por-la-ventana-principal-y-barra-lateral)
6. [Pestaña 1: `▶ Panel de Inicio` (Explicación de cada contador y botón)](#6-pestaña-1--panel-de-inicio-explicación-de-cada-contador-y-botón)
7. [Pestaña 2: `👤 1. Mi Perfil, Idiomas y CV` (Campo por campo al detalle)](#7-pestaña-2--1-mi-perfil-idiomas-y-cv-campo-por-campo-al-detalle)
8. [Pestaña 3: `🎯 2. Qué Empleo Quiero` (Filtros positivos, salario, 16 categorías y bloqueos)](#8-pestaña-3--2-qué-empleo-quiero-filtros-positivos-salario-16-categorías-y-bloqueos)
9. [Pestaña 4: `🔑 3. Conectar Cuentas` (Computrabajo, Gmail con código de 16 letras y WhatsApp Web)](#9-pestaña-4--3-conectar-cuentas-computrabajo-gmail-con-código-de-16-letras-y-whatsapp-web)
10. [Pestaña 5: `📋 Mis Postulaciones` (Tabla de seguimiento, Excel y registro de entrevistas)](#10-pestaña-5--mis-postulaciones-tabla-de-seguimiento-excel-y-registro-de-entrevistas)
11. [¿Cómo funciona por dentro el Motor Inteligente de Respuestas y Filtros?](#11-cómo-funciona-por-dentro-el-motor-inteligente-de-respuestas-y-filtros)
12. [Preguntas Frecuentes y Solución de Problemas Comunes (FAQ)](#12-preguntas-frecuentes-y-solución-de-problemas-comunes-faq)

---

## 1. ¿Qué es Job Finder PC y para qué sirve exactamente?

Buscar trabajo manualmente en portales de empleo toma horas todos los días: tienes que entrar página por página, abrir decenas de anuncios, leer si piden requisitos que no tienes (como carro propio, 5 años de experiencia o una edad mayor a la tuya), darle clic a **"Postularme"** y luego responder una por una las mismas preguntas de selección (*"¿Cuál es su pretensión salarial?"*, *"Coloque su dirección exacta"*, *"¿Cuál es su número de WhatsApp?"*, *"¿Tiene experiencia en el puesto?"*).

**Job Finder PC automatiza todo ese trabajo por ti:**

1. **Busca ofertas de trabajo reales en tu departamento o ciudad de El Salvador** (revisando múltiples páginas de resultados en segundos).
2. **Filtra con inteligencia antes de postularte**:
   - **Filtro Positivo (*Lo que SÍ quieres*)**: Solo entra a las ofertas que coinciden con las categorías que marcaste, los puestos específicos que escribiste y el salario mínimo que estás dispuesto a aceptar.
   - **Filtro Negativo (*Lo que NO quieres*)**: Descarta al instante puestos o empresas que bloqueaste (por ejemplo: *motorista, cocinero, vendedor de campo, gerente*).
   - **Filtro de Requisitos Reales**: Lee el interior de la oferta y, si descubre que exige **licencia de conducir/moto** (y tú indicaste que no tienes), o exige **una edad mínima mayor a tu edad actual**, o exige **4+ años de experiencia**, o exige **título universitario graduado/maestría** (cuando aún no lo tienes), o exige **inglés avanzado bilingüe** (cuando tu nivel es básico), **la descarta automáticamente** y la guarda en su memoria de descartadas para no volver a abrirla jamás.
3. **Se postula por ti en 1 clic dentro de Computrabajo**:
   - Entra con tu sesión, presiona el botón **`Postularme`**, detecta si se abre el chat interactivo de **"Preguntas de selección"** o un formulario de encuesta/carta de presentación, **escribe tus respuestas personalizadas** basadas en tu perfil y confirma el envío.
4. **Envía tu CV por Correo Electrónico (Opcional)**:
   - Si el anuncio dice *"Interesados enviar CV al correo rrhh@empresa.com"*, el programa redacta un correo formal y humano (*"Buen día..."*), adjunta tu archivo PDF del CV y lo envía desde tu propio Gmail respetando pausas de seguridad.
5. **Envía tu CV por WhatsApp Web (Opcional)**:
   - Si una empresa deja su número de celular en el anuncio y tú activaste esta función, les envía un saludo formal con tu CV en PDF adjunto. Si prefieres escribirles tú mismo por WhatsApp, puedes dejar el límite en `0` y el programa solo te guardará el número en la tabla.
6. **Lleva tu control en una Tabla y en Excel**:
   - Registra cada oferta compatible, su salario, teléfonos, correos, consejos de preparación para entrevista y te permite marcar con un botón qué empresas ya te llamaron.

---

## 2. Privacidad y Seguridad: ¿Dónde se guardan mis datos?

- **100% en tu propia computadora**: Cuando descargas e instalas **Job Finder PC**, todos los campos personales vienen **completamente en blanco**.
- Todo lo que escribas en la aplicación se guarda únicamente en tres archivos locales dentro de la carpeta donde descomprimiste el programa:
  1. **`.env`**: Archivo de texto local con tus respuestas y preferencias.
  2. **`cv_postulante.pdf`**: La copia local del PDF de tu currículum.
  3. **`jobfinder.db`** y **`portal_session/`**: Tu base de datos local de ofertas y las cookies de tu navegador para no tener que iniciar sesión cada vez.
- **Nadie más puede ver tu correo ni tus datos**: La aplicación no tiene cuentas en la nube ni servidores intermedios.

---

## 3. Requisitos del Sistema y Modo Ultra-Ligero (2 GB RAM / Celeron / HDD)

**Job Finder PC** fue optimizado específicamente para funcionar en prácticamente cualquier computadora con Windows o Linux:

- **Sistema Operativo**: Windows 10/11 (64 bits) o cualquier distribución de **Linux** (Ubuntu, Debian, Mint, Pop!_OS, Fedora, Arch, Manjaro, openSUSE, Void, Alpine, tanto en **X11** como en **Wayland**).
- **Procesador mínimo soportado**: Intel Celeron / Pentium (2011 en adelante) o AMD equivalente.
- **Memoria RAM mínima**: **2 GB de RAM** (gracias al *Modo Ultra-Ligero* activado por defecto).
- **Disco Duro**: Funciona tanto en discos duros mecánicos antiguos (**HDD**) como en unidades sólidas (**SSD**).
- **Navegador**: Google Chrome, Microsoft Edge, Brave o Chromium nativo (si no tienes ninguno instalado en Linux, el instalador descarga Chromium automáticamente).

### ¿Qué hace internamente el Modo Ultra-Ligero para no trabar una PC de 2 GB de RAM?
1. **Bloqueo de Multimedia y Publicidad**: Mientras el navegador busca trabajo, bloquea la descarga de imágenes pesadas, videos, fuentes decorativas y anuncios publicitarios. Esto ahorra hasta un **70% de memoria RAM** y hace que las páginas carguen el triple de rápido.
2. **Límite de Memoria del Navegador**: Limita el motor JavaScript interno a `192 MB` y reduce la caché en disco a `10 MB` para que el disco duro mecánico (HDD) no se quede leyendo ni sonando.
3. **Base de Datos en Modo `WAL`**: Configura SQLite para escribir en memoria rápida sin congelar la ventana en discos duros lentos.
4. **Carga Diferida (*Lazy Loading*)**: Los botones internos de las 16 categorías solo se cargan en memoria cuando tú haces clic en `▾ Ver puestos`.

---

## 4. Instalación Paso a Paso en Windows 10 y Windows 11

No necesitas instalar Python ni ningún programa técnico. Solo sigue estos pasos:

1. **Descarga el archivo `.zip`**:
   - Entra a la página de **[Releases del repositorio en GitHub](https://github.com/SrMochi02/Job_Finder/releases)** y haz clic en **`JobFinderPC_Windows10_11.zip`**.
2. **Descomprime el archivo**:
   - Ve a tu carpeta de *Descargas*, haz **clic derecho** sobre `JobFinderPC_Windows10_11.zip` y selecciona **"Extraer todo..."** (o *"Extraer aquí"* con WinRAR / 7-Zip).
   - ⚠️ **Importante**: Nunca abras el `.exe` desde adentro del `.zip` sin descomprimirlo primero.
3. **Ejecuta el Instalador de Acceso Directo**:
   - Abre la carpeta que se descomprimió y haz doble clic en **`Instalar_Acceso_Directo.bat`**.
   - Este instalador hará tres cosas automáticamente en 2 segundos:
     1. Creará tu archivo de configuración local en blanco (`.env`).
     2. Creará el acceso directo **"Job Finder PC"** en el **Escritorio** de tu Windows.
     3. Abrirá la ventana principal de **Job Finder PC**.
   - *(Si Windows SmartScreen muestra un aviso azul diciendo "Windows protegió su PC", haz clic en **"Más información"** y luego en **"Ejecutar de todas formas"**).*

### Instalación Paso a Paso en Linux (Ubuntu, Debian, Mint, Fedora, Arch, Manjaro, openSUSE, etc.)
1. Descarga o clona el repositorio y entra a la carpeta del proyecto:
   ```bash
   git clone https://github.com/SrMochi02/Job_Finder.git
   cd Job_Finder
   ```
2. Da permisos de ejecución y corre el instalador universal:
   ```bash
   chmod +x abrir_interfaz_linux.sh
   ./abrir_interfaz_linux.sh
   ```
3. El script detecta automáticamente tu distribución de Linux (`apt`, `dnf`, `yum`, `pacman`, `zypper`, `xbps-install` o `apk`), instala `python3-tk` y `python3-venv` si faltan, crea un entorno aislado (`venv_linux`), configura el navegador automáticamente y crea el acceso directo **"Job Finder PC"** en tu menú de aplicaciones y Escritorio.
4. Si en algún momento quieres ver la salida en terminal en lugar de segundo plano, ejecuta `./abrir_interfaz_linux.sh --consola`.

---

## 5. Recorrido General por la Ventana Principal y Barra Lateral

Al abrir **Job Finder PC**, verás una ventana dividida en dos partes:

### Barra Lateral Izquierda (Menú de Navegación)
Contiene los **5 botones principales** para moverte por el programa (el botón donde estés ubicado se iluminará en color azul):
1. **`▶ Panel de Inicio`**: Pantalla principal con tus contadores, botones para iniciar/detener la búsqueda y la pantalla de actividad en vivo.
2. **`👤 1. Mi Perfil, Idiomas y CV`**: Donde subes el PDF de tu currículum y llenas tus datos personales, estudios, idiomas y respuestas automáticas.
3. **`🎯 2. Qué Empleo Quiero`**: Donde eliges tu ciudad, salario mínimo, puestos deseados, marcas las 16 categorías de empleo de El Salvador y bloqueas lo que no quieres.
4. **`🔑 3. Conectar Cuentas`**: Donde inicias sesión en tu cuenta de Computrabajo, configuras tu Gmail (opcional) o vinculas WhatsApp Web (opcional).
5. **`📋 Mis Postulaciones`**: Tabla con todas las empresas donde ya te postulaste, botón para abrir en Excel y botón para marcar quién te llamó a entrevista.

Abajo en la barra lateral también encontrarás:
- **Tarjeta de Estado en Vivo**: Te dice si el motor está *"Listo para buscar"*, *"Buscando y postulando..."* o *"En Modo Automático Activo"*, junto con el resumen rápido de ofertas.
- **Botón `🛠️ Reportar un Error / Diagnóstico`**: Si en algún momento ocurre un error extraño o inesperado, la aplicación te mostrará automáticamente una ventana con el diagnóstico técnico de lo ocurrido y dos botones: **`📨 Mandar Diagnóstico del Error`** o **`✖ No Mandar`**. También puedes abrir esta ventana manualmente desde este botón de la barra lateral.
- **Selector de Tema (`🌙 Modo Oscuro` / `☀️ Modo Claro`)**: Cambia los colores de toda la interfaz a tu gusto con un clic.

---

## 6. Pestaña 1: `▶ Panel de Inicio` (Explicación de cada contador y botón)

Esta es tu cabina de mando. Aquí puedes ver todo lo que ocurre sin tocar nada complicado:

### Los 4 Contadores Superiores (KPIs)
- **`🔎 Ofertas Compatibles`**: Cantidad total de ofertas de trabajo que pasaron todos tus filtros (sí pertenecen a tus áreas, cumplen tu edad, tu salario mínimo, tu nivel académico y no están en tu lista de bloqueadas).
- **`✅ Postuladas en Portal`**: Cuántas de esas ofertas ya tienen tu postulación enviada exitosamente dentro de Computrabajo (`SI (Auto-postulado)`).
- **`📧 Correos Enviados Hoy`**: Cuántos correos directos con tu CV en PDF se han enviado en el día actual a departamentos de Recursos Humanos.
- **`📞 Llamaron a Entrevista`**: Cuántas empresas has marcado que ya se comunicaron contigo para entrevista.

### Los 4 Botones de Acción
1. **`⚡ Buscar Trabajo y Postularme Ahora` (Botón Verde)**:
   - Úsalo cuando quieras hacer **una búsqueda completa en este instante**.
   - El programa abrirá el navegador, revisará las páginas de tu ciudad, descartará lo que no te sirve, se postulará a las ofertas nuevas compatibles, responderá las preguntas de selección y se detendrá al terminar.
2. **`🔄 Modo Automático Continuo (Cada 45 min)` (Botón Azul)**:
   - Úsalo si quieres dejar el programa trabajando solo durante el día.
   - Hará una búsqueda completa ahora mismo y, al terminar, esperará **45 minutos** para volver a revisar si alguna empresa acaba de publicar una oferta nueva (ser de los primeros en postularse a una oferta recién publicada aumenta enormemente las probabilidades de que te llamen).
3. **`⏹ Detener` (Botón Rojo)**:
   - Detiene el modo automático continuo de forma segura en cuanto termine de procesar la oferta actual.
4. **`🧹 Limpiar Pantalla` (Botón Gris)**:
   - Borra el texto acumulado en la consola inferior para dejarla limpia.

### La Pantalla `📺 Actividad en Vivo`
Es el cuadro grande inferior donde el asistente te va narrando en español y con hora exacta todo lo que hace:
- Qué página está revisando (`Navegando a página 1...`).
- Qué ofertas saltó porque ya las había procesado antes (`Saltando oferta ya registrada en BD...`, lo cual toma **1 milisegundo**).
- Qué ofertas descartó y por qué motivo exacto (`Descartada al leer descripción: exige edad mínima de 25 años` o `exige licencia de conducir`).
- Qué preguntas le hizo la empresa y qué respondió por ti (`Pregunta: 'Indique cuál es su pretensión salarial' -> Respuesta: '450'`).

---

## 7. Pestaña 2: `👤 1. Mi Perfil, Idiomas y CV` (Campo por campo al detalle)

Esta pestaña está organizada en **5 tarjetas limpias**. Todo lo que llenes aquí sirve tanto para **filtrar ofertas donde no cumplas un requisito** como para **responder automáticamente las preguntas de selección de las empresas**.

---

### 📄 Tarjeta 1: Tu Currículum Vítae (Archivo PDF)
- **Botón `📂 Seleccionar mi CV en PDF...`**:
  - Al hacer clic, se abre una ventana de Windows para que busques el archivo `.pdf` de tu currículum en tu computadora.
  - Cuando lo seleccionas, el programa guarda una copia interna llamada `cv_postulante.pdf` y el indicador cambia a color verde: **`✔ Archivo cargado`**.
  - Este PDF es el que el programa adjuntará automáticamente cuando envíe correos a Recursos Humanos o mensajes por WhatsApp.
  - *(Nota: Recuerda también tener subido este mismo PDF dentro de tu perfil web de Computrabajo en la sección "Documentos adjuntos").*

---

### 👤 Tarjeta 2: Datos Personales y Respuestas para 'Preguntas de Selección'
Aquí llenas los datos que las empresas preguntan en el chat de Computrabajo:

1. **`Tu Nombre Completo`**:
   - Ejemplo: `Juan Carlos Pérez Gómez`.
   - Se usa para firmar tus correos automáticos, tus mensajes y tu carta de presentación.
2. **`Tu Celular / WhatsApp`**:
   - Ejemplo: `+503 7000-0000`.
   - Cuando una empresa pregunta en Computrabajo: *"Escriba su número de contacto y WhatsApp"* o *"Número telefónico actualizado"*, el asistente escribe este número automáticamente.
3. **`Tu Edad Actual`**:
   - Ejemplo: `25 años` (o solo `25`).
   - **Doble función (Respuesta + Filtro Automático)**:
     - Si la encuesta pregunta *"¿Qué edad tiene?"*, responde `25 años`.
     - Si el anuncio de la empresa dice adentro *"Requisitos: Edad entre 30 y 45 años"* o *"Mayor de 30 años"*, el programa compara `30 > 25` y **descarta la oferta automáticamente** para que no te postules a plazas donde te rechazarían por la edad.
4. **`Tu Dirección o Colonia donde vives`**:
   - Ejemplo: `Colonia Escalón, Avenida Principal, Casa #10, San Salvador`.
   - Cuando una empresa pregunta: *"Coloque su dirección exacta de residencia"* o *"¿En qué colonia o municipio reside?"*, el asistente escribe esta dirección exacta.
5. **`¿Cuánto deseas ganar al mes? (USD - solo número)`**:
   - Ejemplo: `500`.
   - Cuando una empresa pregunta: *"Indique cuál es su pretensión salarial"* o *"¿Cuál es su aspiración salarial?"*, el sistema responde `500`.
6. **`¿Cuánto ganabas en tu último empleo? (USD - solo número)`**:
   - Ejemplo: `400`.
   - Cuando una empresa pregunta: *"¿Cuál fue su último salario devengado?"*, el sistema distingue que no están preguntando cuánto quieres ganar ahora sino cuánto ganabas antes, y responde `$400`.
7. **`Tu Estado Civil`**:
   - Opciones desplegables: `Soltero(a)`, `Acompañado(a) / Unión libre` o `Casado(a)`.
   - Responde preguntas como *"¿Cuál es su estado civil actual?"* o *"¿Es usted casado?"*.
8. **`Si preguntan '¿Tiene hijos?', ¿qué responder?`**:
   - Ejemplo: `No tengo hijos` o `Sí, tengo 1 hijo`.
   - Si una empresa hace una pregunta doble como *"¿Está casado y tiene hijos?"*, el asistente combina inteligentemente tu Estado Civil + tu Respuesta de Hijos en una sola oración natural.
9. **`¿Posees Licencia de Conducir o Moto/Vehículo propio?`**:
   - Opciones:
     - **`NO (Ignorar empleos que pidan licencia o moto)`**: Si eliges `NO`, cada vez que el asistente lea una oferta que adentro diga *"Indispensable licencia de conducir"*, *"Poseer motocicleta propia"* o *"Vehículo propio"*, **la descartará automáticamente**. Y si en una oferta de oficina te preguntan *"¿Posee vehículo?"*, responderá educadamente que te trasladas puntualmente en transporte público dentro de tu ciudad.
     - **`SI (Tengo licencia de conducir y/o vehículo)`**: Si eliges `SI`, el programa **no descartará** las ofertas que pidan licencia/vehículo y responderá *"Sí, cuento con licencia de conducir vigente y movilidad propia"*.
10. **`Motivo de salida de tu último trabajo`**:
    - Ejemplo: `Búsqueda de crecimiento profesional y mejores oportunidades laborales`.
    - Se usa cuando la empresa pregunta *"¿Por qué salió de su último empleo?"* o *"Motivo de retiro de su trabajo anterior"*.

---

### 🎓 Tarjeta 3: Tu Nivel Académico y Filtro de Estudios
1. **`Selecciona tu Nivel Académico Actual`**:
   - Menú desplegable con los 7 niveles educativos de El Salvador en orden jerárquico:
     1. `Educación Básica / Noveno Grado`
     2. `Bachillerato General / Técnico`
     3. `Estudiante Universitario (Activo)`
     4. `Técnico Universitario / ITCA`
     5. `Egresado Universitario`
     6. `Graduado Universitario (Licenciatura / Ingeniería)`
     7. `Maestría / Posgrado`
2. **`¿Estás estudiando actualmente (tienes horarios de clases)?`**:
   - Si eliges **`NO (Ya egresé/gradué - Disponibilidad completa)`**: cuando una empresa pregunte *"¿Estudia actualmente o tiene compromisos de horario?"*, el asistente responderá que ya no tienes choques de horario de clases y tienes disponibilidad completa.
   - Si eliges **`SI (Estudio actualmente)`**: responderá que estudias actualmente con horarios flexibles.
3. **`Nombre de tu Carrera o Título obtenido`**:
   - Ejemplo: `Bachiller General / Técnico en Administración de Empresas`.
   - Es el texto exacto que el asistente usará cuando te pregunten por tus estudios o formación académica.
4. **Interruptor `Usar mi Nivel Académico como filtro`**:
   - Si lo dejas **activado**, el programa protegerá tus postulaciones: por ejemplo, si seleccionaste que eres **Bachiller** o **Técnico Universitario**, y una oferta dice adentro *"Indispensable título universitario graduado de Licenciatura/Ingeniería"* o *"Maestría indispensable"*, la descartará automáticamente.

---

### 🌎 Tarjeta 4: Nivel de Inglés y Otros Idiomas que Hablas
1. **`Tu Nivel de Inglés`**:
   - Menú desplegable:
     - `Sin inglés (Solo Español)`
     - `A1 - Principiante`
     - `A2 - Básico / Pre-Intermedio`
     - `B1 - Intermedio`
     - `B2 - Intermedio Alto (Call Center / Bilingüe)`
     - `C1 - Avanzado`
     - `C2 - Nativo / Bilingüe Completo`
   - **¿Cómo filtra y cómo responde?**
     - Si eliges `Sin inglés`, `A1`, `A2` o `B1`, y una oferta exige *"100% bilingüe / Inglés avanzado B2-C1 indispensable"*, el sistema **la descarta automáticamente**.
     - Si eliges `B2`, `C1` o `C2`, el sistema **sí te postulará** a plazas bilingües y Call Centers en inglés.
     - Cuando una encuesta pregunte *"¿Cuál es su nivel de inglés?"*, responderá con el nivel exacto que elegiste aquí.
2. **`Idiomas que dominas y su nivel`** + **`➕ Agregar otro idioma rápido`**:
   - Si además de español e inglés sabes otro idioma (*Francés, Portugués, Italiano, Alemán, Chino Mandarín, Japonés, Coreano o Lengua de Señas LESSA*), solo selecciónalo en la lista desplegable, elige el nivel (*Básico, Intermedio, Avanzado o Nativo*) y haz clic en el botón azul **`+ Añadir a mi lista`**.

---

### 📝 Tarjeta 5: Resumen de tu Experiencia y Carta de Presentación
1. **`Resumen corto de tu experiencia laboral`**:
   - Escribe en 2 o 3 líneas en qué has trabajado (por ejemplo: *"Experiencia en atención al cliente, facturación, manejo de caja, organización de archivos y control de inventario"*).
   - Cuando una empresa haga preguntas abiertas como *"Comente su experiencia en bodega/caja/atención"*, el asistente usará este resumen.
2. **`Tu Carta de Presentación`**:
   - Es el texto formal de presentación (máximo 1500 caracteres) que el asistente pega automáticamente cuando el portal muestra un cuadro de Carta de Presentación al postularte.
3. **Botón Verde `💾 Guardar Mi Perfil, Estudios e Idiomas`**:
   - Siempre que modifiques cualquier dato de esta pestaña, presiona este botón al final para guardarlo al instante.

---

## 8. Pestaña 3: `🎯 2. Qué Empleo Quiero` (Filtros positivos, salario, 16 categorías y bloqueos)

Aquí decides con precisión quirúrgica **a qué ofertas SÍ postularte y a cuáles NO**. Está dividida en 3 secciones:

---

### ✨ Sección 1: Búsqueda por Interés (`¿Qué puesto y qué salario QUIERES?`)
Es el **Filtro Positivo** (lo contrario a bloquear):

1. **`📍 Departamento / Ciudad en El Salvador`**:
   - Elige dónde buscas trabajo: *San Miguel, San Salvador, Santa Ana, La Libertad, Soyapango, Santa Tecla, Sonsonate, Usulután, La Unión, Morazán, La Paz, Cuscatlán, Chalatenango, Ahuachapán, San Vicente o Cabañas*.
   - El buscador cambiará automáticamente las direcciones web de los portales para buscar específicamente en tu zona.
2. **`💵 Salario Mínimo que Aceptas (USD, 0 = Cualquiera)`**:
   - Si escribes por ejemplo `400`, cuando el asistente abra una oferta que publique un sueldo menor (por ejemplo `$365.00`), la descartará diciendo: *"ofrece salario ($365) menor a tu mínimo deseado ($400)"*.
   - *(Si una oferta no especifica el salario en el anuncio, sí la permite para que no pierdas oportunidades donde el sueldo se negocia en la entrevista. Si pones `0`, acepta cualquier salario).*
3. **`📄 Páginas a revisar por portal`**:
   - Cada página de Computrabajo tiene **20 ofertas**.
   - Si pones `8`, el asistente revisará las **160 ofertas más recientes** de tu ciudad. Como el sistema recuerda en su base de datos las ofertas que ya vio, revisar 8 páginas le toma apenas unos segundos.
4. **`🎯 Puestos o Empresas en los que ESTÁS INTERESADO (Lo que SÍ quieres)`**:
   - Aquí puedes escribir separados por coma los puestos o empresas específicas que te interesan, por ejemplo:
     `cajero, auxiliar de bodega, recepcionista, digitador, soporte tecnico, pizza hut, wendys, kfc`
   - Cualquier oferta que contenga uno de tus intereses positivos en su título o empresa será aceptada como compatible (siempre y cuando no tenga ninguna palabra prohibida de tu lista negra).

---

### 📂 Sección 2: Categorías de Empleo en El Salvador (`Checklist + Desplegable de Puestos`)
Incluye un catálogo completo con las **16 categorías laborales de El Salvador**:

1. 🏢 **Administración, Oficina, Recepción, Caja y Atención al Cliente**
2. 📦 **Bodega, Inventario, Logística, Despacho y Almacén**
3. 🛍️ **Ventas en Sala, Mostrador, Almacenes y Asesoría Comercial**
4. 🍕 **Franquicias, Cadenas de Comida Rápida y Atención en Restaurante**
5. 💻 **Soporte Técnico, Informática, Redes y Sistemas (IT)**
6. 🧑‍💻 **Desarrollo de Software, Programación, Web y Bases de Datos**
7. 🎧 **Call Center, Teleoperador, Atención Telefónica y BPO**
8. 🏦 **Banca, Cajas Bancarias, Créditos, Cobros y Contabilidad**
9. 🛒 **Supermercados, Mercaderistas, Display y Gondoleros**
10. 🏭 **Producción, Operario de Planta, Manufactura y Control de Calidad**
11. 🏥 **Clínicas, Hospitales, Recepción Médica y Farmacias**
12. 🚚 **Transporte, Motorista, Reparto, Ruteo y Mensajería**
13. 🔧 **Mantenimiento General, Técnicos, Electricidad, Mecánica y Construcción**
14. 🎨 **Marketing Digital, Redes Sociales, Diseño Gráfico y Publicidad**
15. 📚 **Recursos Humanos, Capacitación, Docencia y Psicología**
16. 🛡️ **Seguridad, Vigilancia, Ordenanza y Limpieza**

#### ¿Cómo usar las categorías?
- **Casilla de verificación (`✔`)**: Marca únicamente los rubros donde sí quieres trabajar. Arriba a la derecha tienes los botones **`Marcar Todas`** y **`Desmarcar Todas`** para ir más rápido.
- **Botón `▾ Ver puestos`**: Haz clic en este botón a la derecha de cualquier categoría y se desplegarán **botones azules (`+ Recepcionista`, `+ Cajero / Cajera`, `+ Auxiliar de Bodega`, etc.)** con los trabajos más comunes de ese rubro en El Salvador.
- **Agregar en 1 clic**: Si haces clic sobre cualquiera de esos botones azules (`+ Puesto`), ese trabajo se agregará automáticamente a tu caja de **"Puestos en los que estás interesado"** de arriba.

---

### 🚫 Sección 3: Lo que NO Quieres (`Puestos o Empresas Bloqueadas`) y Opciones del Motor
1. **Cuadro de texto de palabras bloqueadas**:
   - Contiene palabras separadas por coma de trabajos o empresas a los que **jamás** quieres postularte (ej. `cocinero, lavaplatos, asador, pollo campero, motorista, vendedor de campo, gerente, supervisor`).
   - Puedes borrar o agregar cualquier palabra que quieras. Si deseas postularte a un rubro que antes estaba bloqueado (por ejemplo, si eres motorista y sí quieres plazas de `motorista`), simplemente borra la palabra `motorista` de esta caja y marca la categoría 12 arriba.
2. **Interruptores del motor**:
   - **`Auto-postularme en 1 clic dentro de Computrabajo y responder preguntas de selección`**: Déjalo activado para que el programa haga todo el proceso de postulación por ti.
   - **`Ocultar la ventana del navegador mientras busca (Modo silencioso)`**: Si lo activas, el navegador trabajará invisible en segundo plano sin abrir ventana en tu barra de tareas. Si lo dejas desactivado, podrás ver en pantalla cómo el navegador entra y responde las preguntas.
   - **`⚡ Modo Ultra-Ligero (PCs con 2GB RAM, Intel Celeron y Disco Duro HDD)`**: Viene **activado por defecto**. Bloquea imágenes y anuncios pesados durante la búsqueda para que la computadora vaya rápida y ligera.
3. **Botón Verde `💾 Guardar Qué Empleo Quiero y Mis Filtros`**:
   - Guarda tus filtros y limpia automáticamente de tu tabla cualquier oferta vieja que ya no encaje con tus nuevas preferencias.

---

## 9. Pestaña 4: `🔑 3. Conectar Cuentas` (Computrabajo, Gmail con código de 16 letras y WhatsApp Web)

### 🌐 1. Conectar tu Cuenta de Computrabajo (Paso Principal)
Para que el asistente pueda postularse con tu perfil de Computrabajo:
1. Asegúrate de no tener otras ventanas del navegador del programa abiertas.
2. Haz clic en el botón naranja **`🔑 Abrir Computrabajo (Iniciar Sesión o Registrarse)`**.
3. Se abrirá tu navegador normal instalado en la computadora (Google Chrome, Microsoft Edge o Brave) **sin bloqueos de automatización**, directamente en `https://candidato.sv.computrabajo.com/`.
4. Puedes **crear una cuenta nueva**, entrar con **Continuar con Google** o iniciar sesión con tu correo y contraseña normalmente.
5. *(Recomendado)* Verifica en la sección **"Mi CV"** de Computrabajo que ya tengas subida tu foto formal de perfil, tu archivo PDF del CV y tu carta de presentación.
6. Cuando ya veas tu nombre o **"Mi CV"** arriba en Computrabajo, **cierra esa ventana del navegador con la `X`**.
7. El programa comprobará automáticamente si la sesión quedó activa:
   - Si todo salió bien, el estado cambiará a verde (**`✔ Sesión de Computrabajo ACTIVA y verificada`**).
   - Si cerraste la ventana antes de terminar de entrar, te avisará con claridad para que vuelvas a intentarlo.
   - Además cuentas con los botones **`🔍 Verificar Sesión`** (para comprobar en cualquier momento si sigues conectado) y **`🔄 Reiniciar / Cambiar Cuenta`** (por si deseas borrar la sesión y entrar con otra cuenta).

---

### 📧 2. Tu Correo Gmail (Opcional — Para ofertas que piden enviar CV por correo)
Algunas empresas ponen en la descripción del anuncio: *"Interesados enviar su CV a reclutamiento@empresa.com"*. Si quieres que el programa les envíe tu PDF automáticamente:

1. Escribe tu dirección en **`Tu Correo Gmail:`** (también se usa cuando una encuesta de Computrabajo pregunta cuál es tu correo electrónico).
2. **¿Cómo obtener el `Código de 16 letras de Google (Contraseña de Aplicación)`?**
   - Por seguridad, Google no permite que programas externos usen tu contraseña normal de Gmail; en su lugar te da una clave especial de 16 letras:
     1. Haz clic en el botón gris **`❓ Crear código de 16 letras en Google`** dentro de la aplicación (te abrirá `https://myaccount.google.com/apppasswords`).
     2. *(Si Google te pide tener activada la "Verificación en 2 pasos" en tu cuenta, actívala primero con tu celular).*
     3. En donde dice **"Nombre de la aplicación"**, escribe `Job Finder` y dale a **Crear**.
     4. Google te mostrará un cuadro con **16 letras** (ejemplo: `abcd efgh ijkl mnop`).
     5. Copia esas 16 letras, pégalas en la casilla **`Código de 16 letras de Google`** de Job Finder PC y presiona **`💾 Guardar Mi Correo`**.
3. **Botón `📨 Probar Envío a Mi Correo`**:
   - Al presionarlo, el programa te enviará un correo de prueba a ti mismo con tu CV en PDF adjunto para que compruebes que todo quedó perfecto.
4. *(Nota: Si NO quieres enviar correos automáticos y solo quieres postularte dentro de la web de Computrabajo, solo escribe tu dirección de correo Gmail, deja el código de 16 letras en blanco y dale a Guardar).*

---

### 💬 3. WhatsApp Web (Opcional)
- **Si prefieres escribir tú mismo por WhatsApp**: Pon un **`0`** en la casilla **`Máximo de WhatsApps automáticos por día`** y presiona **`Guardar`**. Así el programa jamás abrirá tu WhatsApp, pero sí extraerá los números telefónicos de las ofertas y te los mostrará en la tabla para que tú les escribas cuando quieras.
- **Si quieres que el programa envíe tu CV por WhatsApp automáticamente**:
  1. Pon un límite seguro (por ejemplo `5` o `6` por día) y dale a **`Guardar`**.
  2. Haz clic en **`📱 Vincular QR de WhatsApp Web`**.
  3. Escanea el código QR con tu celular, espera a que carguen tus chats y **cierra esa ventana del navegador**.

---

## 10. Pestaña 5: `📋 Mis Postulaciones` (Tabla de seguimiento, Excel y registro de entrevistas)

Aquí tienes el directorio completo de todas las ofertas compatibles que el asistente ha encontrado y postulado para ti:

### Columnas de la Tabla
- **`Código`**: Identificador único corto de la oferta.
- **`Empresa`**: Nombre de la empresa reclutadora.
- **`Puesto de Trabajo`**: Nombre de la vacante.
- **`Categoría`**: Rubro laboral al que pertenece.
- **`Salario`**: Sueldo detectado en el anuncio (ej. `$450.00` o `No esp.`).
- **`¿Postulado?`**: Indica **`SI (Auto-postulado)`** o **`SI (Ya postulado)`** cuando ya aplicaste en Computrabajo.
- **`¿Te Llamaron?`**: Indica `NO` por defecto, o **`SI`** cuando marcas que la empresa ya te contactó.
- **`Teléfono / Correo`**: Números de teléfono (fijos o WhatsApp) y correos extraídos del interior del anuncio.
- **`Enlace Web`**: Dirección directa a la publicación original.

### Botones Superiores de la Tabla
1. **`🌐 Ver Anuncio en Web`**: Haz clic en cualquier fila de la tabla y presiona este botón para abrir la oferta original en tu navegador normal y leer todos sus detalles.
2. **`📞 ¡Me Llamaron a Entrevista!`**: Cuando una empresa te escriba por WhatsApp o te llame para citarte a entrevista, selecciónala en la tabla y pulsa este botón naranja. El contador de entrevistas subirá y quedará registrado en tu Excel.
3. **`📊 Abrir en Excel`**: Exporta y abre inmediatamente en Microsoft Excel el archivo **`reporte_empresas.csv`**, el cual incluye además una columna llamada **`Consejo de Preparación para Entrevista`** con recomendaciones específicas de qué temas repasar según el puesto.
4. **`🔄 Actualizar`**: Recarga la tabla con los últimos datos de la base de datos.

---

## 11. ¿Cómo funciona por dentro el Motor Inteligente de Respuestas y Filtros?

Cuando haces clic en **`⚡ Buscar Trabajo y Postularme Ahora`**, el asistente ejecuta este flujo exacto en cada oferta:

```
1. Lee el título y empresa en la lista de Computrabajo
   ├── ¿Contiene alguna palabra bloqueada ("Lo que NO quieres")? ──► Se descarta al instante (0 seg)
   ├── ¿Coincide con tus Categorías marcadas o "Lo que SÍ quieres"? ─► Si NO coincide, la salta
   └── ¿Ya nos postulamos antes a esta oferta en la Base de Datos? ──► Si YA está postulada, la salta en 1 ms
          │
          ▼ (Solo abre ofertas NUEVAS y compatibles)
2. Lee la descripción completa adentro del anuncio
   ├── ¿Exige licencia/moto y tú pusiste que NO tienes? ────────────► La descarta y recuerda no volver a abrirla
   ├── ¿Exige edad mínima mayor a tu edad actual? ──────────────────► La descarta y recuerda no volver a abrirla
   ├── ¿Exige 4 o más años de experiencia? ─────────────────────────► La descarta y recuerda no volver a abrirla
   ├── ¿Ofrece un salario menor a tu Salario Mínimo deseado? ───────► La descarta y recuerda no volver a abrirla
   ├── ¿Exige título universitario/maestría superior a tu nivel? ───► La descarta y recuerda no volver a abrirla
   └── ¿Exige inglés avanzado B2/C1 y tu nivel es básico? ──────────► La descarta y recuerda no volver a abrirla
          │
          ▼ (¡Oferta 100% compatible contigo!)
3. Auto-Postulación y Respuesta de Preguntas
   ├── Hace clic en "Postularme"
   ├── Si aparece el chat "Preguntas de selección" o encuesta:
   │     • Detecta qué pregunta hace la empresa (Salario, Dirección, Teléfono, Edad,
   │       Estado Civil, Hijos, Licencia, Estudios, Inglés, Motivo de salida o Experiencia)
   │     • Escribe tu respuesta configurada en el Paso 1 y presiona Enviar
   ├── Si pide Carta de Presentación, pega tu carta configurada
   └── Guarda la empresa, teléfonos, correos y salario en "Mis Postulaciones" y Excel
```

---

## 12. Preguntas Frecuentes y Solución de Problemas Comunes (FAQ)

### ❓ 1. "Le di a Buscar pero en la consola dice que el navegador ya está abierto en otra ventana"
- **Causa**: Dejaste abierta la ventana del navegador que se usó para iniciar sesión en Computrabajo o WhatsApp Web.
- **Solución**: Cierra la ventana del navegador de Chromium/Chrome que abrió el programa y vuelve a presionar **`⚡ Buscar Trabajo y Postularme Ahora`**.

### ❓ 2. "¿Por qué en la tabla dice `REQUIERE_LOGIN` en la columna `¿Postulado?`?"
- **Causa**: Aún no has iniciado sesión en Computrabajo dentro del navegador del programa, o tu sesión expiró.
- **Solución**: Ve a la pestaña **`🔑 3. Conectar Cuentas`**, haz clic en **`🔑 Abrir Computrabajo e Iniciar Sesión`**, entra a tu cuenta, cierra ese navegador y vuelve a darle a Buscar. El programa volverá a entrar automáticamente a las ofertas que quedaron en `REQUIERE_LOGIN` y las cambiará a `SI (Auto-postulado)`.

### ❓ 3. "Cuando navega veo las páginas de Computrabajo sin imágenes ni colores bonitos, ¿es normal?"
- **Sí, es totalmente normal y a propósito**: Es el **`⚡ Modo Ultra-Ligero`** trabajando. Al bloquear las imágenes y adornos pesados, el programa consume un 70% menos de memoria RAM e internet, ideal para PCs con 2 GB de RAM, procesador Intel Celeron y disco duro HDD. Si tienes una PC moderna con mucha RAM y quieres ver las imágenes mientras navega, solo desactiva el interruptor **`⚡ Modo Ultra-Ligero`** en la pestaña **`🎯 2. Qué Empleo Quiero`**.

### ❓ 4. "¿Cómo desactivo por completo el envío de WhatsApps o Correos si solo quiero postularme en Computrabajo?"
- Para **WhatsApp**: En **`🔑 3. Conectar Cuentas`**, pon `0` en *"Máximo de WhatsApps automáticos por día"* y dale a Guardar.
- Para **Correo**: En **`🔑 3. Conectar Cuentas`**, deja vacía la casilla *"Código de 16 letras de Google"* y dale a Guardar. Así el programa se postulará exclusivamente dentro de la plataforma web de Computrabajo.

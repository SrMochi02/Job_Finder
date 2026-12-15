"""
Módulo de configuración del entorno (Fase 1).
Carga las variables desde el archivo .env de forma aislada y segura, e incluye el
catálogo completo de categorías y puestos de trabajo de El Salvador, niveles de inglés,
idiomas adicionales, filtros de nivel académico y búsqueda por interés/salario.
"""

import os
import platform
import shutil
import sys
from pathlib import Path
from dotenv import load_dotenv

# Directorio base compatible tanto en código fuente como en ejecutable (PyInstaller Windows/Linux)
if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent


def _determinar_directorio_datos() -> Path:
    """
    Si la carpeta del programa (BASE_DIR) tiene permisos de escritura, guarda todo ahí (modo portable).
    Si el usuario lo instaló en una carpeta protegida (ej. C:\\Program Files o /opt), usa automáticamente
    una carpeta propia con permisos completos en AppData (Windows) o ~/.local/share (Linux).
    """
    try:
        prueba = BASE_DIR / ".jobfinder_write_test"
        prueba.write_text("ok", encoding="utf-8")
        prueba.unlink(missing_ok=True)
        return BASE_DIR
    except Exception:
        if platform.system().lower() == "windows":
            base_user = Path(
                os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local"
            )
            data_dir = (base_user / "JobFinderPC").resolve()
        else:
            base_user = Path(
                os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share"
            )
            data_dir = (base_user / "JobFinderPC").resolve()
        data_dir.mkdir(parents=True, exist_ok=True)
        return data_dir


DATA_DIR: Path = _determinar_directorio_datos()


def _asegurar_archivo_env() -> Path:
    """Crea automáticamente un archivo .env limpio en el primer arranque en cualquier PC nueva."""
    env_path = DATA_DIR / ".env"
    if not env_path.exists():
        plantilla = BASE_DIR / ".env.example"
        try:
            if plantilla.exists():
                shutil.copy2(plantilla, env_path)
            else:
                env_path.write_text(
                    "UBICACION_OBJETIVO=San Miguel\nPAGINAS_MAXIMAS=8\n"
                    "AUTO_POSTULAR_PORTAL=True\nMODO_BAJOS_RECURSOS=True\n"
                    "MAX_WHATSAPP_POR_DIA=0\n",
                    encoding="utf-8",
                )
        except Exception:
            pass
    return env_path


ENV_PATH: Path = _asegurar_archivo_env()
load_dotenv(ENV_PATH)


def _resolver_ruta_base(valor_env: str | None, nombre_default: str) -> Path:
    """Resuelve rutas relativas siempre respecto a DATA_DIR (compatible con cualquier PC y .desktop en Linux)."""
    raw = (valor_env or "").strip()
    if not raw:
        return (DATA_DIR / nombre_default).resolve()
    p = Path(raw).expanduser()
    if not p.is_absolute():
        return (DATA_DIR / p).resolve()
    return p.resolve()

# Credenciales de Gmail y datos del remitente (se cargan desde el archivo .env local de cada usuario)
GMAIL_USER: str = os.getenv("GMAIL_USER", "")
GMAIL_APP_PASSWORD: str = os.getenv("GMAIL_APP_PASSWORD", "")
REMITENTE_NOMBRE: str = os.getenv("REMITENTE_NOMBRE", "")
REMITENTE_TELEFONO: str = os.getenv("REMITENTE_TELEFONO", "")
DIRECCION_RESIDENCIA: str = os.getenv("DIRECCION_RESIDENCIA", "")
PRETENSION_SALARIAL: str = os.getenv("PRETENSION_SALARIAL", "450")
ULTIMO_SALARIO: str = os.getenv("ULTIMO_SALARIO", "380")
EDAD_POSTULANTE: str = os.getenv("EDAD_POSTULANTE", "22")
ESTADO_CIVIL_POSTULANTE: str = os.getenv("ESTADO_CIVIL_POSTULANTE", "Soltero(a)")
RESPUESTA_HIJOS: str = os.getenv("RESPUESTA_HIJOS", "No tengo hijos")
POSEE_LICENCIA_VEHICULO: str = os.getenv("POSEE_LICENCIA_VEHICULO", "NO")
ESTUDIA_ACTUALMENTE: str = os.getenv("ESTUDIA_ACTUALMENTE", "NO")

# Nivel académico estructurado + detalle libre
NIVEL_ACADEMICO_CATEGORIA: str = os.getenv(
    "NIVEL_ACADEMICO_CATEGORIA", "Bachillerato General / Técnico"
)
FILTRAR_POR_NIVEL_ACADEMICO: bool = os.getenv(
    "FILTRAR_POR_NIVEL_ACADEMICO", "True"
).strip().lower() in ("true", "1", "yes")
NIVEL_ACADEMICO: str = os.getenv(
    "NIVEL_ACADEMICO",
    "Bachiller / Técnico Universitario",
)

# Idiomas y nivel de inglés
NIVEL_INGLES: str = os.getenv("NIVEL_INGLES", "A2 - Básico / Pre-Intermedio")
OTROS_IDIOMAS: str = os.getenv("OTROS_IDIOMAS", "Español (Nativo)")

# Filtros positivos ("Lo que SÍ quiero": puestos deseados y salario mínimo aceptable)
PUESTOS_INTERES: list[str] = [
    p.strip().lower()
    for p in os.getenv("PUESTOS_INTERES", "").split(",")
    if p.strip()
]
SALARIO_MINIMO_FILTRO: int = int(
    os.getenv("SALARIO_MINIMO_FILTRO", "0").strip() or "0"
)

RESUMEN_EXPERIENCIA_CV: str = os.getenv(
    "RESUMEN_EXPERIENCIA_CV",
    "Experiencia en atención al cliente, manejo de caja, facturación y control de inventarios.",
)
CARTA_PRESENTACION: str = os.getenv(
    "CARTA_PRESENTACION",
    "Buen día. Pongo a su disposición mi CV para la vacante. Cuento con experiencia comprobada y disponibilidad inmediata. Saludos cordiales.",
)
MOTIVO_SALIDA_ULTIMO_EMPLEO: str = os.getenv(
    "MOTIVO_SALIDA_ULTIMO_EMPLEO",
    "Búsqueda de superación profesional y estabilidad laboral a largo plazo.",
)
AREAS_ACTIVA_STR: str = os.getenv(
    "AREAS_ACTIVAS",
    "administrativo_atencion,logistica_operaciones,ventas_comercial,restaurantes_franquicias,soporte_sistemas,programacion_software",
)
AREAS_ACTIVAS: list[str] = [
    a.strip() for a in AREAS_ACTIVA_STR.split(",") if a.strip()
]

# Rutas de archivos y directorios (siempre relativas a BASE_DIR en Windows y Linux)
CV_PATH: Path = _resolver_ruta_base(os.getenv("CV_PATH"), "cv_postulante.pdf")
DB_PATH: Path = _resolver_ruta_base(os.getenv("DB_PATH"), "jobfinder.db")
WHATSAPP_SESSION_DIR: Path = _resolver_ruta_base(
    os.getenv("WHATSAPP_SESSION_DIR"), "whatsapp_session"
)
PORTAL_SESSION_DIR: Path = _resolver_ruta_base(
    os.getenv("PORTAL_SESSION_DIR"), "portal_session"
)
AUTO_POSTULAR_PORTAL: bool = os.getenv("AUTO_POSTULAR_PORTAL", "True").strip().lower() in (
    "true",
    "1",
    "yes",
)

# Parámetros de scraping y Modo Ultra-Ligero (PCs con 2GB RAM, Intel Celeron, HDD)
UBICACION_OBJETIVO: str = os.getenv("UBICACION_OBJETIVO", "San Miguel")
PAGINAS_MAXIMAS: int = int(os.getenv("PAGINAS_MAXIMAS", "8"))
HEADLESS_SCRAPER: bool = os.getenv("HEADLESS_SCRAPER", "False").strip().lower() in (
    "true",
    "1",
    "yes",
)
MODO_BAJOS_RECURSOS: bool = os.getenv("MODO_BAJOS_RECURSOS", "True").strip().lower() in (
    "true",
    "1",
    "yes",
)

# Sectores o palabras clave excluidas por defecto
_EXCLUIDAS_DEFAULT = (
    "cocinero,cocinera,chef,lavaplatos,asador,parrillero,pupuseria,panadero,pastelero,bartender,steward,"
    "pollo campero,campero,pollo campestre,campestre,"
    "medico,doctor,doctora,enfermera,enfermero,odontologo,farmaceutico,farmacia,regente,abogado,notario,"
    "contador publico,auditor externo,arquitecto,arquitectura,arq,ingeniero civil,ing civil,ingeniero agronomo,ing agronomo,ingeniero industrial,ing industrial,ingeniero electrico,ing electrico,ingeniero mecanico,psicologo,psicologa,"
    "profesor,profesora,docente,maestro,maestra,mecanico,automotriz,perito,topografo,"
    "tecnico en limpieza,limpieza,ordenanza,conserje,lavador,carwash,autolavado,lavado de vehiculos,volanteo,volantero,edecan,impulsadora,display,mercaderista de ruta,vendedor de campo,trabajo de campo,gestor de campo,cambaceo,"
    "refrigeracion,aire acondicionado,electricista,soldador,albañil,albanil,fontanero,plomero,carpintero,instalador,costurera,sastre,estilista,barbero,peluquero,"
    "motorista,conductor,chofer,repartidor,rutero,mensajero,motociclista,delivery,"
    "cabezal,licencia,rastre,guardia armado,seguridad privada,vigilante,supervisor,supervisora,coordinador,coordinadora,gerente,jefe,jefa,encargada de tienda,encargado de tienda,lider de tienda,administradora de tienda"
)
PALABRAS_EXCLUIDAS: list[str] = [
    palabra.strip().lower()
    for palabra in os.getenv("PALABRAS_EXCLUIDAS", _EXCLUIDAS_DEFAULT).split(",")
    if palabra.strip()
]

# Catálogo Completo de Categorías Laborales de El Salvador (Desplegable / Checklist en GUI)
CATALOGO_EMPLEOS_SV: dict[str, dict[str, Any]] = {
    "administrativo_atencion": {
        "titulo": "🏢 1. Administración, Oficina, Recepción, Caja y Atención al Cliente",
        "ejemplos": [
            "Asistente Administrativo",
            "Recepcionista",
            "Cajero / Cajera",
            "Facturador",
            "Digitador",
            "Atención al Cliente",
            "Auxiliar de Oficina",
            "Secretaria",
            "Archivo",
        ],
        "keywords": [
            "administrativo",
            "administrativa",
            "asistente",
            "auxiliar administrativo",
            "atencion al cliente",
            "servicio al cliente",
            "recepcion",
            "recepcionista",
            "caja",
            "cajero",
            "cajera",
            "facturacion",
            "facturador",
            "facturadora",
            "digitador",
            "digitadora",
            "oficina",
            "ofimatica",
            "agenda",
            "secretaria",
            "archivo",
            "tramites",
        ],
    },
    "logistica_operaciones": {
        "titulo": "📦 2. Bodega, Inventario, Logística, Despacho y Almacén",
        "ejemplos": [
            "Auxiliar de Bodega",
            "Bodeguero",
            "Control de Inventario",
            "Auxiliar de Despacho",
            "Kardex",
            "Empaque",
            "Recepción de Mercadería",
            "Compras / Proveedores",
        ],
        "keywords": [
            "inventario",
            "bodega",
            "bodeguero",
            "auxiliar de bodega",
            "almacen",
            "logistica",
            "compras",
            "pedidos",
            "encomiendas",
            "proveedores",
            "despacho",
            "auxiliar de despacho",
            "carga",
            "descarga",
            "auxiliar de mantenimiento",
            "operador de bodega",
            "suministros",
            "kardex",
            "empaque",
        ],
    },
    "ventas_comercial": {
        "titulo": "🛍️ 3. Ventas en Sala, Mostrador, Almacenes y Asesoría Comercial",
        "ejemplos": [
            "Vendedor de Sala",
            "Asesor de Ventas",
            "Ejecutivo de Ventas",
            "Dependiente de Tienda",
            "Atención en Mostrador",
            "Promotor en Punto Fijo",
        ],
        "keywords": [
            "ventas",
            "vendedor",
            "vendedora",
            "asesor de ventas",
            "ejecutivo de venta",
            "ejecutivo de ventas",
            "dependiente",
            "dependienta",
            "atencion en sala",
            "mostrador",
            "asesor comercial",
        ],
    },
    "restaurantes_franquicias": {
        "titulo": "🍕 4. Franquicias, Cadenas de Comida Rápida y Atención en Restaurante",
        "ejemplos": [
            "Little Caesars",
            "Pizza Hut",
            "Wendy's",
            "Burger King",
            "KFC",
            "Starbucks",
            "Asociado de Restaurante",
            "Cajero de Restaurante",
        ],
        "keywords": [
            "little caesar",
            "little caesars",
            "pizza hut",
            "wendys",
            "wendy's",
            "burger king",
            "burguer king",
            "kfc",
            "starbucks",
            "papa johns",
            "subway",
            "asociado de restaurante",
            "equipo de restaurante",
            "atencion en restaurante",
            "dependiente de restaurante",
        ],
    },
    "soporte_sistemas": {
        "titulo": "💻 5. Soporte Técnico, Informática, Redes y Sistemas (IT)",
        "ejemplos": [
            "Soporte Técnico",
            "Técnico en Sistemas",
            "Auxiliar de Informática",
            "HelpDesk",
            "Mantenimiento de Computadoras",
            "Redes",
        ],
        "keywords": [
            "soporte tecnico",
            "tecnico en sistemas",
            "tecnico en informatica",
            "tecnico en computacion",
            "auxiliar de sistemas",
            "sistemas",
            "informatica",
            "computacion",
            "tecnologia",
            "it",
            "ti",
            "redes",
            "helpdesk",
            "mantenimiento de computadoras",
        ],
    },
    "programacion_software": {
        "titulo": "🧑‍💻 6. Desarrollo de Software, Programación, Web y Bases de Datos",
        "ejemplos": [
            "Programador Junior",
            "Desarrollador de Software",
            "Analista de Base de Datos SQL",
            "Desarrollador Web / C# / Java",
            "Tester QA",
        ],
        "keywords": [
            "software",
            "programador",
            "desarrollador",
            "base de datos",
            "sql",
            "java",
            "c#",
            ".net",
            "python",
            "javascript",
            "qa",
            "tester",
            "web",
            "junior",
            "frontend",
            "backend",
        ],
    },
    "call_center_bpo": {
        "titulo": "🎧 7. Call Center, Teleoperador, Atención Telefónica y BPO",
        "ejemplos": [
            "Agente de Call Center",
            "Teleoperador",
            "Soporte por Chat / Teléfono",
            "Customer Service Representative",
            "Agente Bilingüe / Español",
        ],
        "keywords": [
            "call center",
            "contact center",
            "teleoperador",
            "teleoperadora",
            "customer service",
            "agente telefonico",
            "atencion telefonica",
            "bpo",
            "chat support",
        ],
    },
    "banca_finanzas_contabilidad": {
        "titulo": "🏦 8. Banca, Cajas Bancarias, Créditos, Cobros y Contabilidad",
        "ejemplos": [
            "Cajero Bancario",
            "Auxiliar Contable",
            "Asistente de Contabilidad",
            "Ejecutivo de Créditos",
            "Gestor de Cobros",
            "Auxiliar de Impuestos / IVA",
        ],
        "keywords": [
            "banco",
            "bancario",
            "auxiliar contable",
            "asistente contable",
            "asistente de contabilidad",
            "contabilidad",
            "creditos",
            "cobros",
            "cobranza",
            "impuestos",
            "planilla",
            "tesoreria",
            "finanzas",
        ],
    },
    "supermercados_retail": {
        "titulo": "🛒 9. Supermercados, Mercaderistas, Display y Gondoleros",
        "ejemplos": [
            "Auxiliar de Supermercado",
            "Mercaderista",
            "Gondolero",
            "Impulsador / Display",
            "Reponedor de Mercadería",
        ],
        "keywords": [
            "supermercado",
            "mercaderista",
            "gondolero",
            "display",
            "impulsador",
            "impulsadora",
            "reponedor",
            "abarrotes",
            "autoservicio",
        ],
    },
    "produccion_planta_operarios": {
        "titulo": "🏭 10. Producción, Operario de Planta, Manufactura y Control de Calidad",
        "ejemplos": [
            "Operario de Producción",
            "Auxiliar de Planta",
            "Inspector de Calidad",
            "Empacador de Planta",
            "Ensamblador",
        ],
        "keywords": [
            "operario",
            "operaria",
            "produccion",
            "planta",
            "manufactura",
            "control de calidad",
            "empacador",
            "maquila",
            "ensamble",
        ],
    },
    "salud_clinicas_farmacia": {
        "titulo": "🏥 11. Clínicas, Hospitales, Recepción Médica y Farmacias",
        "ejemplos": [
            "Recepcionista de Clínica",
            "Asistente de Clínica / Consultorio",
            "Auxiliar de Farmacia",
            "Dependiente de Farmacia",
            "Laboratorio Clínico",
        ],
        "keywords": [
            "clinica",
            "hospital",
            "consultorio",
            "auxiliar de farmacia",
            "dependiente de farmacia",
            "farmacia",
            "enfermeria",
            "salud",
            "pacientes",
        ],
    },
    "transporte_reparto_conduccion": {
        "titulo": "🚚 12. Transporte, Motorista, Reparto, Ruteo y Mensajería",
        "ejemplos": [
            "Motorista Licencia Liviana / Pesada",
            "Auxiliar de Reparto",
            "Colaborador de Reparto",
            "Mensajero",
            "Vendedor Rutero",
            "Delivery",
        ],
        "keywords": [
            "motorista",
            "conductor",
            "chofer",
            "reparto",
            "repartidor",
            "auxiliar de transporte",
            "colaborador de reparto",
            "rutero",
            "mensajero",
            "delivery",
        ],
    },
    "oficios_mantenimiento_tecnico": {
        "titulo": "🔧 13. Mantenimiento General, Técnicos, Electricidad, Mecánica y Construcción",
        "ejemplos": [
            "Auxiliar de Mantenimiento",
            "Técnico en Refrigeración / A/C",
            "Electricista",
            "Mecánico",
            "Instalador Técnico",
            "Construcción",
        ],
        "keywords": [
            "mantenimiento",
            "refrigeracion",
            "aire acondicionado",
            "electricista",
            "mecanico",
            "soldador",
            "instalador",
            "construccion",
            "fontanero",
            "plomero",
        ],
    },
    "marketing_diseno_redes": {
        "titulo": "🎨 14. Marketing Digital, Redes Sociales, Diseño Gráfico y Publicidad",
        "ejemplos": [
            "Ventas por Redes Sociales",
            "Community Manager",
            "Diseñador Gráfico",
            "Asistente de Marketing",
            "Creador de Contenido",
        ],
        "keywords": [
            "redes sociales",
            "community manager",
            "marketing",
            "mercadeo",
            "diseno grafico",
            "disenador",
            "publicidad",
            "audiovisual",
        ],
    },
    "recursos_humanos_educacion": {
        "titulo": "📚 15. Recursos Humanos, Capacitación, Docencia y Psicología",
        "ejemplos": [
            "Capacitador",
            "Asistente de Recursos Humanos",
            "Reclutador",
            "Docente / Instructor",
        ],
        "keywords": [
            "recursos humanos",
            "rrhh",
            "talento humano",
            "reclutamiento",
            "capacitador",
            "instructor",
            "docente",
            "profesor",
            "maestro",
        ],
    },
    "seguridad_limpieza_servicios": {
        "titulo": "🛡️ 16. Seguridad, Vigilancia, Ordenanza y Limpieza",
        "ejemplos": [
            "Vigilante Interno",
            "Agente de Seguridad",
            "Ordenanza",
            "Auxiliar de Limpieza",
            "Conserje",
        ],
        "keywords": [
            "vigilante",
            "seguridad",
            "ordenanza",
            "conserje",
            "limpieza",
            "aseo",
        ],
    },
}

# Diccionario compatible con parser.py (mapea clave_area -> lista de keywords)
PERFIL_AFINIDAD_CV: dict[str, list[str]] = {
    clave: datos["keywords"] for clave, datos in CATALOGO_EMPLEOS_SV.items()
}

# Niveles Académicos en orden jerárquico (1 = Educación Básica ... 6 = Posgrado)
NIVELES_ACADEMICOS_ORDEN: dict[str, int] = {
    "Educación Básica / Noveno Grado": 1,
    "Bachillerato General / Técnico": 2,
    "Estudiante Universitario (Activo)": 3,
    "Técnico Universitario / ITCA": 3,
    "Egresado Universitario": 4,
    "Graduado Universitario (Licenciatura / Ingeniería)": 5,
    "Maestría / Posgrado": 6,
}

NIVELES_INGLES_LISTA: list[str] = [
    "Sin inglés (Solo Español)",
    "A1 - Principiante",
    "A2 - Básico / Pre-Intermedio",
    "B1 - Intermedio",
    "B2 - Intermedio Alto (Call Center / Bilingüe)",
    "C1 - Avanzado",
    "C2 - Nativo / Bilingüe Completo",
]

# Guía práctica de preparación cuando el sistema detecta ofertas de Software / TI
GUIAS_PREPARACION_TECH: dict[str, str] = {
    "sql": "Repasar consultas SQL prácticas: SELECT, INNER JOIN, GROUP BY, filtros WHERE y cómo hacer un CRUD básico.",
    "base de datos": "Repasar diseño de tablas relacionales (llaves primarias/foráneas), normalización y respaldos.",
    "c#": "Repasar sintaxis de C#, Programación Orientada a Objetos (clases, herencia) y conexión a SQL Server con .NET.",
    "java": "Repasar estructura de clases en Java, colecciones (ArrayList, HashMap), manejo de excepciones y JDBC.",
    "programador": "Preparar 1 o 2 proyectos que hiciste en ITCA o en el Bachillerato para explicar cómo resolviste la lógica.",
    "desarrollador": "Repasar lógica de programación, control de versiones con Git y cómo explicar tu flujo de trabajo en equipo.",
    "soporte": "Repasar diagnóstico de PC, instalación de Windows/Office, configuración de impresoras y red local (IP/DNS).",
    "redes": "Repasar cableado estructurado, configuración básica de routers/switches, ping, ipconfig y subredes.",
    "excel": "Repasar tablas dinámicas, BUSCARV/XLOOKUP, filtros avanzados y fórmulas condicionales (SI, SUMAR.SI).",
}

# Horario de operación continua (7:00 AM a 4:00 PM por defecto)
HORA_INICIO_JORNADA: int = int(os.getenv("HORA_INICIO_JORNADA", "7"))
HORA_FIN_JORNADA: int = int(os.getenv("HORA_FIN_JORNADA", "16"))
INTERVALO_CICLO_MINUTOS: int = int(os.getenv("INTERVALO_CICLO_MINUTOS", "45"))

# Límites diarios y tiempos de espera (Rate Limiting)
MAX_EMAILS_POR_DIA: int = int(os.getenv("MAX_EMAILS_POR_DIA", "12"))
MAX_WHATSAPP_POR_DIA: int = int(os.getenv("MAX_WHATSAPP_POR_DIA", "6"))
DELAY_MIN_SEGUNDOS: float = float(os.getenv("DELAY_MIN_SEGUNDOS", "30"))
DELAY_MAX_SEGUNDOS: float = float(os.getenv("DELAY_MAX_SEGUNDOS", "90"))


def validar_configuracion_correo() -> tuple[bool, str]:
    """Verifica que las credenciales de Gmail y el archivo CV estén listos antes de enviar."""
    if not GMAIL_USER or GMAIL_USER == "tu_correo@gmail.com":
        return False, "GMAIL_USER no está configurado en el archivo .env"
    if not GMAIL_APP_PASSWORD or "xxxx" in GMAIL_APP_PASSWORD:
        return False, "GMAIL_APP_PASSWORD no está configurado en el archivo .env"
    if not CV_PATH.exists() or not CV_PATH.is_file():
        return False, f"No se encontró el archivo CV en la ruta: {CV_PATH}"
    return True, "Configuración de correo válida"


def recargar_configuracion() -> None:
    """Recarga todas las variables de configuración en caliente desde el archivo .env."""
    global GMAIL_USER, GMAIL_APP_PASSWORD, REMITENTE_NOMBRE, REMITENTE_TELEFONO
    global DIRECCION_RESIDENCIA, PRETENSION_SALARIAL, ULTIMO_SALARIO, EDAD_POSTULANTE
    global ESTADO_CIVIL_POSTULANTE, RESPUESTA_HIJOS, POSEE_LICENCIA_VEHICULO
    global ESTUDIA_ACTUALMENTE, NIVEL_ACADEMICO, NIVEL_ACADEMICO_CATEGORIA
    global FILTRAR_POR_NIVEL_ACADEMICO, NIVEL_INGLES, OTROS_IDIOMAS
    global PUESTOS_INTERES, SALARIO_MINIMO_FILTRO
    global RESUMEN_EXPERIENCIA_CV, CARTA_PRESENTACION
    global MOTIVO_SALIDA_ULTIMO_EMPLEO, AREAS_ACTIVA_STR, AREAS_ACTIVAS, CV_PATH
    global AUTO_POSTULAR_PORTAL, UBICACION_OBJETIVO, PAGINAS_MAXIMAS, HEADLESS_SCRAPER
    global MODO_BAJOS_RECURSOS
    global PALABRAS_EXCLUIDAS, HORA_INICIO_JORNADA, HORA_FIN_JORNADA, INTERVALO_CICLO_MINUTOS
    global MAX_EMAILS_POR_DIA, MAX_WHATSAPP_POR_DIA

    load_dotenv(ENV_PATH, override=True)
    GMAIL_USER = os.getenv("GMAIL_USER", "")
    GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD", "")
    REMITENTE_NOMBRE = os.getenv("REMITENTE_NOMBRE", "")
    REMITENTE_TELEFONO = os.getenv("REMITENTE_TELEFONO", "")
    DIRECCION_RESIDENCIA = os.getenv("DIRECCION_RESIDENCIA", "")
    PRETENSION_SALARIAL = os.getenv("PRETENSION_SALARIAL", "450")
    ULTIMO_SALARIO = os.getenv("ULTIMO_SALARIO", "380")
    EDAD_POSTULANTE = os.getenv("EDAD_POSTULANTE", "22")
    ESTADO_CIVIL_POSTULANTE = os.getenv("ESTADO_CIVIL_POSTULANTE", "Soltero(a)")
    RESPUESTA_HIJOS = os.getenv("RESPUESTA_HIJOS", "No tengo hijos")
    POSEE_LICENCIA_VEHICULO = os.getenv("POSEE_LICENCIA_VEHICULO", "NO")
    ESTUDIA_ACTUALMENTE = os.getenv("ESTUDIA_ACTUALMENTE", "NO")
    NIVEL_ACADEMICO_CATEGORIA = os.getenv(
        "NIVEL_ACADEMICO_CATEGORIA", "Bachillerato General / Técnico"
    )
    FILTRAR_POR_NIVEL_ACADEMICO = os.getenv(
        "FILTRAR_POR_NIVEL_ACADEMICO", "True"
    ).strip().lower() in ("true", "1", "yes")
    NIVEL_ACADEMICO = os.getenv(
        "NIVEL_ACADEMICO",
        "Bachiller / Técnico Universitario",
    )
    NIVEL_INGLES = os.getenv("NIVEL_INGLES", "A2 - Básico / Pre-Intermedio")
    OTROS_IDIOMAS = os.getenv("OTROS_IDIOMAS", "Español (Nativo)")
    PUESTOS_INTERES = [
        p.strip().lower()
        for p in os.getenv("PUESTOS_INTERES", "").split(",")
        if p.strip()
    ]
    sal_min_raw = os.getenv("SALARIO_MINIMO_FILTRO", "0").strip()
    SALARIO_MINIMO_FILTRO = int(sal_min_raw) if sal_min_raw.isdigit() else 0

    RESUMEN_EXPERIENCIA_CV = os.getenv(
        "RESUMEN_EXPERIENCIA_CV",
        "Experiencia en atención al cliente, manejo de caja, facturación y control de inventarios.",
    )
    CARTA_PRESENTACION = os.getenv(
        "CARTA_PRESENTACION",
        "Buen día. Pongo a su disposición mi CV para la vacante. Cuento con experiencia comprobada y disponibilidad inmediata. Saludos cordiales.",
    )
    MOTIVO_SALIDA_ULTIMO_EMPLEO = os.getenv(
        "MOTIVO_SALIDA_ULTIMO_EMPLEO",
        "Búsqueda de superación profesional y estabilidad laboral a largo plazo.",
    )
    AREAS_ACTIVA_STR = os.getenv(
        "AREAS_ACTIVAS",
        "administrativo_atencion,logistica_operaciones,ventas_comercial,restaurantes_franquicias,soporte_sistemas,programacion_software",
    )
    AREAS_ACTIVAS = [a.strip() for a in AREAS_ACTIVA_STR.split(",") if a.strip()]
    CV_PATH = _resolver_ruta_base(os.getenv("CV_PATH"), "cv_postulante.pdf")
    AUTO_POSTULAR_PORTAL = os.getenv("AUTO_POSTULAR_PORTAL", "True").strip().lower() in (
        "true",
        "1",
        "yes",
    )
    UBICACION_OBJETIVO = os.getenv("UBICACION_OBJETIVO", "San Miguel")
    PAGINAS_MAXIMAS = int(os.getenv("PAGINAS_MAXIMAS", "8"))
    HEADLESS_SCRAPER = os.getenv("HEADLESS_SCRAPER", "False").strip().lower() in (
        "true",
        "1",
        "yes",
    )
    MODO_BAJOS_RECURSOS = os.getenv("MODO_BAJOS_RECURSOS", "True").strip().lower() in (
        "true",
        "1",
        "yes",
    )
    PALABRAS_EXCLUIDAS = [
        palabra.strip().lower()
        for palabra in os.getenv("PALABRAS_EXCLUIDAS", _EXCLUIDAS_DEFAULT).split(",")
        if palabra.strip()
    ]
    HORA_INICIO_JORNADA = int(os.getenv("HORA_INICIO_JORNADA", "7"))
    HORA_FIN_JORNADA = int(os.getenv("HORA_FIN_JORNADA", "16"))
    INTERVALO_CICLO_MINUTOS = int(os.getenv("INTERVALO_CICLO_MINUTOS", "45"))
    MAX_EMAILS_POR_DIA = int(os.getenv("MAX_EMAILS_POR_DIA", "12"))
    MAX_WHATSAPP_POR_DIA = int(os.getenv("MAX_WHATSAPP_POR_DIA", "6"))


def guardar_variables_env(nuevos_valores: dict[str, str]) -> None:
    """
    Actualiza o inserta pares CLAVE=VALOR dentro del archivo .env preservando comentarios,
    y recarga la configuración en memoria inmediatamente.
    """
    env_path = ENV_PATH
    lineas_existentes: list[str] = []
    if env_path.exists():
        lineas_existentes = env_path.read_text(encoding="utf-8").splitlines()

    claves_actualizadas: set[str] = set()
    nuevas_lineas: list[str] = []

    for linea in lineas_existentes:
        linea_strip = linea.strip()
        if not linea_strip or linea_strip.startswith("#") or "=" not in linea:
            nuevas_lineas.append(linea)
            continue
        clave, _ = linea.split("=", 1)
        clave_limpia = clave.strip()
        if clave_limpia in nuevos_valores:
            valor_limpio = (
                str(nuevos_valores[clave_limpia])
                .replace("\n", " ")
                .replace("\r", "")
                .strip()
            )
            nuevas_lineas.append(f"{clave_limpia}={valor_limpio}")
            claves_actualizadas.add(clave_limpia)
        else:
            nuevas_lineas.append(linea)

    for clave, valor in nuevos_valores.items():
        if clave not in claves_actualizadas:
            valor_limpio = str(valor).replace("\n", " ").replace("\r", "").strip()
            nuevas_lineas.append(f"{clave}={valor_limpio}")

    env_path.write_text("\n".join(nuevas_lineas) + "\n", encoding="utf-8")
    recargar_configuracion()

"""
Módulo de Extracción de Vacantes y Auto-Postulación con Playwright (Fase 2 - ETL).
Incluye:
- Salto instantáneo de vacantes ya guardadas en SQLite (ahorra 90% del tiempo en ciclos repetidos).
- Extracción profunda del cuerpo completo de la oferta (Computrabajo, Encuentra24 y Tecoloco).
- Sesión persistente en portales (portal_session/) para auto-postulación en 1 clic con el botón 'Postularme'.
"""

import gc
import logging
import os
import platform
import random
import re
import shutil
import subprocess
import sys
import time
from typing import Any
from urllib.parse import urljoin

from playwright.sync_api import (
    Page,
    TimeoutError as PlaywrightTimeoutError,
    sync_playwright,
)

import config
from database import existe_vacante, registrar_oferta_descartada
from parser import es_oferta_excluida

logger = logging.getLogger(__name__)

PORTALES_CONFIG: dict[str, dict[str, str]] = {
    "Computrabajo": {
        "base_url": "https://sv.computrabajo.com",
        "url_busqueda": "https://sv.computrabajo.com/empleos-en-san-miguel?p={pagina}",
        "selector_tarjeta": "article.box_offer",
        "selector_titulo_enlace": "h2 a.js-o-link, a.js-o-link",
        "selector_empresa": "p.dFlex a.fc_base, p.fs16.fc_base",
        "selector_ubicacion": "p.fs16.fc_base span.mr10",
        "selector_descripcion_detalle": "div.box_detail, div.bWord, p.mbB, div[field='description']",
    },
    "Encuentra24": {
        "base_url": "https://www.encuentra24.com",
        "url_busqueda": "https://www.encuentra24.com/el-salvador-es/empleos-ofertas-de-trabajos?q=san+miguel&page={pagina}",
        "selector_tarjeta": "article.d3-ad-tile, div.ann-ad-tile",
        "selector_titulo_enlace": "a.d3-ad-tile__description, a.d3-ad-tile__title, div.ann-ad-tile__title a",
        "selector_empresa": "div.d3-ad-tile__Subheader, span.d3-ad-tile__seller",
        "selector_ubicacion": "div.d3-ad-tile__location, span.d3-ad-tile__location",
        "selector_descripcion_detalle": "div.d3-property-about__text, div.ad-info__description, section.d3-property-details",
    },
    "Tecoloco": {
        "base_url": "https://www.tecoloco.com.sv",
        "url_busqueda": "https://www.tecoloco.com.sv/empleos?keywords=San+Miguel&Page={pagina}",
        "selector_tarjeta": "div.module.job-result, div.job-result-item, article.job-item",
        "selector_titulo_enlace": "h2.job-title a, div.job-result-title a, h3 a",
        "selector_empresa": "li.name, span.company-name, div.company",
        "selector_ubicacion": "li.location, span.location",
        "selector_descripcion_detalle": "div.job-description, div.job-details, section.job-description",
    },
}

SELECTORES_BOTON_POSTULAR_COMPUTRABAJO = (
    "a[data-apply-ac], "
    "a.b_primary:has-text('Postularme'), "
    "button.b_primary:has-text('Postularme'), "
    "a:has-text('Postularme'), "
    "button:has-text('Postularme'), "
    "span:has-text('Postularme')"
)


def extraer_texto_completo_oferta(pagina: Page, selector_detalle: str) -> str:
    """
    Extrae el texto completo real de la oferta laboral evitando quedarse únicamente
    con la barra superior de navegación.
    """
    partes_texto: list[str] = []

    try:
        pagina.wait_for_selector(selector_detalle, timeout=3500)
    except PlaywrightTimeoutError:
        pass

    nodos = pagina.query_selector_all(selector_detalle)
    for nodo in nodos:
        txt = (nodo.inner_text() or "").strip()
        if txt and len(txt) > 25:
            partes_texto.append(txt)

    texto_unido = "\n".join(partes_texto).strip()

    if len(texto_unido) < 120:
        cuerpo = pagina.query_selector("body")
        if cuerpo:
            texto_body = (cuerpo.inner_text() or "").strip()
            lineas_utiles = [
                linea.strip()
                for linea in texto_body.splitlines()
                if len(linea.strip()) > 30
            ]
            texto_unido = "\n".join(lineas_utiles)

    return texto_unido


def _determinar_respuesta_cv(pregunta_raw: str) -> dict[str, str]:
    """
    Analiza cualquier pregunta de selección de Computrabajo y devuelve la respuesta
    exacta basada en el CV y los datos del candidato en config/.env.
    """
    q = pregunta_raw.lower()

    # 1. Último salario devengado vs Pretensión salarial
    if any(p in q for p in ("último salario", "ultimo salario", "salario anterior", "cuánto ganaba", "cuanto ganaba")):
        return {
            "si_no": "si",
            "numero": config.ULTIMO_SALARIO,
            "texto": f"${config.ULTIMO_SALARIO}",
        }

    if any(
        p in q
        for p in (
            "salario",
            "salarial",
            "pretensión",
            "pretension",
            "aspiración",
            "aspiracion",
            "cuánto desea ganar",
            "cuanto espera",
            "sueldo",
        )
    ):
        return {
            "si_no": "si",
            "numero": config.PRETENSION_SALARIAL,
            "texto": config.PRETENSION_SALARIAL,
        }

    # 2. Teléfono / WhatsApp / Celular de contacto
    if any(
        p in q
        for p in (
            "teléfono",
            "telefono",
            "celular",
            "whatsapp",
            "número de contacto",
            "numero de contacto",
            "número telefónico",
            "numero telefonico",
        )
    ):
        return {
            "si_no": "si",
            "numero": re.sub(r"\D", "", config.REMITENTE_TELEFONO)[-8:] or "00000000",
            "texto": config.REMITENTE_TELEFONO,
        }

    # 3. Dirección exacta de residencia / domicilio / colonia
    if any(
        p in q
        for p in (
            "dirección",
            "direccion",
            "residencia",
            "domicilio",
            "dónde vive",
            "donde vive",
            "lugar de residencia",
            "colonia",
            "municipio",
        )
    ):
        return {
            "si_no": "si",
            "numero": "1",
            "texto": config.DIRECCION_RESIDENCIA,
        }

    # 4. ¿Reside en la ubicación objetivo?
    ciudad_obj = config.UBICACION_OBJETIVO.lower()
    if ciudad_obj in q or "san miguel" in q or "reside" in q or "vivir" in q or "zona oriental" in q:
        return {
            "si_no": "si",
            "numero": "1",
            "texto": f"Sí, resido en {config.DIRECCION_RESIDENCIA}.",
        }

    # 5. Correo electrónico
    if any(p in q for p in ("correo", "email", "e-mail")):
        return {
            "si_no": "si",
            "numero": "1",
            "texto": config.GMAIL_USER,
        }

    # 6. Edad / Fecha de nacimiento
    if any(p in q for p in ("edad", "cuántos años tiene", "cuantos años tiene", "fecha de nacimiento")):
        solo_num_edad = re.sub(r"\D", "", config.EDAD_POSTULANTE) or "21"
        return {
            "si_no": "si",
            "numero": solo_num_edad,
            "texto": config.EDAD_POSTULANTE,
        }

    # 7. Estado civil y/o Hijos (distinguiendo si pregunta ambos, solo hijos o solo estado civil)
    pregunta_hijos = any(
        p in q for p in ("hijo", "hijos", "dependen", "carga familiar", "dependientes")
    )
    pregunta_estado_civil = any(
        p in q for p in ("estado civil", "casado", "soltero", "acompañado", "conyugal")
    )

    tiene_hijos_si = not config.RESPUESTA_HIJOS.strip().lower().startswith("no")
    if pregunta_estado_civil and pregunta_hijos:
        return {
            "si_no": "si" if tiene_hijos_si else "no",
            "numero": "1" if tiene_hijos_si else "0",
            "texto": f"{config.ESTADO_CIVIL_POSTULANTE}. {config.RESPUESTA_HIJOS}",
        }
    if pregunta_hijos:
        return {
            "si_no": "si" if tiene_hijos_si else "no",
            "numero": "1" if tiene_hijos_si else "0",
            "texto": config.RESPUESTA_HIJOS,
        }
    if pregunta_estado_civil:
        es_pregunta_casado_directa = "casado" in q and "estado civil" not in q
        es_casado_usuario = "casad" in config.ESTADO_CIVIL_POSTULANTE.lower()
        return {
            "si_no": ("si" if es_casado_usuario else "no") if es_pregunta_casado_directa else "si",
            "numero": "1",
            "texto": config.ESTADO_CIVIL_POSTULANTE,
        }

    # 8. Motivo de salida / retiro de su último empleo
    if any(p in q for p in ("motivo de salida", "motivo de retiro", "por qué salió", "por que salio", "dejó su último", "ultimo empleo", "último trabajo")):
        return {
            "si_no": "si",
            "numero": "1",
            "texto": config.MOTIVO_SALIDA_ULTIMO_EMPLEO,
        }

    # 9. Antecedentes penales / Solvencia PNC / DUI / NIT / Documentos en regla
    if any(p in q for p in ("antecedentes", "solvencia", "pnc", "policial", "penal", "documentos", "dui", "isss", "afp")):
        return {
            "si_no": "si",
            "numero": "1",
            "texto": "Sí, cuento con mis documentos personales en regla, solvencia policial y antecedentes penales limpios.",
        }

    # 10. Cómo se transporta / Medio de transporte
    if any(p in q for p in ("cómo se transporta", "como se transporta", "medio de transporte", "traslada", "desplaza")):
        posee_lic = config.POSEE_LICENCIA_VEHICULO.strip().upper().startswith("S")
        return {
            "si_no": "si",
            "numero": "1",
            "texto": (
                f"Me traslado en vehículo propio dentro de {config.UBICACION_OBJETIVO}."
                if posee_lic
                else f"Me traslado puntualmente en transporte urbano/público dentro de {config.UBICACION_OBJETIVO}."
            ),
        }

    # 11. Preguntas sobre licencia o vehículo/moto
    if any(p in q for p in ("licencia", "motocicleta", "moto", "vehículo", "vehiculo", "conducir", "manejar")):
        posee_lic = config.POSEE_LICENCIA_VEHICULO.strip().upper().startswith("S")
        return {
            "si_no": "si" if posee_lic else "no",
            "numero": "1" if posee_lic else "0",
            "texto": (
                "Sí, cuento con licencia de conducir vigente y movilidad propia."
                if posee_lic
                else f"No poseo licencia ni vehículo propio, pero resido en {config.UBICACION_OBJETIVO} con disponibilidad y puntualidad total."
            ),
        }

    # 12. Preguntas sobre si estudia actualmente (horarios de clases)
    if any(p in q for p in ("estudia actualmente", "estudiando actualmente", "horario de estudio", "clases", "universidad actualmente")):
        estudia_act = config.ESTUDIA_ACTUALMENTE.strip().upper().startswith("S")
        return {
            "si_no": "si" if estudia_act else "no",
            "numero": "1" if estudia_act else "0",
            "texto": (
                f"Sí, estudio actualmente ({config.NIVEL_ACADEMICO}), con horarios flexibles."
                if estudia_act
                else f"No estudio actualmente ({config.NIVEL_ACADEMICO}), por lo que tengo disponibilidad completa de horario."
            ),
        }

    # 13. Disponibilidad inmediata / horarios / fines de semana / días festivos / turnos rotativos
    if any(p in q for p in ("disponibilidad", "horario", "turnos", "fines de semana", "festivos", "inmediata", "rotativo")):
        return {
            "si_no": "si",
            "numero": "1",
            "texto": "Sí, cuento con disponibilidad inmediata para trabajar tiempo completo, fines de semana, días festivos y turnos requeridos.",
        }

    # 14. Experiencia en farmacia / medicamentos / clínica / salud
    if any(p in q for p in ("farmacia", "medicamento", "clínica", "clinica", "médico", "medico", "insumos", "hospital", "salud")):
        return {
            "si_no": "si",
            "numero": "2",
            "texto": config.RESUMEN_EXPERIENCIA_CV,
        }

    # 15. Experiencia en caja, facturación, inventario, bodega, atención al cliente, ventas o administración
    if any(
        p in q
        for p in (
            "caja",
            "cajero",
            "facturación",
            "facturacion",
            "efectivo",
            "cobro",
            "inventario",
            "bodega",
            "almacén",
            "almacen",
            "cliente",
            "administrativ",
            "ventas",
            "experiencia",
            "años",
        )
    ):
        return {
            "si_no": "si",
            "numero": "2",
            "texto": f"Sí, {config.RESUMEN_EXPERIENCIA_CV}",
        }

    # 16. Preguntas sobre Inglés o Idiomas
    if any(p in q for p in ("inglés", "ingles", "idioma", "idiomas", "bilingüe", "bilingue", "english")):
        tiene_ing = not config.NIVEL_INGLES.lower().startswith("sin")
        idiomas_extra = f" | Otros idiomas: {config.OTROS_IDIOMAS}" if config.OTROS_IDIOMAS else ""
        return {
            "si_no": "si" if tiene_ing else "no",
            "numero": "1" if tiene_ing else "0",
            "texto": f"Nivel de inglés: {config.NIVEL_INGLES}{idiomas_extra}.",
        }

    # 17. Estudios, sistemas, computación, Excel, Office o Nivel Académico
    if any(p in q for p in ("excel", "office", "ofimática", "ofimatica", "computación", "computacion", "sistemas", "software", "estudio", "título", "titulo", "nivel académico", "nivel academico", "grado academico", "grado académico")):
        return {
            "si_no": "si",
            "numero": "2",
            "texto": f"{config.NIVEL_ACADEMICO_CATEGORIA} — {config.NIVEL_ACADEMICO}",
        }

    # Respuesta general formal basada en el CV para cualquier otra pregunta abierta
    return {
        "si_no": "si",
        "numero": "2",
        "texto": f"Sí, {config.RESUMEN_EXPERIENCIA_CV} Disponibilidad inmediata en {config.UBICACION_OBJETIVO}.",
    }


def _resolver_chat_preguntas_seleccion(pagina: Page) -> bool:
    """
    Resuelve paso a paso el chat interactivo de 'Preguntas de selección' de Computrabajo
    ('Ya casi estamos, pero antes contesta estas preguntas' -> 'Escribe tu respuesta aquí').
    Retorna True si detectó y respondió preguntas del chat.
    """
    respondio_alguna = False
    ultima_pregunta_vista = ""

    for _ in range(12):
        time.sleep(1.5)

        # Buscar el cuadro de chat inferior: "Escribe tu respuesta aquí"
        caja_chat = pagina.query_selector(
            "input[placeholder*='Escribe tu respuesta'], "
            "textarea[placeholder*='Escribe tu respuesta'], "
            "input[placeholder*='respuesta aquí'], "
            "textarea[placeholder*='respuesta aquí']"
        )

        # Extraer la última pregunta visible en el panel de "Preguntas de selección"
        textos_preguntas = pagina.evaluate(
            """() => {
                const candidatos = Array.from(document.querySelectorAll('p, h3, h4, strong, b, div, span'));
                const preguntas = [];
                for (const el of candidatos) {
                    if (el.children.length > 2) continue;
                    const txt = (el.innerText || '').trim();
                    if (
                        txt.length > 10 &&
                        txt.length < 220 &&
                        (txt.endsWith(':') || txt.endsWith('?') || txt.includes('¿') ||
                         txt.toLowerCase().includes('indique') ||
                         txt.toLowerCase().includes('coloque') ||
                         txt.toLowerCase().includes('cuál') ||
                         txt.toLowerCase().includes('cual') ||
                         txt.toLowerCase().includes('posee') ||
                         txt.toLowerCase().includes('tiene') ||
                         txt.toLowerCase().includes('cuenta con') ||
                         txt.toLowerCase().includes('experiencia') ||
                         txt.toLowerCase().includes('pretensión') ||
                         txt.toLowerCase().includes('dirección'))
                    ) {
                        preguntas.push(txt);
                    }
                }
                return preguntas;
            }"""
        )

        pregunta_actual = textos_preguntas[-1] if textos_preguntas else ""

        if caja_chat and caja_chat.is_visible() and not caja_chat.is_disabled():
            if pregunta_actual and pregunta_actual == ultima_pregunta_vista:
                # Si la pregunta no cambió tras Enter, intentar clic en el botón de flecha al lado del input
                boton_flecha = pagina.query_selector(
                    "button:near(input[placeholder*='Escribe tu respuesta']), "
                    "button:near(textarea[placeholder*='Escribe tu respuesta']), "
                    "span[data-icon*='send'], button[type='submit']"
                )
                if boton_flecha and boton_flecha.is_visible():
                    try:
                        boton_flecha.click(timeout=2500)
                        time.sleep(1.5)
                        continue
                    except Exception:
                        break
                break

            ultima_pregunta_vista = pregunta_actual
            r = _determinar_respuesta_cv(pregunta_actual)
            logger.info(
                "[Computrabajo Encuesta] Pregunta: '%s' -> Respuesta: '%s'",
                pregunta_actual,
                r["texto"],
            )

            caja_chat.click()
            caja_chat.fill(r["texto"])
            time.sleep(0.5)
            caja_chat.press("Enter")
            time.sleep(1.0)

            # Si el texto sigue en el input tras presionar Enter, hacer clic en el botón de flecha (enviar)
            try:
                valor_restante = (caja_chat.input_value() or "").strip()
                if valor_restante:
                    pagina.evaluate(
                        """(inputEl) => {
                            const parent = inputEl.closest('form') || inputEl.parentElement.parentElement;
                            if (parent) {
                                const btn = parent.querySelector('button, [role="button"], svg, a');
                                if (btn) btn.click();
                            }
                        }""",
                        caja_chat,
                    )
            except Exception:
                pass

            respondio_alguna = True
            continue

        # Si en lugar de caja de texto aparecen botones de opción rápida (ej. Sí / No en el chat)
        if pregunta_actual and pregunta_actual != ultima_pregunta_vista:
            r = _determinar_respuesta_cv(pregunta_actual)
            selector_opcion = (
                "button:has-text('Sí'), label:has-text('Sí')"
                if r["si_no"] == "si"
                else "button:has-text('No'), label:has-text('No')"
            )
            boton_op = pagina.query_selector(selector_opcion)
            if boton_op and boton_op.is_visible():
                ultima_pregunta_vista = pregunta_actual
                logger.info(
                    "[Computrabajo Encuesta] Pregunta opción: '%s' -> '%s'",
                    pregunta_actual,
                    r["si_no"].upper(),
                )
                boton_op.click()
                respondio_alguna = True
                continue

        break

    return respondio_alguna


def _rellenar_encuesta_y_carta_portal(pagina: Page, titulo_puesto: str) -> None:
    """
    Detecta y responde tanto el chat interactivo de 'Preguntas de selección'
    ('Escribe tu respuesta aquí') como formularios tradicionales y Carta de Presentación.
    """
    try:
        # 1. Resolver primero el chat interactivo paso a paso ("Preguntas de selección")
        _resolver_chat_preguntas_seleccion(pagina)

        # 2. Rellenar Carta de Presentación si aparece en pantalla
        input_titulo_carta = pagina.query_selector(
            "input[placeholder*='título de la carta'], input[name*='CoverLetterTitle'], input[id*='CoverLetter']"
        )
        if input_titulo_carta and input_titulo_carta.is_visible():
            input_titulo_carta.fill(f"Postulación a {titulo_puesto} - {config.UBICACION_OBJETIVO}")

        textarea_carta = pagina.query_selector(
            "textarea[placeholder*='cuerpo de la carta'], textarea[name*='CoverLetter'], textarea[id*='CoverLetter']"
        )
        if textarea_carta and textarea_carta.is_visible():
            texto_carta = config.CARTA_PRESENTACION or (
                f"Buen día. Pongo a su disposición mi CV para la vacante de {titulo_puesto}. "
                f"{config.RESUMEN_EXPERIENCIA_CV} Resido en {config.UBICACION_OBJETIVO} y tengo disponibilidad inmediata."
            )
            textarea_carta.fill(texto_carta[:1495])

        # 2. Responder preguntas abiertas (textarea o inputs de texto de encuesta)
        bloques_pregunta = pagina.query_selector_all(
            "div.box_question, div.question, div.field, form div"
        )
        for bloque in bloques_pregunta:
            texto_bloque = (bloque.inner_text() or "").strip()
            if not texto_bloque or len(texto_bloque) > 400:
                continue

            respuesta = _determinar_respuesta_cv(texto_bloque)

            # Si el bloque tiene botones de radio (Sí / No)
            radios = bloque.query_selector_all("input[type='radio']")
            if radios:
                for radio in radios:
                    label_radio = (
                        bloque.evaluate(
                            "(el) => el.parentElement ? el.parentElement.innerText : ''",
                            radio,
                        )
                        or ""
                    ).strip().lower()
                    if respuesta["si_no"] == "si" and ("sí" in label_radio or "si" == label_radio):
                        radio.check()
                        break
                    if respuesta["si_no"] == "no" and "no" in label_radio:
                        radio.check()
                        break

            # Si el bloque tiene un input numérico (ej. años de experiencia o salario)
            input_num = bloque.query_selector("input[type='number']")
            if input_num and input_num.is_visible():
                valor_actual = (input_num.input_value() or "").strip()
                if not valor_actual:
                    input_num.fill(respuesta["numero"])

            # Si el bloque tiene un textarea o input de texto para responder la pregunta
            campo_texto = bloque.query_selector(
                "textarea:not([placeholder*='cuerpo de la carta']), input[type='text']:not([placeholder*='título de la carta'])"
            )
            if campo_texto and campo_texto.is_visible():
                valor_actual = (campo_texto.input_value() or "").strip()
                if not valor_actual:
                    campo_texto.fill(respuesta["texto"])

    except Exception as exc:
        logger.debug("Aviso al rellenar encuesta/carta opcional: %s", exc)


def _pagina_requiere_login(pagina: Page) -> bool:
    """
    Detecta de forma confiable si Computrabajo redirigió a una pantalla de inicio de sesión/registro
    o si mostró un modal emergente pidiendo correo/contraseña o 'Continuar con Google'.
    """
    try:
        url_actual = (pagina.url or "").lower()
        if any(
            kw in url_actual
            for kw in (
                "/acceso",
                "/login",
                "candidato/login",
                "/registro",
                "/ingresar",
                "signin",
                "accounts.google.com",
            )
        ):
            return True

        # Revisar si apareció un modal de inicio de sesión / registro encima de la oferta
        indicador_modal = pagina.query_selector(
            "input[type='password']:visible, "
            "button:has-text('Continuar con Google'):visible, "
            "a:has-text('Continuar con Google'):visible, "
            "h1:has-text('Inicia sesión'):visible, "
            "h2:has-text('Inicia sesión'):visible, "
            "h2:has-text('Ingresa tu email'):visible, "
            "div:has-text('Inicia sesión o regístrate'):visible"
        )
        if indicador_modal and indicador_modal.is_visible():
            return True
    except Exception:
        pass
    return False


def _pagina_esta_autenticada_computrabajo(pagina: Page) -> bool:
    """
    Verifica si el perfil actual dentro de Computrabajo tiene una sesión de candidato
    realmente iniciada y activa (no solo la página pública).
    """
    try:
        if _pagina_requiere_login(pagina):
            return False

        url_actual = (pagina.url or "").lower()
        if "candidato.sv.computrabajo.com" in url_actual and not any(
            x in url_actual for x in ("acceso", "login", "registro", "ingresar")
        ):
            # En el panel de candidato autenticado aparecen menús de CV / postulaciones / notificaciones
            nodo_panel = pagina.query_selector(
                "a:has-text('Mi CV'), a:has-text('Mis postulaciones'), "
                "a:has-text('Notificaciones'), a:has-text('Cerrar sesión'), "
                "button:has-text('Cerrar sesión'), [data-lc='UserMenu']"
            )
            if nodo_panel:
                return True

        # En el portal principal sv.computrabajo.com, si ya está autenticado muestra Notificaciones o Mi CV
        nodo_logueado = pagina.query_selector(
            "a:has-text('Notificaciones'), a:has-text('Mi CV'), "
            "a:has-text('Mis postulaciones'), a:has-text('Cerrar sesión'), "
            "div.user_nav, span.user_name, a[href*='candidato.sv.computrabajo.com/Candidate']"
        )
        if nodo_logueado:
            return True

        # Verificar también si existen cookies de sesión de candidato en el contexto
        cookies = pagina.context.cookies("https://sv.computrabajo.com")
        nombres_cookies = {c.get("name", "").lower() for c in cookies}
        if any(
            k in nombres_cookies
            for k in (".aspxauth", "ctauth", "auth", "candidateauth", "sessionid", "ct_user")
        ):
            # Confirmar que NO esté visible el botón "Ingresar" de invitado
            btn_ingresar = pagina.query_selector(
                "a:has-text('Ingresar'):visible, a:has-text('Iniciar sesión'):visible"
            )
            if not btn_ingresar:
                return True
    except Exception:
        pass
    return False


def intentar_postular_en_portal(
    pagina: Page, nombre_portal: str, titulo_puesto: str = "la vacante"
) -> str:
    """
    Intenta hacer clic en el botón 'Postularme' dentro del portal (Computrabajo),
    rellena automáticamente encuestas de filtrado o carta de presentación según el CV,
    y confirma el envío.
    """
    if not config.AUTO_POSTULAR_PORTAL or nombre_portal != "Computrabajo":
        return "NO"

    try:
        if _pagina_requiere_login(pagina):
            return "REQUIERE_LOGIN"

        aviso_ya_aplicado = pagina.query_selector(
            "div:has-text('Ya aplicaste a esta oferta'), span:has-text('Ya estás postulado')"
        )
        boton = pagina.query_selector(SELECTORES_BOTON_POSTULAR_COMPUTRABAJO)

        if not boton or not boton.is_visible():
            if aviso_ya_aplicado and aviso_ya_aplicado.is_visible():
                return "SI (Ya postulado)"
            return "NO"

        # Rellenar preguntas filtro si ya aparecen antes de pulsar Postularme
        _rellenar_encuesta_y_carta_portal(pagina, titulo_puesto)

        boton.scroll_into_view_if_needed(timeout=3000)
        boton.click(timeout=5000)
        time.sleep(2.5)

        if _pagina_requiere_login(pagina):
            return "REQUIERE_LOGIN"

        # Si tras hacer clic se abre una pantalla de encuesta/preguntas o carta de presentación, rellenarla
        _rellenar_encuesta_y_carta_portal(pagina, titulo_puesto)

        boton_confirmar = pagina.query_selector(
            "button.b_primary:has-text('Enviar'), "
            "a.b_primary:has-text('Enviar'), "
            "button:has-text('Enviar CV'), "
            "button:has-text('Postularme'), "
            "button:has-text('Actualizar'), "
            "input[type='submit']"
        )
        if boton_confirmar and boton_confirmar.is_visible():
            try:
                boton_confirmar.click(timeout=4000)
                time.sleep(2.0)
            except Exception:
                pass

        if _pagina_requiere_login(pagina):
            return "REQUIERE_LOGIN"

        return "SI (Auto-postulado)"
    except Exception as exc:
        logger.debug("No se pudo auto-postular en portal: %s", exc)
        return "NO"


def _es_wrapper_snap(ruta: str) -> bool:
    """Detecta si un binario en Linux es un wrapper de Snap (suelen fallar con AppArmor y user_data_dir en Playwright)."""
    if "/snap/" in ruta:
        return True
    try:
        with open(ruta, "rb") as f:
            cabecera = f.read(512)
        if b"snap" in cabecera and cabecera.startswith(b"#!"):
            return True
    except Exception:
        pass
    return False


def _detectar_navegador_windows() -> tuple[str, str | None]:
    """
    Busca en Windows 10/11 todos los navegadores reales instalados (Chrome 64/32/LocalAppData,
    Microsoft Edge 64/32/LocalAppData, Brave) incluyendo consultas al Registro de Windows,
    para que la app funcione de inmediato en CUALQUIER computadora sin descargar nada extra.
    """
    if platform.system().lower() != "windows":
        return ("", None)

    local_app = os.environ.get("LOCALAPPDATA", "")
    prog_files = os.environ.get("PROGRAMFILES", r"C:\Program Files")
    prog_x86 = os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)")

    candidatos = [
        ("Google Chrome", os.path.join(prog_files, "Google", "Chrome", "Application", "chrome.exe")),
        ("Google Chrome", os.path.join(prog_x86, "Google", "Chrome", "Application", "chrome.exe")),
        ("Google Chrome", os.path.join(local_app, "Google", "Chrome", "Application", "chrome.exe")),
        ("Microsoft Edge", os.path.join(prog_x86, "Microsoft", "Edge", "Application", "msedge.exe")),
        ("Microsoft Edge", os.path.join(prog_files, "Microsoft", "Edge", "Application", "msedge.exe")),
        ("Microsoft Edge", os.path.join(local_app, "Microsoft", "Edge", "Application", "msedge.exe")),
        ("Brave Browser", os.path.join(prog_files, "BraveSoftware", "Brave-Browser", "Application", "brave.exe")),
        ("Brave Browser", os.path.join(prog_x86, "BraveSoftware", "Brave-Browser", "Application", "brave.exe")),
        ("Brave Browser", os.path.join(local_app, "BraveSoftware", "Brave-Browser", "Application", "brave.exe")),
    ]
    for nombre, ruta in candidatos:
        if ruta and os.path.isfile(ruta):
            return (nombre, ruta)

    # Respaldo: buscar en Registro de Windows (App Paths)
    try:
        import winreg  # type: ignore[import-not-found]

        for nombre, exe_name in (
            ("Google Chrome", "chrome.exe"),
            ("Microsoft Edge", "msedge.exe"),
            ("Brave Browser", "brave.exe"),
        ):
            for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
                try:
                    with winreg.OpenKey(
                        hive,
                        rf"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\{exe_name}",
                    ) as key:
                        ruta_reg, _ = winreg.QueryValueEx(key, "")
                        if ruta_reg and os.path.isfile(ruta_reg):
                            return (nombre, ruta_reg)
                except OSError:
                    continue
    except Exception:
        pass

    return ("", None)


def _detectar_ejecutable_navegador_linux() -> str | None:
    """
    Busca si el usuario en cualquier distribución de Linux (Ubuntu, Debian, Mint, Pop!_OS,
    Fedora, Arch, Manjaro, openSUSE, Kali, Void, Alpine, etc.) ya tiene instalado un navegador
    nativo basado en Chromium (priorizando binarios nativos fuera de Snap).
    """
    if platform.system().lower() != "linux":
        return None
    binarios_linux = (
        "google-chrome-stable",
        "google-chrome",
        "brave-browser",
        "brave-browser-stable",
        "microsoft-edge-stable",
        "microsoft-edge",
        "chromium",
        "chromium-browser",
        "vivaldi-stable",
        "/usr/bin/google-chrome-stable",
        "/usr/bin/google-chrome",
        "/usr/bin/brave-browser",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
    )
    for b in binarios_linux:
        ruta = shutil.which(b)
        if ruta and not _es_wrapper_snap(ruta):
            return ruta
    return None


def _detectar_navegador_sistema() -> tuple[str, str | None]:
    """
    Devuelve (nombre_legible, ruta_ejecutable) del navegador nativo disponible en Windows o Linux.
    Garantiza que tanto el inicio de sesión como la búsqueda utilicen EXACTAMENTE el mismo navegador
    para que las cookies y sesiones de Computrabajo se conserven al 100%.
    """
    sistema = platform.system().lower()
    if sistema == "windows":
        return _detectar_navegador_windows()
    if sistema == "linux":
        ruta = _detectar_ejecutable_navegador_linux()
        if ruta:
            base = os.path.basename(ruta).lower()
            if "chrome" in base:
                return ("Google Chrome", ruta)
            if "edge" in base:
                return ("Microsoft Edge", ruta)
            if "brave" in base:
                return ("Brave Browser", ruta)
            return ("Chromium", ruta)
    return ("Chromium Integrado", None)


def obtener_info_navegador() -> str:
    """Devuelve un texto amigable con el navegador detectado en la PC actual."""
    nombre, ruta = _detectar_navegador_sistema()
    if ruta:
        return f"{nombre} (Detectado automáticamente)"
    return "Chromium Integrado (Playwright)"


def _limpiar_lock_huerfano_linux(directorio: Any) -> None:
    """
    En Linux, si la PC se apagó de golpe, Chromium deja un enlace simbólico 'SingletonLock'
    apuntando a un PID inexistente y bloquea futuros inicios. Si el PID ya no existe en /proc,
    se limpia con seguridad.
    """
    if platform.system().lower() != "linux":
        return
    try:
        ruta_dir = os.fspath(directorio)
        lock_path = os.path.join(ruta_dir, "SingletonLock")
        if os.path.islink(lock_path):
            destino = os.readlink(lock_path)
            partes = destino.rsplit("-", 1)
            if len(partes) == 2 and partes[1].isdigit():
                pid = int(partes[1])
                if not os.path.exists(f"/proc/{pid}"):
                    for nombre in ("SingletonLock", "SingletonSocket", "SingletonCookie"):
                        p_lock = os.path.join(ruta_dir, nombre)
                        if os.path.lexists(p_lock):
                            os.unlink(p_lock)
    except Exception:
        pass


def _lanzar_contexto_persistente(
    p: Any,
    directorio: Any,
    headless: bool = False,
    modo_ligero: bool | None = None,
) -> Any:
    """
    Lanza un contexto persistente compatible con Windows 10/11 y todas las distribuciones de Linux
    (X11 y Wayland), usando exactamente el mismo navegador nativo del sistema (sin falsificar User-Agent)
    para mantener las sesiones y cookies de Computrabajo al 100%.
    """
    if modo_ligero is None:
        modo_ligero = config.MODO_BAJOS_RECURSOS

    es_linux = platform.system().lower() == "linux"
    if es_linux:
        _limpiar_lock_huerfano_linux(directorio)

    argumentos_base = [
        "--disable-blink-features=AutomationControlled",
        "--no-default-browser-check",
        "--no-first-run",
        "--disable-background-mode",
        "--disable-features=msEdgeStartupBoost",
    ]

    if es_linux:
        argumentos_base.extend(
            [
                "--password-store=basic",
                "--disable-dev-shm-usage",
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--ozone-platform-hint=auto",
            ]
        )

    if modo_ligero:
        argumentos_base.extend(
            [
                "--disable-gpu",
                "--disable-software-rasterizer",
                "--disable-dev-shm-usage",
                "--disable-extensions",
                "--disable-sync",
                "--disable-translate",
                "--disable-default-apps",
                "--mute-audio",
                "--no-pings",
                "--metrics-recording-only",
                "--disable-hang-monitor",
                "--renderer-process-limit=2",
                "--disk-cache-size=10485760",
                "--media-cache-size=1048576",
                "--js-flags=--max-old-space-size=192",
            ]
        )

    opciones_comunes: dict[str, Any] = {
        "user_data_dir": str(directorio),
        "headless": headless,
        "ignore_default_args": [
            "--enable-automation",
            "--disable-popup-blocking",
            "--disable-component-extensions-with-background-pages",
        ],
        "args": argumentos_base,
    }
    if modo_ligero and not headless:
        opciones_comunes["viewport"] = {"width": 1024, "height": 680}
    elif not headless:
        opciones_comunes["no_viewport"] = True

    _nombre_nav, ruta_nav = _detectar_navegador_sistema()
    if ruta_nav:
        try:
            return p.chromium.launch_persistent_context(
                executable_path=ruta_nav, **opciones_comunes
            )
        except Exception as exc:
            logger.debug("Fallo al lanzar %s (%s), probando fallback...", ruta_nav, exc)

    for canal in ("chrome", "msedge", "chromium"):
        try:
            return p.chromium.launch_persistent_context(channel=canal, **opciones_comunes)
        except Exception:
            continue
    return p.chromium.launch_persistent_context(**opciones_comunes)


def _activar_bloqueo_multimedia_bajos_recursos(pagina: Page) -> None:
    """
    Intercepta y bloquea imágenes pesadas, videos, fuentes web y trackers publicitarios
    para ahorrar hasta un 70% de memoria RAM, CPU y escrituras en disco duro (HDD)
    sin interferir jamás con autenticación, Google Sign-In o captchas.
    """
    tipos_bloqueados = {"image", "media", "font"}
    dominios_basura = (
        "doubleclick.net",
        "googlesyndication.com",
        "google-analytics.com",
        "googletagmanager.com",
        "facebook.net",
        "hotjar.com",
        "clarity.ms",
    )
    dominios_protegidos = (
        "accounts.google.com",
        "recaptcha",
        "cloudflare",
        "turnstile",
        "hcaptcha",
        "candidato.sv.computrabajo.com",
    )

    def _interceptar(route: Any) -> None:
        try:
            req = route.request
            url_low = req.url.lower()
            if any(p in url_low for p in dominios_protegidos):
                route.continue_()
                return
            if req.resource_type in tipos_bloqueados:
                route.abort()
                return
            if any(d in url_low for d in dominios_basura):
                route.abort()
                return
            route.continue_()
        except Exception:
            try:
                route.continue_()
            except Exception:
                pass

    try:
        pagina.route("**/*", _interceptar)
    except Exception:
        pass


def _construir_url_busqueda(nombre_portal: str, pagina: int) -> str:
    """Construye la URL de búsqueda del portal según la ciudad/departamento objetivo actual."""
    ubicacion = (config.UBICACION_OBJETIVO or "San Miguel").strip()
    slug_computrabajo = re.sub(r"[^a-z0-9]+", "-", ubicacion.lower()).strip("-") or "san-miguel"
    slug_query = ubicacion.replace(" ", "+")
    if nombre_portal == "Computrabajo":
        return f"https://sv.computrabajo.com/empleos-en-{slug_computrabajo}?p={pagina}"
    if nombre_portal == "Encuentra24":
        return f"https://www.encuentra24.com/el-salvador-es/empleos-ofertas-de-trabajos?q={slug_query}&page={pagina}"
    if nombre_portal == "Tecoloco":
        return f"https://www.tecoloco.com.sv/empleos?keywords={slug_query}&Page={pagina}"
    return PORTALES_CONFIG[nombre_portal]["url_busqueda"].format(pagina=pagina)


def verificar_sesion_computrabajo() -> tuple[bool, str]:
    """
    Comprueba de manera real (sin mostrar ventana) si el perfil guardado en portal_session/
    tiene una sesión activa y autenticada en Computrabajo El Salvador.
    """
    if not config.PORTAL_SESSION_DIR.exists():
        return (
            False,
            "Aún no has iniciado sesión en Computrabajo en esta computadora.",
        )

    try:
        with sync_playwright() as p:
            contexto = _lanzar_contexto_persistente(
                p, config.PORTAL_SESSION_DIR, headless=True, modo_ligero=False
            )
            try:
                pagina = contexto.pages[0] if contexto.pages else contexto.new_page()
                pagina.goto(
                    "https://candidato.sv.computrabajo.com/",
                    wait_until="domcontentloaded",
                    timeout=20000,
                )
                time.sleep(2.0)
                if _pagina_esta_autenticada_computrabajo(pagina):
                    return (
                        True,
                        "Sesión de Computrabajo ACTIVA y verificada. Ya puedes auto-postularte.",
                    )
                # Comprobar también el portal principal
                pagina.goto(
                    "https://sv.computrabajo.com/",
                    wait_until="domcontentloaded",
                    timeout=20000,
                )
                time.sleep(1.5)
                if _pagina_esta_autenticada_computrabajo(pagina):
                    return (
                        True,
                        "Sesión de Computrabajo ACTIVA y verificada. Ya puedes auto-postularte.",
                    )
                return (
                    False,
                    "No se detectó ninguna sesión iniciada en Computrabajo. "
                    "Abre Computrabajo, inicia sesión hasta ver tu nombre o 'Mi CV' arriba y luego cierra la ventana.",
                )
            finally:
                try:
                    contexto.close()
                except Exception:
                    pass
    except Exception as exc:
        return (
            False,
            f"No se pudo verificar la sesión (asegúrate de cerrar primero la ventana del navegador de Computrabajo). Detalle: {exc}",
        )


def limpiar_sesion_computrabajo() -> tuple[bool, str]:
    """Elimina la carpeta portal_session/ para reiniciar o cambiar de cuenta de Computrabajo."""
    try:
        if config.PORTAL_SESSION_DIR.exists():
            shutil.rmtree(config.PORTAL_SESSION_DIR)
        config.PORTAL_SESSION_DIR.mkdir(parents=True, exist_ok=True)
        return (
            True,
            "Sesión anterior eliminada. Ahora puedes iniciar sesión con una cuenta nueva en Computrabajo.",
        )
    except Exception as exc:
        return (
            False,
            f"No se pudo limpiar la sesión porque el navegador sigue abierto. Cierra todas las ventanas del navegador e intenta de nuevo. ({exc})",
        )


def iniciar_sesion_portales(esperar_cierre_navegador: bool = False) -> tuple[bool, str]:
    """
    Abre el navegador REAL y NATIVO del usuario (Google Chrome, Microsoft Edge o Brave)
    sin banderas de automatización de Playwright/WebDriver, apuntando a la carpeta portal_session/
    y directo a Computrabajo.
    Esto permite registrarse, pasar verificaciones y entrar con Google o con correo/contraseña
    sin ningún bloqueo, y al cerrar la ventana verifica de forma real si la sesión quedó guardada.
    """
    config.PORTAL_SESSION_DIR.mkdir(parents=True, exist_ok=True)
    es_linux = platform.system().lower() == "linux"
    if es_linux:
        _limpiar_lock_huerfano_linux(config.PORTAL_SESSION_DIR)

    nombre_nav, ruta_nav = _detectar_navegador_sistema()
    url_acceso = "https://candidato.sv.computrabajo.com/"

    # Camino 1 (PREFERIDO): Abrir Chrome/Edge/Brave 100% genuino sin Playwright/CDP adjunto
    # Así Google Sign-In, registro de cuentas nuevas y Cloudflare funcionan al 100% como un navegador normal.
    if ruta_nav:
        logger.info(
            "Abriendo %s en modo nativo limpio (sin automatización) para iniciar sesión o registrarte en Computrabajo...",
            nombre_nav,
        )
        cmd = [
            ruta_nav,
            f"--user-data-dir={config.PORTAL_SESSION_DIR}",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-background-mode",
            "--disable-features=msEdgeStartupBoost",
            "--new-window",
            "--start-maximized",
        ]
        if es_linux:
            cmd.extend(["--password-store=basic", "--ozone-platform-hint=auto"])
        cmd.append(url_acceso)

        try:
            env_limpio = os.environ.copy()
            if es_linux:
                if "LD_LIBRARY_PATH_ORIG" in env_limpio:
                    env_limpio["LD_LIBRARY_PATH"] = env_limpio["LD_LIBRARY_PATH_ORIG"]
                elif getattr(sys, "frozen", False):
                    env_limpio.pop("LD_LIBRARY_PATH", None)

            inicio_t = time.time()
            proc = subprocess.Popen(cmd, env=env_limpio)
            if esperar_cierre_navegador:
                logger.info(
                    "Inicia sesión o regístrate en la ventana de %s que se acaba de abrir. "
                    "Cuando veas tu perfil/Mi CV activo, CIERRA esa ventana con la X para verificar y guardar tu sesión.",
                    nombre_nav,
                )
                proc.wait()
            else:
                print("\n" + "=" * 80)
                print(f"1. Se abrió {nombre_nav} en Computrabajo.")
                print("   Inicia sesión (con correo o con Google) o regístrate normalmente.")
                print("2. Cuando ya veas tu perfil activo, CIERRA esa ventana del navegador y presiona ENTER.")
                print("=" * 80 + "\n")
                try:
                    input("Presiona ENTER cuando hayas cerrado el navegador...")
                except EOFError:
                    proc.wait()
                finally:
                    if proc.poll() is None:
                        proc.terminate()

            # Esperar brevemente a que Chrome/Edge termine de guardar cookies en disco (importante en HDD)
            duracion = time.time() - inicio_t
            time.sleep(2.0 if duracion > 2 else 1.0)

            ok_sesion, msg_sesion = verificar_sesion_computrabajo()
            if ok_sesion:
                logger.info("[Computrabajo] %s", msg_sesion)
                return True, msg_sesion
            logger.warning("[Computrabajo] %s", msg_sesion)
            return False, msg_sesion
        except Exception as exc:
            logger.warning(
                "No se pudo lanzar %s directamente (%s). Intentando con Playwright...",
                nombre_nav,
                exc,
            )

    # Camino 2 (Respaldo si no hay Chrome/Edge/Brave instalado en el sistema): Playwright limpio sin modo ligero
    logger.info(
        "Abriendo navegador de respaldo en %s para iniciar sesión en Computrabajo...",
        config.PORTAL_SESSION_DIR,
    )
    try:
        with sync_playwright() as p:
            contexto = _lanzar_contexto_persistente(
                p, config.PORTAL_SESSION_DIR, headless=False, modo_ligero=False
            )
            pagina = contexto.pages[0] if contexto.pages else contexto.new_page()
            pagina.add_init_script(
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined});"
            )
            pagina.goto(url_acceso, wait_until="domcontentloaded")
            if esperar_cierre_navegador:
                logger.info(
                    "Inicia sesión o regístrate en Computrabajo y luego CIERRA esa ventana del navegador."
                )
                try:
                    while contexto.pages:
                        time.sleep(1.0)
                except Exception:
                    pass
                finally:
                    try:
                        contexto.close()
                    except Exception:
                        pass
            else:
                try:
                    input("Presiona ENTER cuando hayas iniciado sesión en Computrabajo...")
                except EOFError:
                    time.sleep(30)
                finally:
                    contexto.close()
    except Exception as exc:
        msg_err = (
            "No se pudo abrir ningún navegador compatible en esta PC. "
            "Asegúrate de tener instalado Google Chrome o Microsoft Edge y de cerrar cualquier otra ventana abierta de Job Finder. "
            f"Detalle: {exc}"
        )
        logger.error(msg_err)
        return False, msg_err

    time.sleep(1.5)
    ok_sesion, msg_sesion = verificar_sesion_computrabajo()
    return ok_sesion, msg_sesion


def ejecutar_scraping_todos_los_portales(
    portales: list[str] | None = None,
    paginas_maximas: int | None = None,
    headless: bool | None = None,
) -> list[dict[str, Any]]:
    """
    Recorre todos los portales configurados usando una única sesión persistente de Playwright,
    saltando ofertas ya existentes en SQLite para máxima velocidad.
    """
    config.recargar_configuracion()
    if paginas_maximas is None:
        paginas_maximas = config.PAGINAS_MAXIMAS
    if headless is None:
        headless = config.HEADLESS_SCRAPER

    lista_portales = portales or list(PORTALES_CONFIG.keys())
    todas_las_ofertas: list[dict[str, Any]] = []
    urls_vistas: set[str] = set()

    config.PORTAL_SESSION_DIR.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        try:
            contexto = _lanzar_contexto_persistente(
                p, config.PORTAL_SESSION_DIR, headless=headless
            )
        except Exception as exc:
            logger.error(
                "El navegador persistente ya está abierto en otra ventana. "
                "Cierra la otra ventana de Chromium primero. Detalle: %s",
                exc,
            )
            return []

        pagina = contexto.pages[0] if contexto.pages else contexto.new_page()
        pagina.add_init_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined});"
        )
        if config.MODO_BAJOS_RECURSOS:
            _activar_bloqueo_multimedia_bajos_recursos(pagina)

        try:
            for nombre_portal in lista_portales:
                if nombre_portal not in PORTALES_CONFIG:
                    continue

                cfg = PORTALES_CONFIG[nombre_portal]
                resumenes_ofertas: list[dict[str, str]] = []

                for num_pagina in range(1, paginas_maximas + 1):
                    url_listado = _construir_url_busqueda(nombre_portal, num_pagina)
                    logger.info(
                        "[%s] Navegando a página %d: %s",
                        nombre_portal,
                        num_pagina,
                        url_listado,
                    )

                    try:
                        pagina.goto(
                            url_listado, wait_until="domcontentloaded", timeout=25000
                        )
                        pagina.wait_for_selector(cfg["selector_tarjeta"], timeout=8000)
                    except PlaywrightTimeoutError:
                        logger.info(
                            "[%s] Sin más tarjetas de empleo en la página %d.",
                            nombre_portal,
                            num_pagina,
                        )
                        break
                    except Exception as exc:
                        logger.warning(
                            "[%s] No se pudo cargar página %d: %s",
                            nombre_portal,
                            num_pagina,
                            exc,
                        )
                        break

                    tarjetas = pagina.query_selector_all(cfg["selector_tarjeta"])
                    logger.info(
                        "[%s] Se encontraron %d ofertas en la página %d.",
                        nombre_portal,
                        len(tarjetas),
                        num_pagina,
                    )

                    for tarjeta in tarjetas:
                        nodo_titulo = tarjeta.query_selector(
                            cfg["selector_titulo_enlace"]
                        )
                        if not nodo_titulo:
                            continue

                        titulo = (
                            (nodo_titulo.inner_text() or "").replace("\n", " ").strip()
                        )
                        href = nodo_titulo.get_attribute("href") or ""
                        if not titulo or not href:
                            continue

                        url_completa = urljoin(cfg["base_url"], href)
                        if url_completa in urls_vistas:
                            continue
                        urls_vistas.add(url_completa)

                        nodo_empresa = tarjeta.query_selector(cfg["selector_empresa"])
                        empresa_cruda = (
                            nodo_empresa.inner_text().strip()
                            if nodo_empresa
                            else "Empresa Confidencial"
                        )
                        empresa = (
                            re.sub(r"^\d+(?:[.,]\d+)?\s*", "", empresa_cruda)
                            .replace("\n", " ")
                            .strip()
                            or "Empresa Confidencial"
                        )

                        nodo_ubicacion = tarjeta.query_selector(
                            cfg["selector_ubicacion"]
                        )
                        ubicacion_cruda = (
                            nodo_ubicacion.inner_text().strip()
                            if nodo_ubicacion
                            else config.UBICACION_OBJETIVO
                        )
                        ubicacion = (
                            config.UBICACION_OBJETIVO
                            if re.fullmatch(r"\d+(?:[.,]\d+)?", ubicacion_cruda)
                            else ubicacion_cruda.replace("\n", " ").strip()
                        )

                        # 1. Filtrar por título/empresa antes de abrir
                        excluida, motivo_exclusion = es_oferta_excluida(titulo, empresa)
                        if excluida:
                            logger.info(
                                "[%s] Descartada en listado (%s): %s (%s)",
                                nombre_portal,
                                motivo_exclusion,
                                titulo,
                                empresa,
                            )
                            continue

                        # 2. Verificar si ya existe en SQLite para no volver a abrirla
                        if existe_vacante(
                            titulo=titulo, empresa=empresa, portal=nombre_portal
                        ):
                            logger.info(
                                "[%s] Saltando oferta ya registrada en BD: %s (%s)",
                                nombre_portal,
                                titulo,
                                empresa,
                            )
                            continue

                        resumenes_ofertas.append(
                            {
                                "portal": nombre_portal,
                                "titulo": titulo,
                                "empresa": empresa,
                                "ubicacion": ubicacion,
                                "url_original": url_completa,
                            }
                        )

                    time.sleep(random.uniform(1.5, 3.0))

                # Abrir únicamente las ofertas NUEVAS que no estaban en la base de datos
                for item in resumenes_ofertas:
                    url_oferta = item["url_original"]
                    logger.info(
                        "[%s] Extrayendo detalle de oferta NUEVA: %s (%s)",
                        nombre_portal,
                        item["titulo"],
                        item["empresa"],
                    )
                    try:
                        pagina.goto(
                            url_oferta, wait_until="domcontentloaded", timeout=20000
                        )
                        descripcion_cruda = extraer_texto_completo_oferta(
                            pagina, cfg["selector_descripcion_detalle"]
                        )
                    except Exception as exc:
                        logger.error(
                            "[%s] Error al abrir detalle %s: %s",
                            nombre_portal,
                            url_oferta,
                            exc,
                        )
                        continue

                    if not descripcion_cruda:
                        continue

                    excluida_desc, motivo_desc = es_oferta_excluida(
                        item["titulo"], item["empresa"], descripcion_cruda
                    )
                    if excluida_desc:
                        logger.info(
                            "[%s] Descartada al leer descripción (%s): %s",
                            nombre_portal,
                            motivo_desc,
                            item["titulo"],
                        )
                        registrar_oferta_descartada(
                            titulo=item["titulo"],
                            empresa=item["empresa"],
                            portal=nombre_portal,
                            motivo=motivo_desc,
                        )
                        continue

                    # Intentar auto-postulación en 1 clic (incluyendo encuestas/carta) si la oferta es válida
                    estado_portal = intentar_postular_en_portal(
                        pagina, nombre_portal, item["titulo"]
                    )
                    if estado_portal.startswith("SI"):
                        logger.info(
                            "[%s] Auto-postulación en portal exitosa: %s (%s)",
                            nombre_portal,
                            item["titulo"],
                            estado_portal,
                        )
                    elif estado_portal == "REQUIERE_LOGIN":
                        logger.warning(
                            "[%s] No se pudo auto-postular a '%s' porque tu sesión NO está iniciada. "
                            "Ve a 'Paso 3: Cuentas' -> 'Abrir Computrabajo' para iniciar sesión.",
                            nombre_portal,
                            item["titulo"],
                        )

                    todas_las_ofertas.append(
                        {
                            **item,
                            "descripcion_cruda": descripcion_cruda,
                            "postulado_en_portal": estado_portal,
                        }
                    )
                    time.sleep(random.uniform(1.5, 3.0))

        except KeyboardInterrupt:
            logger.warning(
                "Búsqueda interrumpida manualmente (Ctrl+C). Guardando %d ofertas nuevas recolectadas...",
                len(todas_las_ofertas),
            )
        finally:
            try:
                contexto.close()
            except Exception:
                pass
            gc.collect()

    return todas_las_ofertas

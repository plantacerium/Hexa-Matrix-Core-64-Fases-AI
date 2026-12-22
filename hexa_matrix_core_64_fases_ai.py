"""
══════════════════════════════════════════════════════════════════════════════════════
HEXA-MATRIX / CORE-64 ENGINE: PLATAFORMA SOBERANA BIO-INFORMACIONAL HUMANO & IA
══════════════════════════════════════════════════════════════════════════════════════
Aplicación soberana basada en PySide6, Ollama y Embeddings semánticos locales.
Estética: Orgánico Bio-SciFi, Glowing Bloom y Luz Eterea.

Fundado sobre:
1. Pipeline matemático determinista, efemérides solares VSOP87,
   Kepler 88° arco prenatal, Hexa-Mandala de 64 vórtices resonantes, fronteras difusas, ecuación de estado termodinámica.
2. Geometría discreta de 6 bits, red multipartícula, antípodas inversas NOT,
   21 clústers bioquímicos, puentes operativos y directivas soberanas v3.0.
3. Arquitectura Hardware vs. Firmware vs. Runtime, telemetría de fases en tiempo real,
   pipeline de 4 pasos, radar holográfico de resonancia y exit-gate soberano.
══════════════════════════════════════════════════════════════════════════════════════
"""

import sys
import os
import math
import json
import time
import re
import base64
import html
from datetime import datetime, timezone, timedelta
import unicodedata
from typing import Dict, List, Tuple, Optional, Any

import numpy as np

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QDateEdit, QDateTimeEdit, QPushButton, QFrame, QGraphicsDropShadowEffect,
    QTabWidget, QTableWidget, QTableWidgetItem, QHeaderView, QCheckBox,
    QSpinBox, QDoubleSpinBox, QScrollArea, QGroupBox, QSplitter, QSlider,
    QProgressBar, QComboBox, QTextEdit, QTextBrowser, QLineEdit, QMessageBox, QToolTip,
    QStackedWidget, QSizePolicy, QDialog, QFileDialog
)
from PySide6.QtCore import (
    Qt, QDate, QTime, QDateTime, QTimer, QThread, Signal, Slot,
    QPropertyAnimation, QEasingCurve, Property, QRectF, QPointF, QBuffer, QIODevice
)
from PySide6.QtGui import (
    QFont, QColor, QPalette, QIcon, QPainter, QPen, QBrush,
    QRadialGradient, QLinearGradient, QConicalGradient, QPainterPath, QPolygonF,
    QTextCursor, QPixmap
)

# Integración con Ollama
try:
    import ollama
    OLLAMA_AVAILABLE = True
except ImportError:
    OLLAMA_AVAILABLE = False

# Integración con ReportLab para Dossiers Ejecutivos PDF
try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors as rl_colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak
    )
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 1: DATOS DE LA MATRIZ DE 64 VÓRTICES RESONANTES Y CLÚSTERS BIOQUÍMICOS
# ══════════════════════════════════════════════════════════════════════════════

# Secuencia geométrica del Hexa-Mandala de 64 vórtices resonantes anclado en 302.0° (Vórtice Resonante 41)
HEXA_MANDALA_ORDER = [
    41, 19, 13, 49, 30, 55, 37, 63, 22, 36, 25, 17, 21, 51, 42, 3,
    27, 24, 2, 23, 8, 20, 16, 35, 45, 12, 15, 52, 39, 53, 62, 56,
    31, 33, 7, 4, 29, 59, 40, 64, 47, 6, 46, 18, 48, 57, 32, 50,
    28, 44, 1, 43, 14, 34, 9, 5, 26, 11, 10, 58, 38, 54, 61, 60
]

TRIGRAM_NAMES = {
    "000": "Tierra (Kūn ☷) - Receptividad Absoluta",
    "100": "Trueno (Zhèn ☳) - Impulso Inicial / Despertar",
    "010": "Agua (Kǎn ☵) - Flujo Abisal / Adaptación",
    "110": "Lago (Duì ☱) - Gozo / Apertura Expresiva",
    "001": "Montaña (Gèn ☶) - Quietud / Contención Firme",
    "101": "Fuego (Lí ☲) - Claridad / Luminosidad Activa",
    "011": "Viento (Xùn ☴) - Penetración Sutil / Flexibilidad",
    "111": "Cielo (Qián ☰) - Poder Creativo / Fuerza Pura"
}

LINE_PROPERTIES = {
    1: {
        "nombre": "Investigador / Cimientos",
        "arquetipo": "Anclaje Físico y Seguridad",
        "dinamica": "Introspección, base biológica, raíz técnica.",
        "auditoria": "Requiere fundamento y seguridad basal; alertar si el usuario actúa sin cimientos o con prisa."
    },
    2: {
        "nombre": "Ermitaño / Natural",
        "arquetipo": "Genio Fluido y Llamado",
        "dinamica": "Talento espontáneo, interacción por respuesta a estímulo externo.",
        "auditoria": "Opera por naturalidad y respuesta a llamada directa; auditar si se está forzando a iniciar sin tracción espontánea."
    },
    3: {
        "nombre": "Guerrero / Adaptador",
        "arquetipo": "Ensayo, Error y Mutación",
        "dinamica": "Fricción directa con la materia, ajuste táctico continuo.",
        "auditoria": "Funciona por ensayo y error somático; despenalizar el error y validar la mutación práctica sin culpa."
    },
    4: {
        "nombre": "Oportunista / Red",
        "arquetipo": "Comunidad e Interfaz Social",
        "dinamica": "Puente entre iguales, influencia cálida en redes cercanas.",
        "auditoria": "Conexión de corazón a corazón en comunidades de confianza; auditar si se intenta comunicar con extraños sin puente previo."
    },
    5: {
        "nombre": "Hereje / Líder Práctico",
        "arquetipo": "Universalización y Proyección",
        "dinamica": "Solución pragmática para extraños, campo de altas expectativas.",
        "auditoria": "Soluciones universales pragmáticas; auditar la gestión de proyecciones y expectativas ajenas."
    },
    6: {
        "nombre": "Modelo de Rol / Sabio",
        "arquetipo": "Visión de Conjunto y Trascendencia",
        "dinamica": "Perspectiva sistémica amplia, encarnación de la coherencia.",
        "auditoria": "Visión sistémica a largo plazo; prevenir el cinismo y la desconexión del barro cotidiano."
    }
}

# Base de datos completa de los 64 Vórtices Resonantes con topología binaria de 6 bits, antípodas y clústers
CORE64_CATALOG = {
    1: {"entropia": "Entropía", "coherencia": "Frescura", "resonancia": "Belleza", "bits": "111111", "pair": 2, "ring": "cluster_stop", "firmware": "Orquesta el colapso del orden viejo sintetizando frescura innovadora y reposo en armonía estética."},
    2: {"entropia": "Dislocación", "coherencia": "Orientación", "resonancia": "Unidad", "bits": "000000", "pair": 1, "ring": "cluster_fenilalanina", "firmware": "Mapea el rumbo correcto sin forzar dirección; absorbe el extravío y ancla presencia unificada."},
    3: {"entropia": "Caos", "coherencia": "Innovación", "resonancia": "Inocencia", "bits": "100010", "pair": 50, "ring": "cluster_cistina", "firmware": "Transforma la turbulencia desestructurada en código novedoso y soluciones lúdicas funcionales."},
    4: {"entropia": "Intolerancia", "coherencia": "Entendimiento", "resonancia": "Perdón", "bits": "010001", "pair": 49, "ring": "cluster_glutamico", "firmware": "Decodifica razones lógicas sin juicio dogmático; disuelve la rigidez mental en comprensión amplia."},
    5: {"entropia": "Impaciencia", "coherencia": "Atemporalidad", "resonancia": "Eternidad", "bits": "111010", "pair": 35, "ring": "cluster_treonina", "firmware": "Sincroniza ritmos internos con la cadencia biológica universal disipando la urgencia ansiosa."},
    6: {"entropia": "Conflicto", "coherencia": "Diplomacia", "resonancia": "Paz", "bits": "010111", "pair": 36, "ring": "cluster_glicina", "firmware": "Modula barreras bioeléctricas entre personas, convirtiendo choques emocionales en acuerdos fértiles."},
    7: {"entropia": "División", "coherencia": "Guía", "resonancia": "Virtud", "bits": "010000", "pair": 13, "ring": "cluster_glutamico", "firmware": "Lidera desde la retaguardia facilitando la autorregulación orgánica de la red comunitaria."},
    8: {"entropia": "Mediocridad", "coherencia": "Estilo", "resonancia": "Exquisitez", "bits": "000010", "pair": 14, "ring": "cluster_fenilalanina", "firmware": "Expresa la verdad individual auténtica cortando la conformidad gregaria sin arrogancia."},
    9: {"entropia": "Inercia", "coherencia": "Determinación", "resonancia": "Invencibilidad", "bits": "111011", "pair": 16, "ring": "cluster_treonina", "firmware": "Focaliza la atención microscópica en detalles nucleares que desatan movimientos monumentales."},
    10: {"entropia": "Auto-obsesión", "coherencia": "Naturalidad", "resonancia": "Ser", "bits": "110111", "pair": 15, "ring": "cluster_arginina", "firmware": "Habita la conducta genuina sin artificio; neutraliza la comparación narcisista con quietud vital."},
    11: {"entropia": "Oscuridad", "coherencia": "Idealismo", "resonancia": "Luz", "bits": "111000", "pair": 12, "ring": "cluster_treonina", "firmware": "Transmite arquetipos e imágenes visionarias para nutrir la psique sin caer en la ilusión estéril."},
    12: {"entropia": "Vanidad", "coherencia": "Discriminación", "resonancia": "Pureza", "bits": "000111", "pair": 11, "ring": "cluster_leucina", "firmware": "Calibra la pureza del tono y el momento oportuno de expresión somática y verbal con alta precisión."},
    13: {"entropia": "Discordia", "coherencia": "Discernimiento", "resonancia": "Empatía", "bits": "101111", "pair": 7, "ring": "cluster_valina", "firmware": "Escucha atenta de las historias de fondo; separa el ruido reactivo de la sabiduría esencial colectiva."},
    14: {"entropia": "Compromiso", "coherencia": "Competencia", "resonancia": "Abundancia", "bits": "111101", "pair": 8, "ring": "cluster_stop", "firmware": "Moviliza energía fértil e instrumental hacia artefactos que multiplican la riqueza de recursos."},
    15: {"entropia": "Monotonía", "coherencia": "Magnetismo", "resonancia": "Florescencia", "bits": "001000", "pair": 10, "ring": "cluster_serina", "firmware": "Integra todos los ritmos humanos y biológicos emitiendo una atracción serena sin exclusiones."},
    16: {"entropia": "Indiferencia", "coherencia": "Versatilidad", "resonancia": "Maestría", "bits": "000100", "pair": 9, "ring": "cluster_asparagina", "firmware": "Domina herramientas técnicas y artísticas aplicando versatilidad entusiasta hasta la maestría."},
    17: {"entropia": "Opinión", "coherencia": "Visión Lejana", "resonancia": "Omnisciencia", "bits": "100110", "pair": 18, "ring": "cluster_arginina", "firmware": "Estructura esquemas lógicos multidimensionales previniendo el sesgo dogmático de polarización."},
    18: {"entropia": "Juicio", "coherencia": "Integridad", "resonancia": "Perfección", "bits": "011001", "pair": 17, "ring": "cluster_alanina_a", "firmware": "Detecta fallos en patrones con ojo quirúrgico para elevar la solidez de los sistemas materiales."},
    19: {"entropia": "Co-dependencia", "coherencia": "Sensibilidad", "resonancia": "Sacrificio", "bits": "110000", "pair": 33, "ring": "cluster_isoleucina", "firmware": "Lee las necesidades basales del entorno sin fusionarse reactivamente ni perder límites corporales."},
    20: {"entropia": "Superficialidad", "coherencia": "Seguridad en Sí", "resonancia": "Presencia", "bits": "000011", "pair": 34, "ring": "cluster_cistina", "firmware": "Actúa en tiempo presente instantáneo sin rumiar el pasado ni proyectar ansiedad futura."},
    21: {"entropia": "Control", "coherencia": "Autoridad", "resonancia": "Valor", "bits": "100101", "pair": 48, "ring": "cluster_arginina", "firmware": "Gestiona recursos y territorios con legitimidad templada sin caer en la tiranía reactiva."},
    22: {"entropia": "Deshonor", "coherencia": "Gracia", "resonancia": "Gracia Trascendente", "bits": "101001", "pair": 47, "ring": "cluster_glicina", "firmware": "Asume la carga emocional ajena con sobriedad y belleza, purificando la interacción reactiva."},
    23: {"entropia": "Complejidad", "coherencia": "Simplicidad", "resonancia": "Quintaesencia", "bits": "000001", "pair": 43, "ring": "cluster_cistina", "firmware": "Elimina capas redundantes y verborrea para sintetizar la verdad práctica en términos diáfanos."},
    24: {"entropia": "Adicción", "coherencia": "Invención", "resonancia": "Silencio", "bits": "100000", "pair": 44, "ring": "cluster_metionina", "firmware": "Interrumpe bucles mentales mecánicos abriendo espacios de silencio donde emerge la invención."},
    25: {"entropia": "Constricción", "coherencia": "Aceptación", "resonancia": "Amor Universal", "bits": "100111", "pair": 46, "ring": "cluster_arginina", "firmware": "Acoge la herida somática sin endurecer la coraza corporal; responde con inocencia abierta."},
    26: {"entropia": "Orgullo", "coherencia": "Astucia", "resonancia": "Invisibilidad", "bits": "111001", "pair": 45, "ring": "cluster_treonina", "firmware": "Comunica mensajes persuasivos de alto impacto sin imponer el ego, administrando fuerza sutil."},
    27: {"entropia": "Egoísmo", "coherencia": "Altruismo", "resonancia": "Desinterés", "bits": "100001", "pair": 28, "ring": "cluster_cistina", "firmware": "Cuida y nutre a otros asegurando primero la solvencia y recarga biológica propia con rigor."},
    28: {"entropia": "Falta de Sentido", "coherencia": "Totalidad", "resonancia": "Inmortalidad", "bits": "011110", "pair": 27, "ring": "cluster_alanina_b", "firmware": "Acepta el vértigo de la existencia arriesgando el cuerpo en aventuras alineadas con el propósito."},
    29: {"entropia": "Tibieza", "coherencia": "Compromiso", "resonancia": "Devoción", "bits": "010010", "pair": 30, "ring": "cluster_glutamico", "firmware": "Se entrega con firmeza incondicional a la tarea elegida diciendo sí con la totalidad corporal."},
    30: {"entropia": "Deseo", "coherencia": "Ligereza", "resonancia": "Éxtasis", "bits": "101101", "pair": 29, "ring": "cluster_valina", "firmware": "Navega las olas del anhelo humano sin apegarse al resultado; transmuta la obsesión en disfrute."},
    31: {"entropia": "Arrogancia", "coherencia": "Liderazgo", "resonancia": "Humildad", "bits": "001110", "pair": 41, "ring": "cluster_tirosina", "firmware": "Conducción basada en datos y hechos; absorbe la irritación (Entropía) y reposa en silencio (Resonancia)."},
    32: {"entropia": "Fracaso", "coherencia": "Preservación", "resonancia": "Veneración", "bits": "011100", "pair": 42, "ring": "cluster_alanina_b", "firmware": "Discierne lo que es duradero y digno de ser preservado a largo plazo frente a modas efímeras."},
    33: {"entropia": "Olvido", "coherencia": "Atención Plena", "resonancia": "Revelación", "bits": "001111", "pair": 19, "ring": "cluster_histidina", "firmware": "Se retira al santuario interno para procesar memorias y convertirlas en sabiduría sedimentada."},
    34: {"entropia": "Fuerza Bruta", "coherencia": "Fuerza Sagrada", "resonancia": "Majestad", "bits": "111100", "pair": 20, "ring": "cluster_lisina", "firmware": "Canaliza potencia muscular y metabólica de forma armónica al servicio del bien común operativo."},
    35: {"entropia": "Hambre", "coherencia": "Aventura", "resonancia": "Ilimitación", "bits": "000101", "pair": 5, "ring": "cluster_prolina", "firmware": "Cruza fronteras experienciales con audacia sin caer en el aburrimiento crónico insaciable."},
    36: {"entropia": "Turbulencia", "coherencia": "Humanidad", "resonancia": "Compasión", "bits": "101000", "pair": 6, "ring": "cluster_triptofano", "firmware": "Atraviesa crisis emocionales agudas extrayendo compasión visceral por la condición vulnerable."},
    37: {"entropia": "Debilidad", "coherencia": "Igualdad", "resonancia": "Ternura", "bits": "101011", "pair": 40, "ring": "cluster_glicina", "firmware": "Crea pactos de apoyo mutuo y lealtad familiar basados en respeto simétrico de las diferencias."},
    38: {"entropia": "Lucha", "coherencia": "Perseverancia", "resonancia": "Honor", "bits": "110101", "pair": 39, "ring": "cluster_arginina", "firmware": "Pelea por causas nobles con tenacidad indomable sin desgastarse en combates estériles."},
    39: {"entropia": "Provocación", "coherencia": "Dinamismo", "resonancia": "Liberación", "bits": "001010", "pair": 38, "ring": "cluster_serina", "firmware": "Detona atascos energéticos ajenos mediante estímulos precisos para devolver movilidad al flujo."},
    40: {"entropia": "Agotamiento", "coherencia": "Resolución", "resonancia": "Voluntad Sagrada", "bits": "010100", "pair": 37, "ring": "cluster_glicina", "firmware": "Define límites férreos al trabajo y descanso; sabe retirarse a tiempo para recarga total."},
    41: {"entropia": "Fantasía", "coherencia": "Anticipación", "resonancia": "Emanación", "bits": "110001", "pair": 31, "ring": "cluster_start", "firmware": "Codón de inicio holográfico; descarga matrices arquetípicas y anticipa tendencias sin fuga mental."},
    42: {"entropia": "Expectativa", "coherencia": "Desapego", "resonancia": "Celebración", "bits": "100011", "pair": 32, "ring": "cluster_cistina", "firmware": "Cierra ciclos con gracia y celebra la consumación natural de etapas sin aferrarse al pasado."},
    43: {"entropia": "Sordera", "coherencia": "Perspicacia", "resonancia": "Epifanía", "bits": "111110", "pair": 23, "ring": "cluster_lisina", "firmware": "Filtra el murmullo exterior para sintonizar ideas innovadoras rompedoras en momentos cumbre."},
    44: {"entropia": "Interferencia", "coherencia": "Trabajo en Equipo", "resonancia": "Sinarquía", "bits": "011111", "pair": 24, "ring": "cluster_sinonimo", "firmware": "Detecta química celular y afinidad jerárquica orgánica para coordinar talentos sin fricción."},
    45: {"entropia": "Dominancia", "coherencia": "Sinergia", "resonancia": "Comunión", "bits": "000110", "pair": 26, "ring": "cluster_asparagina", "firmware": "Reúne a la tribu en torno a recursos compartidos gestionando la custodia común con generosidad."},
    46: {"entropia": "Seriedad", "coherencia": "Deleite", "resonancia": "Éxtasis", "bits": "011000", "pair": 25, "ring": "cluster_alanina_a", "firmware": "Honra el cuerpo físico en la materia con gozo sensual y ligereza descartando pesadumbre solemne."},
    47: {"entropia": "Opresión", "coherencia": "Transmutación", "resonancia": "Transfiguración", "bits": "010110", "pair": 22, "ring": "cluster_glicina", "firmware": "Transmuta cargas ancestrales y angustia mental densa en combustible creativo luminoso."},
    48: {"entropia": "Inadecuación", "coherencia": "Recursos", "resonancia": "Sabiduría", "bits": "011010", "pair": 21, "ring": "cluster_alanina_a", "firmware": "Bucea en la profundidad del pozo somático trayendo soluciones prácticas con ingenio natural."},
    49: {"entropia": "Reacción", "coherencia": "Revolución", "resonancia": "Renacimiento", "bits": "101110", "pair": 4, "ring": "cluster_choque", "firmware": "Reestructura códigos relacionales arcaicos mediante mutaciones sentidas que elevan el colectivo."},
    50: {"entropia": "Corrupción", "coherencia": "Equilibrio", "resonancia": "Armonía", "bits": "011101", "pair": 3, "ring": "cluster_aspartico", "firmware": "Preserva valores y leyes éticas esenciales protegiendo la cohesión armónica de las generaciones."},
    51: {"entropia": "Agitación", "coherencia": "Iniciativa", "resonancia": "Despertar", "bits": "100100", "pair": 57, "ring": "cluster_arginina", "firmware": "Transforma el impacto del shock inesperado en propulsión audaz para abrir nuevos senderos."},
    52: {"entropia": "Estrés", "coherencia": "Contención", "resonancia": "Aquietamiento", "bits": "001001", "pair": 58, "ring": "cluster_serina", "firmware": "Mantiene el sistema inmóvil y centrado ante presiones caóticas cual montaña imperturbable."},
    53: {"entropia": "Inmadurez", "coherencia": "Expansión", "resonancia": "Superabundancia", "bits": "001011", "pair": 54, "ring": "cluster_serina", "firmware": "Inicia proyectos con base madura permitiendo un crecimiento continuado sin desgastes tempranos."},
    54: {"entropia": "Codicia", "coherencia": "Aspiración", "resonancia": "Ascensión", "bits": "110100", "pair": 53, "ring": "cluster_serina", "firmware": "Canaliza ambición mundana hacia la elevación del espíritu y proyectos de trascendencia comunitaria."},
    55: {"entropia": "Victimización", "coherencia": "Libertad", "resonancia": "Emancipación", "bits": "101100", "pair": 59, "ring": "cluster_choque", "firmware": "Muta la oscilación melancólica del plexo solar en libertad soberana y desapego creador."},
    56: {"entropia": "Distracción", "coherencia": "Enriquecimiento", "resonancia": "Intoxicación Divina", "bits": "001101", "pair": 60, "ring": "cluster_leucina", "firmware": "Usa relatos y anécdotas para ilustrar aprendizajes de vida cautivando el corazón de otros."},
    57: {"entropia": "Inquietud", "coherencia": "Intuición", "resonancia": "Claridad", "bits": "011011", "pair": 51, "ring": "cluster_alanina_a", "firmware": "Escucha las vibraciones más sutiles en el presente inmediato anticipando peligros o aperturas."},
    58: {"entropia": "Insatisfacción", "coherencia": "Vitalidad", "resonancia": "Dicha", "bits": "110110", "pair": 52, "ring": "cluster_serina", "firmware": "Usa la insatisfacción somática como motor de servicio entusiasta para optimizar el entorno."},
    59: {"entropia": "Deshonestidad", "coherencia": "Intimidad", "resonancia": "Transparencia", "bits": "010011", "pair": 55, "ring": "cluster_glutamico", "firmware": "Disuelve barreras de desconfianza facilitando apertura profunda y conexión transparente."},
    60: {"entropia": "Limitación", "coherencia": "Realismo", "resonancia": "Justicia", "bits": "110010", "pair": 56, "ring": "cluster_isoleucina", "firmware": "Acepta restricciones materiales usándolas como molde creativo donde estalla la magia contenida."},
    61: {"entropia": "Psicosis", "coherencia": "Inspiración", "resonancia": "Santidad", "bits": "110011", "pair": 62, "ring": "cluster_isoleucina", "firmware": "Penetra el misterio de lo desconocido trayendo revelaciones lúcidas sin perder anclaje a la realidad."},
    62: {"entropia": "Intelecto", "coherencia": "Precisión", "resonancia": "Impecabilidad", "bits": "001100", "pair": 61, "ring": "cluster_glutamina", "firmware": "Nombra y estructura fenómenos con lenguaje exacto y orden lógico de alta resolución operativa."},
    63: {"entropia": "Duda", "coherencia": "Indagación", "resonancia": "Verdad", "bits": "101010", "pair": 64, "ring": "cluster_prolina", "firmware": "Formula cuestionamientos científicos rigurosos sin volverse presa del cinismo sospechoso."},
    64: {"entropia": "Confusión", "coherencia": "Imaginación", "resonancia": "Iluminación", "bits": "010101", "pair": 63, "ring": "cluster_glicina", "firmware": "Integra retazos inconexos de memoria en obras artísticas y síntesis reveladoras coherentes."}
}

# ── SINCRONIZACIÓN ONTOLÓGICA CON EL DICCIONARIO SOBERANO (HEXA-CORE) ──
# La sombra es Entropía (E), el don es Coherencia (C) y el siddhi es Resonancia (R)
for _k_idx, _c_data in CORE64_CATALOG.items():
    _c_data["sombra"] = _c_data.get("entropia", "")
    _c_data["don"] = _c_data.get("coherencia", "")
    _c_data["siddhi"] = _c_data.get("resonancia", "")


# Carga dinámica del diccionario soberano y soporte para personalización de etiquetas
LOCALES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "locales")
SOVEREIGN_LOCALE_PATH = os.path.join(LOCALES_DIR, "es_sovereign.json")
CUSTOM_LABELS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "custom_labels.json")
CUSTOM_LABELS_LOCALES_PATH = os.path.join(LOCALES_DIR, "custom_labels.json")

try:
    with open(SOVEREIGN_LOCALE_PATH, "r", encoding="utf-8") as _f_loc:
        SOVEREIGN_LOCALE = json.load(_f_loc)
except Exception:
    SOVEREIGN_LOCALE = {
        "phase_entropy": "Entropía (E)",
        "phase_coherence": "Coherencia (C)",
        "phase_resonance": "Resonancia (R)",
        "spectrum_legend": "Entropía (E) + Coherencia (C) + Resonancia (R)",
        "particle_label": "Vórtice Resonante / Operador de 6 Bits",
        "particle_unit": "Vórtice Resonante",
        "particle_unit_short": "Vórtice",
        "particles_unit": "Vórtices Resonantes",
        "vortex_prefix": "V",
        "wheel_center_title": "HEXA-MANDALA",
        "wheel_description": "Matriz Radial Eclíptica de 64 Vórtices Resonantes",
        "not_antipode": "Antípoda Inversa (Inversor Lógico NOT)",
        "codon_cluster": "Clúster Bioquímico de Co-Regulación"
    }

# Cargar custom_labels.json si el usuario ha definido etiquetas personalizadas
_custom_file = CUSTOM_LABELS_PATH if os.path.exists(CUSTOM_LABELS_PATH) else (CUSTOM_LABELS_LOCALES_PATH if os.path.exists(CUSTOM_LABELS_LOCALES_PATH) else None)
if _custom_file:
    try:
        with open(_custom_file, "r", encoding="utf-8") as _f_cust:
            _cust_data = json.load(_f_cust)
            for _k, _v in _cust_data.items():
                if isinstance(_v, dict) and _k in SOVEREIGN_LOCALE and isinstance(SOVEREIGN_LOCALE[_k], dict):
                    SOVEREIGN_LOCALE[_k].update(_v)
                else:
                    SOVEREIGN_LOCALE[_k] = _v
    except Exception:
        pass

# Mapeo interno de migración / compatibilidad para desacoplar el diccionario JSON
LEGACY_CLUSTER_KEYS = {
    "Anillo de Gaia": "cluster_isoleucina",
    "Anillo de la Alquimia": "cluster_glicina",
    "Anillo de la Búsqueda": "cluster_serina",
    "Anillo de la Crisis": "cluster_triptofano",
    "Anillo de la Humanidad": "cluster_arginina",
    "Anillo de la Iluminación": "cluster_aspartico",
    "Anillo de la Ilusión": "cluster_alanina_b",
    "Anillo de la Luz": "cluster_treonina",
    "Anillo de la Materia": "cluster_alanina_a",
    "Anillo de la No-Forma": "cluster_tirosina",
    "Anillo de la Prosperidad": "cluster_asparagina",
    "Anillo de la Purificación": "cluster_valina",
    "Anillo de la Transformación": "cluster_metionina",
    "Anillo de la Unión": "cluster_glutamico",
    "Anillo de la Verdad Última": "cluster_glutamina",
    "Anillo de la Vida y la Muerte": "cluster_cistina",
    "Anillo de las Pruebas": "cluster_histidina",
    "Anillo de los Milagros": "cluster_prolina",
    "Anillo de los Secretos": "cluster_leucina",
    "Anillo del Agua": "cluster_fenilalanina",
    "Anillo del Destino": "cluster_lisina",
    "Anillo del Fuego": "cluster_stop",
    "Anillo del No-Retorno": "cluster_sinonimo",
    "Anillo del Origen": "cluster_start",
    "Anillo del Torbellino": "cluster_choque",
}

LEGACY_NODE_KEYS = {
    "Trabajo de Vida": "nodo_traccion_primaria",
    "Evolución": "nodo_aprendizaje_somatico",
    "Resplandor": "nodo_regeneracion_vital",
    "Propósito": "nodo_anclaje_nuclear",
    "Atracción": "nodo_atraccion_biomagnetica",
    "CI (Mente)": "nodo_filtro_cognitivo",
    "CE (Emoción)": "nodo_plexo_afectivo",
    "CS (Espíritu)": "nodo_inocencia_primordial",
    "Vocación / Núcleo": "nodo_vocacion_nucleo",
    "Cultura": "nodo_red_colectiva",
    "Perla": "nodo_abundancia",
    "Abundancia": "nodo_abundancia",
    "Hábitat Somático (Nodo Norte Design)": "nodo_habitat_somatico",
    "Herencia Ancestral (Nodo Sur Design)": "nodo_herencia_ancestral",
    "Voz Celular (Mercurio Design)": "nodo_voz_celular",
    "Límites Celulares (Saturno Design)": "nodo_limites_celulares",
    "Mutación Epigenética (Urano Design)": "nodo_mutacion_epigenetica",
    "Gracia Somática (Neptuno Design)": "nodo_gracia_somatica",
    "Regeneración Nuclear (Plutón Design)": "nodo_regeneracion_nuclear"
}

LEGACY_CELESTIAL_KEYS = {
    "Sol Design": "ecliptico_prenatal_sol",
    "Sol Prenatal / Design (Inconsciente)": "ecliptico_prenatal_sol",
    "Tierra Design": "ecliptico_prenatal_tierra",
    "Tierra Prenatal / Design (Inconsciente)": "ecliptico_prenatal_tierra",
    "Luna Design": "luna_prenatal",
    "Marte Design": "marte_prenatal",
    "Venus Design": "venus_prenatal",
    "Júpiter Design": "jupiter_prenatal",
    "Júpiter Design / Sol Octava": "jupiter_octava",
    "Saturno Design": "saturno_prenatal",
    "Urano Design": "urano_prenatal",
    "Neptuno Design": "neptuno_prenatal",
    "Plutón Design": "pluton_prenatal",
    "Nodo Norte Design": "nodo_norte_prenatal",
    "Nodo Sur Design": "nodo_sur_prenatal",
    "Quirón Design": "quiron_prenatal",
    "Mercurio Design": "mercurio_prenatal"
}

def resolve_cluster_name(raw_name: str) -> str:
    """Traduce un nombre o identificador de clúster a su nomenclatura bio-cibernética soberana."""
    if not raw_name:
        return ""
    clusters = SOVEREIGN_LOCALE.get("biochemical_clusters", {})
    # 1. Si es clave soberana directa (ej: cluster_isoleucina)
    if raw_name in clusters:
        return clusters[raw_name]
    # 2. Si viene de clave legada
    sov_k = LEGACY_CLUSTER_KEYS.get(raw_name)
    if sov_k and sov_k in clusters:
        return clusters[sov_k]
    # 3. Retornar tal cual si ya es un texto resuelto
    return raw_name

def resolve_node_name(raw_name: str) -> str:
    """Traduce el nombre de un nodo hologénico a su etiqueta soberana."""
    if not raw_name:
        return ""
    nodes = SOVEREIGN_LOCALE.get("sovereign_nodes", {})
    if raw_name in nodes:
        return nodes[raw_name]
    sov_k = LEGACY_NODE_KEYS.get(raw_name)
    if sov_k and sov_k in nodes:
        return nodes[sov_k]
    if raw_name.startswith("NOT "):
        base_name = raw_name[4:]
        resolved_base = resolve_node_name(base_name)
        return f"NOT {resolved_base}"
    return raw_name

def resolve_celestial_origin(raw_origin: str) -> str:
    """Traduce la designación celeste al estándar astronómico pre-natal soberano."""
    if not raw_origin:
        return ""
    points = SOVEREIGN_LOCALE.get("celestial_prenatal_points", {})
    if raw_origin in points:
        return points[raw_origin]
    sov_k = LEGACY_CELESTIAL_KEYS.get(raw_origin)
    if sov_k and sov_k in points:
        return points[sov_k]
    return raw_origin

# Metadatos del Sistema Hologénico Expandido (Soporta Modos de 11, 15, 22 y 26 Nodos)
SPHERES_METADATA = {
    # ── 1. CIRCUITO BASE: LAS 11 ESFERAS DEL CIRCUITO HOLOGÉNICO ──
    "Trabajo de Vida": {
        "secuencia": "Activación",
        "origen": "Sol Natal (Consciente)",
        "simbolo": "☉",
        "color": "#fbbf24",
        "impacto": "Mente consciente, campo de acción en el mundo y vocación visible."
    },
    "Evolución": {
        "secuencia": "Activación",
        "origen": "Tierra Natal (Consciente)",
        "simbolo": "♁",
        "color": "#10b981",
        "impacto": "Zona de mayor aprendizaje somático, fricción transformadora y maduración."
    },
    "Resplandor": {
        "secuencia": "Activación",
        "origen": "Punto Eclíptico Pre-natal (-88° Arc Shift)",
        "simbolo": "☉",
        "color": "#f43f5e",
        "impacto": "Salud bio-celular, vitalidad física y magnetismo radiante del aura."
    },
    "Propósito": {
        "secuencia": "Activación",
        "origen": "Tierra Pre-natal (-88° Arc Shift)",
        "simbolo": "♁",
        "color": "#a855f7",
        "impacto": "Anclaje somático nuclear, inmunidad y cimientos estructurales."
    },
    "Atracción": {
        "secuencia": "Venus",
        "origen": "Luna Pre-natal (Atracción)",
        "simbolo": "☽",
        "color": "#ec4899",
        "impacto": "Dinámica bio-magnética relacional, atracción de pareja y sexualidad sagrada."
    },
    "CI (Mente)": {
        "secuencia": "Venus",
        "origen": "Venus Natal",
        "simbolo": "♀",
        "color": "#00f0ff",
        "impacto": "Patrones mentales defensivos, agilidad lógica y filtros cognitivos."
    },
    "CE (Emoción)": {
        "secuencia": "Venus",
        "origen": "Marte Natal",
        "simbolo": "♂",
        "color": "#f97316",
        "impacto": "Gestión de corrientes afectivas, defensas del plexo solar y madurez emocional."
    },
    "CS (Espíritu)": {
        "secuencia": "Venus",
        "origen": "Venus Pre-natal (Inocencia Primordial)",
        "simbolo": "♀",
        "color": "#38bdf8",
        "impacto": "Apertura del corazón primordial, inocencia basal y seguridad afectiva."
    },
    "Vocación / Núcleo": {
        "secuencia": "Abundancia",
        "origen": "Marte Pre-natal (Motor de Acción)",
        "simbolo": "♂",
        "color": "#ef4444",
        "impacto": "Herida sagrada transmutada en coherencia de servicio motor y liderazgo en la red."
    },
    "Cultura": {
        "secuencia": "Abundancia",
        "origen": "Júpiter Natal",
        "simbolo": "♃",
        "color": "#6366f1",
        "impacto": "Ensamblaje en redes grupales, prosperidad y custodia comunitaria."
    },
    "Abundancia": {
        "secuencia": "Abundancia",
        "origen": "Júpiter Pre-natal / Armónico Octava",
        "simbolo": "◎",
        "color": "#f8fafc",
        "impacto": "Cosecha de valor esencial, simplicidad y circulación limpia de abundancia."
    },

    # ── 2. EL CIRCUITO DEL ENTORNO (4 ESFERAS / NODOS LUNARES) ──
    "Entorno Maduro (Nodo Norte Natal)": {
        "secuencia": "Entorno",
        "origen": "Nodo Norte Natal",
        "simbolo": "☊",
        "color": "#38bdf8",
        "impacto": "Paisaje atencional y social maduro donde la Coherencia consciente se materializa en el colectivo."
    },
    "Entorno Temprano (Nodo Sur Natal)": {
        "secuencia": "Entorno",
        "origen": "Nodo Sur Natal",
        "simbolo": "☋",
        "color": "#64748b",
        "impacto": "Condicionamiento ambiental temprano, inercias biográficas y zona de confort heredada."
    },
    "Hábitat Somático (Nodo Norte Design)": {
        "secuencia": "Entorno",
        "origen": "Nodo Norte Pre-natal (Hábitat Somático)",
        "simbolo": "☊",
        "color": "#2dd4bf",
        "impacto": "Entorno bio-geográfico y paisaje celular que nutre el sistema nervioso del cuerpo en la madurez."
    },
    "Herencia Ancestral (Nodo Sur Design)": {
        "secuencia": "Entorno",
        "origen": "Nodo Sur Pre-natal (Herencia Ancestral)",
        "simbolo": "☋",
        "color": "#a1a1aa",
        "impacto": "Memoria bio-ancestral de linaje, paisaje genético del pasado y lealtades familiares invisibles."
    },

    # ── 3. LA RED DUAL DE POLARIDADES NOT (11 ESFERAS ESPEJO) ──
    "NOT Trabajo de Vida": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#d97706",
        "impacto": "Contrapeso electromagnético del Trabajo de Vida; auditoría de entropía invertida y polaridad complementaria."
    },
    "NOT Evolución": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#059669",
        "impacto": "Punto ciego complementario en la maduración y resiliencia somática ante la fricción."
    },
    "NOT Resplandor": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#e11d48",
        "impacto": "Fuga o interferencia en la vitalidad del campo biomagnético radiante y la salud celular."
    },
    "NOT Propósito": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#9333ea",
        "impacto": "Inestabilidad en el anclaje somático nuclear y balance de las raíces biológicas profundas."
    },
    "NOT Atracción": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#db2777",
        "impacto": "Dinámica relacional espejo y magnetismo entrópico oculto en las heridas de apego."
    },
    "NOT CI (Mente)": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#0891b2",
        "impacto": "Filtro mental opuesto; heurística lógica y sesgo cognitivo complementario."
    },
    "NOT CE (Emoción)": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#ea580c",
        "impacto": "Contracorriente afectiva y reactividad en el plexo solar de polaridad invertida."
    },
    "NOT CS (Espíritu)": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#0284c7",
        "impacto": "Protección somática profunda ante la vulnerabilidad y apertura del corazón esencial."
    },
    "NOT Vocación / Núcleo": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#dc2626",
        "impacto": "Canalización alternativa de la potencia motriz y liderazgo de servicio en la red."
    },
    "NOT Cultura": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#4f46e5",
        "impacto": "Dinámica de grupo y estructura de red comunitaria complementaria ante el intercambio."
    },
    "NOT Abundancia": {
        "secuencia": "Polaridad NOT",
        "origen": "Antípoda NOT 6-bit",
        "simbolo": "∿",
        "color": "#cbd5e1",
        "impacto": "Cosecha de valor esencial alternativo y circulación polar de la abundancia material."
    },

    # ── 4. ACTIVACIONES CÓSMICAS TRANSPERSONALES (MODO 26) ──
    "Motivación Consciente (Luna Natal)": {
        "secuencia": "Transpersonal",
        "origen": "Luna Natal (Consciente)",
        "simbolo": "☾",
        "color": "#f472b6",
        "impacto": "Fuerza motriz cotidiana, atención consciente y nutrición emocional inmediata del día a día."
    },
    "Voz / Comunicación (Mercurio Natal)": {
        "secuencia": "Transpersonal",
        "origen": "Mercurio Natal (Consciente)",
        "simbolo": "☿",
        "color": "#06b6d4",
        "impacto": "Interfaz verbal, expresión y traducción de la Coherencia en lenguaje estructurado comprensible."
    },
    "Voz Celular (Mercurio Design)": {
        "secuencia": "Transpersonal",
        "origen": "Mercurio Pre-natal (Voz Celular)",
        "simbolo": "☿",
        "color": "#0891b2",
        "impacto": "Transmisión biológica subconsciente, impulsos neuroquímicos e intuición corporal silenciosa."
    },
    "Ley / Disciplina (Saturno Natal)": {
        "secuencia": "Transpersonal",
        "origen": "Saturno Natal (Consciente)",
        "simbolo": "♄",
        "color": "#ca8a04",
        "impacto": "Estructura moral, límites firmes y leyes no negociables para contener la energía creativa."
    },
    "Límites Celulares (Saturno Design)": {
        "secuencia": "Transpersonal",
        "origen": "Saturno Pre-natal (Límites Celulares)",
        "simbolo": "♄",
        "color": "#a16207",
        "impacto": "Ancla kármica basal, solidez ósea y resistencia física y biológica del organismo."
    },
    "Innovación / Visión (Urano Natal)": {
        "secuencia": "Transpersonal",
        "origen": "Urano Natal (Consciente)",
        "simbolo": "♅",
        "color": "#38bdf8",
        "impacto": "Salto conceptual libre, disrupción tecnológica y originalidad creativa fuera de la norma."
    },
    "Mutación Epigenética (Urano Design)": {
        "secuencia": "Transpersonal",
        "origen": "Urano Pre-natal (Mutación Epigenética)",
        "simbolo": "♅",
        "color": "#0ea5e9",
        "impacto": "Reconfiguración espontánea del ADN, vitalidad cuántica y sorpresa bio-somática."
    },
    "Mística / Aspiración (Neptuno Natal)": {
        "secuencia": "Transpersonal",
        "origen": "Neptuno Natal (Consciente)",
        "simbolo": "♆",
        "color": "#818cf8",
        "impacto": "Anhelo de trascendencia, arte sutil y puntos ciegos de fascinación espiritual ilusoria."
    },
    "Gracia Somática (Neptuno Design)": {
        "secuencia": "Transpersonal",
        "origen": "Neptuno Pre-natal (Gracia Somática)",
        "simbolo": "♆",
        "color": "#6366f1",
        "impacto": "Disolución del ego celular, reposo de mínima acción y permeabilidad a la Resonancia colectiva."
    },
    "Poder de la Verdad (Plutón Natal)": {
        "secuencia": "Transpersonal",
        "origen": "Plutón Natal (Consciente)",
        "simbolo": "♇",
        "color": "#c084fc",
        "impacto": "Transformación radical, regeneración del alma y verdad no negociable ante la crisis."
    },
    "Regeneración Nuclear (Plutón Design)": {
        "secuencia": "Transpersonal",
        "origen": "Plutón Pre-natal (Regeneración Nuclear)",
        "simbolo": "♇",
        "color": "#9333ea",
        "impacto": "Metamorfosis biológica profunda y la raíz evolutiva más arcaica de la especie humana."
    }
}

# ══════════════════════════════════════════════════════════════════════════════
# GEO-ATLAS MUNDIAL INTEGRADO (COORDENADAS TERRESTRES & HUSO HORARIO CANÓNICO)
# ══════════════════════════════════════════════════════════════════════════════

GEO_ATLAS: Dict[str, List[Tuple[str, float, float, Optional[float]]]] = {
    "España": [
        ("Madrid (Comunidad de Madrid)", 40.4168, -3.7038, 1.0),
        ("Barcelona (Cataluña)", 41.3851, 2.1734, 1.0),
        ("Valencia (Comunitat Valenciana)", 39.4699, -0.3763, 1.0),
        ("Sevilla (Andalucía)", 37.3891, -5.9845, 1.0),
        ("Málaga (Andalucía)", 36.7213, -4.4214, 1.0),
        ("Bilbao (País Vasco)", 43.2630, -2.9350, 1.0),
        ("Zaragoza (Aragón)", 41.6488, -0.8891, 1.0),
        ("Palma de Mallorca (Baleares)", 39.5696, 2.6502, 1.0),
        ("Las Palmas de Gran Canaria (Canarias)", 28.1235, -15.4363, 0.0),
        ("Santa Cruz de Tenerife (Canarias)", 28.4636, -16.2518, 0.0),
    ],
    "México": [
        ("Ciudad de México (CDMX)", 19.4326, -99.1332, -6.0),
        ("Guadalajara (Jalisco)", 20.6597, -103.3496, -6.0),
        ("Monterrey (Nuevo León)", 25.6866, -100.3161, -6.0),
        ("Puebla (Puebla)", 19.0414, -98.2063, -6.0),
        ("Tijuana (Baja California)", 32.5149, -117.0382, -8.0),
        ("Cancún (Quintana Roo)", 21.1619, -86.8515, -5.0),
        ("Mérida (Yucatán)", 20.9674, -89.5926, -6.0),
        ("Querétaro (Querétaro)", 20.5888, -100.3899, -6.0),
        ("Ciudad Juárez (Chihuahua)", 31.6904, -106.4245, -7.0),
        ("Hermosillo (Sonora)", 29.0729, -110.9559, -7.0),
    ],
    "Argentina": [
        ("Buenos Aires (CABA / Federal)", -34.6037, -58.3816, -3.0),
        ("Córdoba (Córdoba)", -31.4201, -64.1888, -3.0),
        ("Rosario (Santa Fe)", -32.9587, -60.6930, -3.0),
        ("Mendoza (Mendoza)", -32.8895, -68.8458, -3.0),
        ("La Plata (Buenos Aires)", -34.9215, -57.9545, -3.0),
        ("Mar del Plata (Buenos Aires)", -38.0055, -57.5562, -3.0),
        ("Salta (Salta)", -24.7821, -65.4232, -3.0),
        ("San Carlos de Bariloche (Río Negro)", -41.1335, -71.3103, -3.0),
        ("Ushuaia (Tierra del Fuego)", -54.8019, -68.3030, -3.0),
    ],
    "Colombia": [
        ("Bogotá D.C. (Cundinamarca)", 4.7110, -74.0721, -5.0),
        ("Medellín (Antioquia)", 6.2442, -75.5812, -5.0),
        ("Cali (Valle del Cauca)", 3.4516, -76.5320, -5.0),
        ("Barranquilla (Atlántico)", 10.9685, -74.7813, -5.0),
        ("Cartagena de Indias (Bolívar)", 10.3910, -75.4794, -5.0),
        ("Bucaramanga (Santander)", 7.1254, -73.1198, -5.0),
        ("Pereira (Risaralda)", 4.8133, -75.6961, -5.0),
    ],
    "Venezuela": [
        ("Caracas (Distrito Capital)", 10.4806, -66.9036, -4.0),
        ("Maracaibo (Zulia)", 10.6427, -71.6125, -4.0),
        ("Valencia (Carabobo)", 10.1620, -68.0077, -4.0),
        ("Barquisimeto (Lara)", 10.0647, -69.3570, -4.0),
        ("Maracay (Aragua)", 10.2469, -67.5958, -4.0),
        ("Ciudad Guayana (Bolívar)", 8.3533, -62.6511, -4.0),
        ("San Cristóbal (Táchira)", 7.7669, -72.2250, -4.0),
        ("Mérida (Mérida)", 8.5983, -71.1449, -4.0),
        ("Puerto La Cruz (Anzoátegui)", 10.2138, -64.6328, -4.0),
    ],
    "Chile": [
        ("Santiago (Región Metropolitana)", -33.4489, -70.6693, -4.0),
        ("Valparaíso (Valparaíso)", -33.0472, -71.6127, -4.0),
        ("Concepción (Biobío)", -36.8201, -73.0444, -4.0),
        ("La Serena (Coquimbo)", -29.9027, -71.2519, -4.0),
        ("Antofagasta (Antofagasta)", -23.6509, -70.3975, -4.0),
        ("Punta Arenas (Magallanes)", -53.1638, -70.9171, -3.0),
    ],
    "Perú": [
        ("Lima (Lima Metropolitana)", -12.0464, -77.0428, -5.0),
        ("Arequipa (Arequipa)", -16.4090, -71.5375, -5.0),
        ("Trujillo (La Libertad)", -8.1160, -79.0300, -5.0),
        ("Cusco (Cusco)", -13.5319, -71.9675, -5.0),
        ("Chiclayo (Lambayeque)", -6.7714, -79.8409, -5.0),
    ],
    "Estados Unidos (EE.UU.)": [
        ("Nueva York (NY - Eastern)", 40.7128, -74.0060, -5.0),
        ("Los Ángeles (CA - Pacific)", 34.0522, -118.2437, -8.0),
        ("Chicago (IL - Central)", 41.8781, -87.6298, -6.0),
        ("Miami (FL - Eastern)", 25.7617, -80.1918, -5.0),
        ("Houston (TX - Central)", 29.7604, -95.3698, -6.0),
        ("San Francisco (CA - Pacific)", 37.7749, -122.4194, -8.0),
        ("Denver (CO - Mountain)", 39.7392, -104.9903, -7.0),
        ("Seattle (WA - Pacific)", 47.6062, -122.3321, -8.0),
    ],
    "Ecuador": [
        ("Quito (Pichincha)", -0.1807, -78.4678, -5.0),
        ("Guayaquil (Guayas)", -2.1894, -79.8891, -5.0),
        ("Cuenca (Azuay)", -2.9001, -79.0059, -5.0),
    ],
    "Uruguay": [
        ("Montevideo (Montevideo)", -34.9011, -56.1645, -3.0),
        ("Punta del Este (Maldonado)", -34.9644, -54.9439, -3.0),
    ],
    "Bolivia": [
        ("La Paz (La Paz)", -16.5000, -68.1500, -4.0),
        ("Santa Cruz de la Sierra (Santa Cruz)", -17.8146, -63.1561, -4.0),
        ("Cochabamba (Cochabamba)", -17.3895, -66.1568, -4.0),
    ],
    "República Dominicana": [
        ("Santo Domingo (Distrito Nacional)", 18.4861, -69.9312, -4.0),
        ("Santiago de los Caballeros (Santiago)", 19.4517, -70.6970, -4.0),
    ],
    "Costa Rica": [
        ("San José (San José)", 9.9281, -84.0907, -6.0),
    ],
    "Panamá": [
        ("Ciudad de Panamá (Panamá)", 8.9824, -79.5199, -5.0),
    ],
    "Brasil": [
        ("São Paulo (São Paulo)", -23.5505, -46.6333, -3.0),
        ("Río de Janeiro (Río de Janeiro)", -22.9068, -43.1729, -3.0),
        ("Brasilia (Distrito Federal)", -15.7975, -47.8919, -3.0),
    ],
    "Reino Unido": [
        ("Londres (England)", 51.5074, -0.1278, 0.0),
        ("Edimburgo (Scotland)", 55.9533, -3.1883, 0.0),
    ],
    "Francia": [
        ("París (Île-de-France)", 48.8566, 2.3522, 1.0),
    ],
    "Alemania": [
        ("Berlín (Berlín)", 52.5200, 13.4050, 1.0),
    ],
    "Italia": [
        ("Roma (Lazio)", 41.9028, 12.4964, 1.0),
    ],
    "Japón": [
        ("Tokio (Kantō)", 35.6762, 139.6503, 9.0),
    ],
    "Personalizado": [
        ("Coordenadas Manuales Libres", 0.0, 0.0, None),
    ]
}


# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 2: PIPELINE MATEMÁTICO DETERMINISTA Y EFEMÉRIDES VSOP87
# ══════════════════════════════════════════════════════════════════════════════

class CelestialMechanicsEngine:
    """
    Motor matemático de alta precisión astronómica para coordenadas solares y planetarias,
    resolución de la raíz temporal del arco de 88° y cuantización modular en el HEXA-MANDALA.
    """
    THETA_0 = 302.0           # Punto de anclaje de la rueda (aprox 2° Acuario, Clave 41)
    SECTOR_KEY = 5.625        # 360° / 64 = 5° 37' 30"
    SECTOR_LINE = 0.9375      # 5.625° / 6 = 56' 15"
    SECTOR_COLOR = SECTOR_LINE / 6.0   # 0.15625° (9' 22.5")
    SECTOR_TONE = SECTOR_COLOR / 6.0   # 0.0260416667° (1' 33.75")
    SECTOR_BASE = SECTOR_TONE / 5.0    # 0.0052083333° (18.75")
    FUZZY_THRESHOLD = 0.1     # Umbral de frontera difusa (en grados)
    C_LIGHT_AU_PER_DAY = 173.1446326846693

    @staticmethod
    def estimate_delta_t_seconds(year_float: float) -> float:
        """Estima ΔT = TT - UTC en segundos (polinomios NASA / Espenak & Meeus)."""
        if year_float < 1900.0:
            t = (year_float - 1820.0) / 100.0
            return -20.0 + 32.0 * t * t
        elif year_float < 1986.0:
            t = year_float - 1975.0
            return 45.45 + 1.067 * t - (t ** 2) / 260.0 - (t ** 3) / 718.0
        elif year_float < 2005.0:
            t = year_float - 2000.0
            return 63.86 + 0.3345 * t - 0.060374 * (t ** 2) + 0.0017275 * (t ** 3) + 0.000651814 * (t ** 4) + 0.00002373599 * (t ** 5)
        elif year_float < 2017.0:
            t = year_float - 2005.0
            return 64.69 + 0.375 * t
        elif year_float < 2030.0:
            t = year_float - 2020.0
            return 69.18 + 0.04 * t
        else:
            t = year_float - 2000.0
            return 62.92 + 0.32217 * t + 0.005589 * (t ** 2)

    @staticmethod
    def gregorian_to_jdn_utc(dt_utc: datetime) -> float:
        """Calcula el Día Juliano Astronómico (JD) en Tiempo Universal Coordinado."""
        y = dt_utc.year
        m = dt_utc.month
        d = dt_utc.day
        hour_fraction = (dt_utc.hour + dt_utc.minute / 60.0 + dt_utc.second / 3600.0 + dt_utc.microsecond / 3600000000.0) / 24.0
        
        if m <= 2:
            y -= 1
            m += 12
            
        A = y // 100
        B = 2 - A + (A // 4)
        jd = int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + hour_fraction + B - 1524.5
        return jd

    @classmethod
    def gregorian_to_jd_tt(cls, dt_utc: datetime) -> float:
        """Calcula el Día Juliano en Tiempo Terrestre Dinámico (TT = UTC + ΔT)."""
        jd_utc = cls.gregorian_to_jdn_utc(dt_utc)
        year_f = dt_utc.year + (dt_utc.month - 0.5) / 12.0
        return jd_utc + cls.estimate_delta_t_seconds(year_f) / 86400.0

    @classmethod
    def solar_ecliptic_longitude_from_jd(cls, jd: float) -> float:
        """
        Calcula la longitud eclíptica tropical aparente del Sol (Jean Meeus / VSOP87).
        Retorna valor normalizado en [0.0, 360.0).
        """
        T = (jd - 2451545.0) / 36525.0
        
        # Longitud media geométrica del Sol
        L0 = (280.46646 + 36000.76983 * T + 0.0003032 * T * T) % 360.0
        
        # Anomalía media del Sol
        M_deg = (357.52911 + 35999.05029 * T - 0.0001537 * T * T) % 360.0
        M_rad = math.radians(M_deg)
        
        # Ecuación del centro (C)
        C = ((1.914602 - 0.004817 * T - 0.000014 * T * T) * math.sin(M_rad)
             + (0.019993 - 0.000101 * T) * math.sin(2 * M_rad)
             + 0.000289 * math.sin(3 * M_rad))
             
        # Longitud verdadera
        true_lon = (L0 + C) % 360.0
        
        # Corrección por nutación y aberración aparente
        omega = math.radians(125.04 - 1934.136 * T)
        app_lon = (true_lon - 0.00569 - 0.00478 * math.sin(omega)) % 360.0
        return app_lon

    # Elementos orbitales keplerianos J2000.0 (Standish 1992, Tabla 1: 1800–2050 d. C.) + Quirón (2060)
    # (a0, a_dot, e0, e_dot, I0, I_dot, L0, L_dot, wbar0, wbar_dot, node0, node_dot)
    JPL_ORBITAL_ELEMENTS = {
        "Mercury": (0.38709927,  0.00000037, 0.20563593,  0.00001906,  7.00497902, -0.00594749, 252.25032350, 149472.67411175,  77.45779628,  0.16047689,  48.33076593, -0.12534081),
        "Venus":   (0.72333566,  0.00000390, 0.00677672, -0.00004107,  3.39467605, -0.00078890, 181.97909950,  58517.81538729, 131.60246718,  0.00268329,  76.67984255, -0.27769418),
        "Earth":   (1.00000261,  0.00000562, 0.01671123, -0.00004392, -0.00001531, -0.01294668, 100.46457166,  35999.37244981, 102.93768193,  0.32327364,   0.0,         0.0),
        "Mars":    (1.52371034,  0.00001847, 0.09339410,  0.00007882,  1.84969142, -0.00813131,  -4.55343205,  19140.30268499, -23.94362959,  0.44441088,  49.55953891, -0.29257343),
        "Jupiter": (5.20288700, -0.00011607, 0.04838624, -0.00013253,  1.30439695, -0.00183714,  34.39644051,   3034.74612775,  14.72847983,  0.21252668, 100.47390909,  0.20469106),
        "Saturn":  (9.53667594, -0.00125060, 0.05386179, -0.00050991,  2.48599187,  0.00193609,  49.95424423,   1222.49362201,  92.59887831, -0.41897216, 113.66242448, -0.28867794),
        "Uranus":  (19.18916464, -0.00196176, 0.04725744, -0.00004397, 0.77263783, -0.00242939, 313.23810451,    428.48202785, 170.95427630,  0.40805281,  74.01692503,  0.04240589),
        "Neptune": (30.06992276,  0.00026291, 0.00859048,  0.00005105, 1.77004347,  0.00035372, -55.12002969,    218.45945325,  44.96476227, -0.32241464, 131.78422574, -0.00508664),
        "Pluto":   (39.48211675, -0.00031596, 0.24882730,  0.00005170, 17.14001206, 0.00004818, 238.92903833,    145.20780515, 224.06891629, -0.04062942, 110.30393684, -0.01183482),
        "Chiron":  (13.69800000,  0.00000000, 0.38270000,  0.00000000,  6.93000000,  0.00000000, 216.46400000,    709.22000000, 188.95000000,  0.00000000, 209.39000000,  0.00000000),
    }

    # Serie Lunar de Jean Meeus Cap. 47 (Tabla 47.A: 30 términos de longitud/distancia; Tabla 47.B: 20 de latitud)
    MOON_LON_DIST_TERMS = [
        (0,0,1,0, 6288774, -20905355), (2,0,-1,0, 1274027, -3699111), (2,0,0,0, 658314, -2955968),
        (0,0,2,0, 213618, -569925), (0,1,0,0, -185116, 48888), (0,0,0,2, -114332, -3149),
        (2,0,-2,0, 58793, 246158), (2,-1,-1,0, 57066, -152138), (2,0,1,0, 53322, -170733),
        (2,-1,0,0, 45758, -204586), (0,1,-1,0, -40923, -129620), (1,0,0,0, -34720, 108743),
        (0,1,1,0, -30383, 104755), (2,0,0,-2, 15327, 10321), (0,0,1,2, -12528, 0),
        (0,0,1,-2, 10980, 79661), (4,0,-1,0, 10675, -34782), (0,0,3,0, 10034, -23210),
        (4,0,-2,0, 8548, -21636), (2,1,-1,0, -7888, 24208), (2,1,0,0, -6766, 30824),
        (1,0,-1,0, -5163, -8379), (1,1,0,0, 4987, -16675), (2,-1,1,0, 4036, -12831),
        (2,0,2,0, 3994, -10445), (4,0,0,0, 3861, -11650), (2,0,-3,0, 3665, 14403),
        (0,1,-2,0, -2689, -7003), (2,0,-1,2, -2602, 0), (2,-1,-2,0, 2390, 10056),
    ]
    MOON_LAT_TERMS = [
        (0,0,0,1, 5128122), (0,0,1,1, 280602), (0,0,1,-1, 277693), (2,0,0,-1, 173237),
        (2,0,-1,1, 55413), (2,0,-1,-1, 46271), (2,0,0,1, 32573), (0,0,2,1, 17198),
        (2,0,1,-1, 9266), (0,0,2,-1, 8822), (2,-1,0,-1, 8216), (2,0,-2,-1, 4324),
        (2,0,1,1, 4200), (2,1,0,-1, -3359), (2,-1,-1,1, 2463), (2,-1,0,1, 2211),
        (2,-1,-1,-1, 2065), (0,1,-1,-1, -1870), (4,0,-1,-1, 1828), (0,1,0,1, -1794),
    ]

    @classmethod
    def _calculate_moon_meeus47(cls, jd_tt: float) -> Tuple[float, float, float, float]:
        """Retorna (lon_deg, lat_deg, dist_km, pi_deg) de la Luna según Meeus Cap. 47 (ELP-2000/82)."""
        T = (jd_tt - 2451545.0) / 36525.0
        Lp = (218.3164477 + 481267.88123421 * T - 0.0015786 * T**2 + T**3 / 538841.0 - T**4 / 65194000.0) % 360.0
        D  = (297.8501921 + 445267.1114034 * T - 0.0018819 * T**2 + T**3 / 545868.0 - T**4 / 113065000.0) % 360.0
        M  = (357.5291092 + 35999.0502909 * T - 0.0001536 * T**2 + T**3 / 24490000.0) % 360.0
        Mp = (134.9633964 + 477198.8675055 * T + 0.0087414 * T**2 + T**3 / 69699.0 - T**4 / 14712000.0) % 360.0
        F  = (93.2720950  + 483202.0175233 * T - 0.0036539 * T**2 - T**3 / 3526000.0 + T**4 / 863310000.0) % 360.0
        A1 = (119.75 + 131.849 * T) % 360.0
        A2 = (53.09 + 479264.290 * T) % 360.0
        A3 = (313.45 + 481266.484 * T) % 360.0
        E = 1.0 - 0.002516 * T - 0.0000074 * T**2

        sum_l, sum_r = 0.0, 0.0
        for d, m, mp, f, sl, sr in cls.MOON_LON_DIST_TERMS:
            arg = math.radians(d * D + m * M + mp * Mp + f * F)
            ef = (E ** abs(m)) if m != 0 else 1.0
            sum_l += sl * ef * math.sin(arg)
            sum_r += sr * ef * math.cos(arg)
        sum_l += 3958.0 * math.sin(math.radians(A1)) + 1962.0 * math.sin(math.radians(Lp - F)) + 318.0 * math.sin(math.radians(A2))

        sum_b = 0.0
        for d, m, mp, f, sb in cls.MOON_LAT_TERMS:
            arg = math.radians(d * D + m * M + mp * Mp + f * F)
            ef = (E ** abs(m)) if m != 0 else 1.0
            sum_b += sb * ef * math.sin(arg)
        sum_b += (
            -2235.0 * math.sin(math.radians(Lp))
            + 382.0 * math.sin(math.radians(A3))
            + 175.0 * math.sin(math.radians(A1 - F))
            + 175.0 * math.sin(math.radians(A1 + F))
            + 127.0 * math.sin(math.radians(Lp - Mp))
            - 115.0 * math.sin(math.radians(Lp + Mp))
        )

        omega = math.radians((125.04452 - 1934.136261 * T) % 360.0)
        dpsi = -0.00478 * math.sin(omega)
        lon = (Lp + sum_l / 1e6 + dpsi) % 360.0
        lat = sum_b / 1e6
        dist_km = 385000.56 + sum_r / 1000.0
        pi_deg = math.degrees(math.asin(6378.14 / max(1000.0, dist_km)))
        return lon, lat, dist_km, pi_deg

    @classmethod
    def _calculate_true_lunar_node(cls, jd_tt: float) -> float:
        """Calcula el Nodo Lunar Ascendente Verdadero (osculante) en grados tropicales."""
        T = (jd_tt - 2451545.0) / 36525.0
        omega = (125.0445550 - 1934.1361849 * T + 0.0020762 * T**2 + T**3 / 467410.0 - T**4 / 60616000.0) % 360.0
        D  = math.radians((297.8501921 + 445267.1114034 * T) % 360.0)
        M  = math.radians((357.5291092 + 35999.0502909 * T) % 360.0)
        Mp = math.radians((134.9633964 + 477198.8675055 * T) % 360.0)
        F  = math.radians((93.2720950  + 483202.0175233 * T) % 360.0)
        d_node = (
            -1.4979 * math.sin(2.0 * (D - F))
            - 0.1500 * math.sin(M)
            - 0.1226 * math.sin(2.0 * D)
            + 0.1176 * math.sin(2.0 * F)
            - 0.0801 * math.sin(2.0 * (Mp - F))
        )
        dpsi = -0.00478 * math.sin(math.radians(omega))
        return (omega + d_node + dpsi) % 360.0

    @classmethod
    def _heliocentric_xyz_j2000(cls, body: str, T: float) -> Tuple[float, float, float]:
        """Calcula las coordenadas eclípticas heliocéntricas J2000 (x, y, z) en UA resolviendo Kepler."""
        a0, ad, e0, ed, I0, Id, L0, Ld, wb0, wbd, om0, omd = cls.JPL_ORBITAL_ELEMENTS[body]
        a = a0 + ad * T
        e = e0 + ed * T
        I = math.radians(I0 + Id * T)
        L = L0 + Ld * T
        wbar = wb0 + wbd * T
        om_deg = om0 + omd * T
        om = math.radians(om_deg)
        w = math.radians(wbar - om_deg)

        M_deg = (L - wbar + 180.0) % 360.0 - 180.0
        M = math.radians(M_deg)
        E = M + e * math.sin(M)
        for _ in range(10):
            dE = (E - e * math.sin(E) - M) / (1.0 - e * math.cos(E))
            E -= dE
            if abs(dE) < 1e-12:
                break

        xp = a * (math.cos(E) - e)
        yp = a * math.sqrt(max(0.0, 1.0 - e * e)) * math.sin(E)

        cw, sw = math.cos(w), math.sin(w)
        co, so = math.cos(om), math.sin(om)
        ci, si = math.cos(I), math.sin(I)
        x = (cw * co - sw * so * ci) * xp + (-sw * co - cw * so * ci) * yp
        y = (cw * so + sw * co * ci) * xp + (-sw * so + cw * co * ci) * yp
        z = (sw * si) * xp + (cw * si) * yp
        return x, y, z

    @classmethod
    def calculate_planetary_longitude(cls, jd: float, body: str, use_true_node: bool = True) -> float:
        """
        Calcula la longitud eclíptica tropical aparente geocéntrica de cuerpos del Sistema Hologénico
        (Sol, Tierra, Luna Meeus Cap. 47, Nodo Verdadero/Medio, Mercurio–Plutón con tiempo-luz,
        nutación y aberración anual, y Quirón) en grados [0.0, 360.0).
        """
        T = (jd - 2451545.0) / 36525.0

        if body == "Sun":
            return cls.solar_ecliptic_longitude_from_jd(jd)

        if body == "Earth":
            return (cls.solar_ecliptic_longitude_from_jd(jd) + 180.0) % 360.0

        if body == "Moon":
            return cls._calculate_moon_meeus47(jd)[0]

        if body == "TrueNode":
            return cls._calculate_true_lunar_node(jd)

        if body == "MeanNode":
            return (125.0445550 - 1934.1361849 * T + 0.0020762 * T * T) % 360.0

        elif body == "NorthNode":
            return cls._calculate_true_lunar_node(jd) if use_true_node else (125.0445550 - 1934.1361849 * T + 0.0020762 * T * T) % 360.0

        elif body == "SouthNode":
            north = cls.calculate_planetary_longitude(jd, "NorthNode", use_true_node=use_true_node)
            return (north + 180.0) % 360.0

        elif body in cls.JPL_ORBITAL_ELEMENTS and body != "Earth":
            xe, ye, ze = cls._heliocentric_xyz_j2000("Earth", T)
            xp0, yp0, zp0 = cls._heliocentric_xyz_j2000(body, T)
            dist_au = math.sqrt((xp0 - xe) ** 2 + (yp0 - ye) ** 2 + (zp0 - ze) ** 2)
            # Retardo de tiempo-luz (tau = delta / c)
            T_ret = ((jd - dist_au / cls.C_LIGHT_AU_PER_DAY) - 2451545.0) / 36525.0
            xp, yp, _ = cls._heliocentric_xyz_j2000(body, T_ret)
            lon_j2000 = math.degrees(math.atan2(yp - ye, xp - xe)) % 360.0

            # Precesión general + Nutación IAU + Aberración anual
            precession = 1.396971278 * T + 0.000308889 * T * T
            omega = math.radians((125.04452 - 1934.136261 * T) % 360.0)
            L_sun = math.radians((280.4665 + 36000.7698 * T) % 360.0)
            dpsi = (-17.20 * math.sin(omega) - 1.32 * math.sin(2.0 * L_sun)) / 3600.0
            sun_lon_deg = (math.degrees(math.atan2(-ye, -xe)) + precession) % 360.0
            aberration = -(20.49552 / 3600.0) * math.cos(math.radians(sun_lon_deg - (lon_j2000 + precession)))
            return (lon_j2000 + precession + dpsi + aberration) % 360.0

        return 0.0

    @staticmethod
    def calculate_greenwich_mean_sidereal_time_hours(jd: float) -> float:
        """Calcula el Tiempo Sidéreo Medio de Greenwich (GMST) en horas a partir del Día Juliano."""
        T = (jd - 2451545.0) / 36525.0
        gmst_sec = 24110.54841 + 8640184.812866 * T + 0.093104 * (T ** 2) - 0.0000062 * (T ** 3)
        gmst_hours = (gmst_sec / 3600.0) % 24.0
        return gmst_hours

    @classmethod
    def calculate_lunar_topocentric_longitude(
        cls,
        jd: float,
        geo_lon_deg: float,
        lat_deg: float,
        lon_deg: float,
        geo_lat_deg: Optional[float] = None,
        dist_km: Optional[float] = None,
        elev_m: float = 0.0
    ) -> float:
        """
        Calcula la longitud eclíptica topocéntrica rigurosa de la Luna sobre el elipsoide WGS84 (Meeus Cap. 40),
        incorporando latitud eclíptica lunar β, distancia instantánea Δ_km, achatamiento terrestre y altitud.
        """
        if geo_lat_deg is None or dist_km is None:
            _, m_lat, m_dist, _ = cls._calculate_moon_meeus47(jd)
            if geo_lat_deg is None:
                geo_lat_deg = m_lat
            if dist_km is None:
                dist_km = m_dist

        T = (jd - 2451545.0) / 36525.0
        eps = math.radians(23.4392911 - 0.0130042 * T)
        lam = math.radians(geo_lon_deg)
        bet = math.radians(geo_lat_deg)

        # Eclíptica geocéntrica -> Ecuatorial geocéntrica (RA, Dec)
        sin_dec = math.sin(bet) * math.cos(eps) + math.cos(bet) * math.sin(eps) * math.sin(lam)
        dec = math.asin(max(-1.0, min(1.0, sin_dec)))
        ra = math.atan2(math.sin(lam) * math.cos(eps) - math.tan(bet) * math.sin(eps), math.cos(lam))

        # Constantes WGS84 del observador (Meeus Cap. 11)
        a_earth = 6378137.0
        f_earth = 1.0 / 298.257223563
        b_a = 1.0 - f_earth
        phi = math.radians(lat_deg)
        u = math.atan(b_a * math.tan(phi))
        rho_sin_phi = b_a * math.sin(u) + (elev_m / a_earth) * math.sin(phi)
        rho_cos_phi = math.cos(u) + (elev_m / a_earth) * math.cos(phi)

        sin_pi = (a_earth / 1000.0) / max(1000.0, dist_km)

        # Tiempo Sidéreo Aparente Local (LAST)
        gmst_deg = cls.calculate_greenwich_mean_sidereal_time_hours(jd) * 15.0
        omega = math.radians((125.04452 - 1934.136261 * T) % 360.0)
        gast_deg = gmst_deg - 0.00478 * math.sin(omega) * math.cos(eps)
        lst = math.radians((gast_deg + lon_deg) % 360.0)
        H = lst - ra

        denom = math.cos(dec) - rho_cos_phi * sin_pi * math.cos(H)
        d_ra = math.atan2(-rho_cos_phi * sin_pi * math.sin(H), denom)
        ra_topo = ra + d_ra
        dec_topo = math.atan2((math.sin(dec) - rho_sin_phi * sin_pi) * math.cos(d_ra), denom)

        lon_topo = math.degrees(math.atan2(math.sin(ra_topo) * math.cos(eps) + math.tan(dec_topo) * math.sin(eps), math.cos(ra_topo))) % 360.0
        return lon_topo

    @classmethod
    def solve_prenatal_solar_design(cls, dt_utc: datetime) -> Tuple[datetime, float, float, int]:
        """
        Resuelve mediante Newton-Raphson con derivada angular instantánea y escala TT el instante t_design < t_0
        tal que: lambda_sol(t_design) = (lambda_sol(t_0) - 88.0°) mod 360° (tolerancia 1e-9°).
        """
        jd_0_tt = cls.gregorian_to_jd_tt(dt_utc)
        lambda_natal = cls.solar_ecliptic_longitude_from_jd(jd_0_tt)
        target_lambda = (lambda_natal - 88.0) % 360.0

        delta_days_estimate = 88.0 / 0.9856
        t_guess = dt_utc - timedelta(days=delta_days_estimate)

        iterations = 0
        max_iter = 25
        tolerance_deg = 1e-9

        for _ in range(max_iter):
            iterations += 1
            jd_g = cls.gregorian_to_jd_tt(t_guess)
            curr_lon = cls.solar_ecliptic_longitude_from_jd(jd_g)
            error_deg = (curr_lon - target_lambda + 180.0) % 360.0 - 180.0
            if abs(error_deg) < tolerance_deg:
                break
            lon_p = cls.solar_ecliptic_longitude_from_jd(jd_g + 0.01)
            lon_m = cls.solar_ecliptic_longitude_from_jd(jd_g - 0.01)
            inst_speed = ((lon_p - lon_m + 180.0) % 360.0 - 180.0) / 0.02
            if abs(inst_speed) < 0.5:
                inst_speed = 0.9856
            correction_days = error_deg / inst_speed
            t_guess = t_guess - timedelta(days=correction_days)

        jd_final = cls.gregorian_to_jd_tt(t_guess)
        final_lambda = cls.solar_ecliptic_longitude_from_jd(jd_final)
        return t_guess, lambda_natal, final_lambda, iterations

    @classmethod
    def map_longitude_to_key_and_line(cls, longitude: float, angular_speed_deg_per_day: float = 0.9856) -> Dict[str, Any]:
        """
        Mapeo modular de 5 niveles sobre el HEXA-MANDALA:
        Vórtice (64, 5.625°) -> Línea (6, 0.9375°) -> Color (6, 0.15625°) -> Tono (6, 0.02604°) -> Base (5, 0.00521°),
        con superposición suave C^1 en cúspides difusas y margen temporal en minutos.
        """
        lon = longitude % 360.0
        theta_rel = (lon - cls.THETA_0) % 360.0

        key_idx = int(theta_rel // cls.SECTOR_KEY)
        key_num = HEXA_MANDALA_ORDER[key_idx]

        within_key = theta_rel % cls.SECTOR_KEY
        line_num = min(6, max(1, int(within_key // cls.SECTOR_LINE) + 1))

        within_line = within_key % cls.SECTOR_LINE
        color_num = min(6, max(1, int(within_line // cls.SECTOR_COLOR) + 1))
        within_color = within_line % cls.SECTOR_COLOR
        tone_num = min(6, max(1, int(within_color // cls.SECTOR_TONE) + 1))
        within_tone = within_color % cls.SECTOR_TONE
        base_num = min(5, max(1, int(within_tone // cls.SECTOR_BASE) + 1))

        # Análisis de frontera difusa (distancia a la cúspide más cercana)
        dist_to_prev_line = within_line
        dist_to_next_line = cls.SECTOR_LINE - within_line
        min_dist_line = min(dist_to_prev_line, dist_to_next_line)
        cusp_margin_minutes = round((min_dist_line / max(0.01, abs(angular_speed_deg_per_day))) * 1440.0, 1)

        is_fuzzy = min_dist_line < cls.FUZZY_THRESHOLD
        if is_fuzzy:
            if dist_to_prev_line < dist_to_next_line:
                adj_line = line_num - 1
                if adj_line < 1:
                    adj_key = HEXA_MANDALA_ORDER[(key_idx - 1) % 64]
                    adj_line = 6
                else:
                    adj_key = key_num
                dist = dist_to_prev_line
            else:
                adj_line = line_num + 1
                if adj_line > 6:
                    adj_key = HEXA_MANDALA_ORDER[(key_idx + 1) % 64]
                    adj_line = 1
                else:
                    adj_key = key_num
                dist = dist_to_next_line

            # Transición suave diferenciable C^1 (coseno/seno)
            u = max(0.0, min(1.0, dist / cls.FUZZY_THRESHOLD))
            weight_current = 0.5 + 0.5 * math.sin(0.5 * math.pi * u)
            weight_adj = 1.0 - weight_current

            fuzzy_info = {
                "active": True,
                "current": f"{key_num}.{line_num}",
                "adjacent": f"{adj_key}.{adj_line}",
                "weight_current": round(weight_current, 3),
                "weight_adjacent": round(weight_adj, 3),
                "distance_arcmin": round(dist * 60.0, 2),
                "margin_minutes": cusp_margin_minutes,
                "nota": f"Superposición C¹: {round(weight_current*100,1)}% [{key_num}.{line_num}] + {round(weight_adj*100,1)}% [{adj_key}.{adj_line}]."
            }
        else:
            fuzzy_info = {
                "active": False,
                "current": f"{key_num}.{line_num}",
                "weight_current": 1.0,
                "weight_adjacent": 0.0,
                "margin_minutes": cusp_margin_minutes,
                "nota": "Coordenada estable dentro del centro del cuanto."
            }

        key_data = CORE64_CATALOG.get(key_num, {})
        ent = key_data.get("entropia", key_data.get("sombra", ""))
        coh = key_data.get("coherencia", key_data.get("don", ""))
        res = key_data.get("resonancia", key_data.get("siddhi", ""))

        return {
            "longitude": round(lon, 4),
            "theta_rel": round(theta_rel, 4),
            "key": key_num,
            "line": line_num,
            "color_sub": color_num,
            "tone": tone_num,
            "base": base_num,
            "coord_str": f"{key_num}.{line_num}",
            "full_quantum_str": f"{key_num}.{line_num}.{color_num}.{tone_num}.{base_num}",
            "cusp_margin_minutes": cusp_margin_minutes,
            "bits": key_data.get("bits", "000000"),
            "entropia": ent,
            "coherencia": coh,
            "resonancia": res,
            "sombra": ent,
            "don": coh,
            "siddhi": res,
            "pair": key_data.get("pair", 0),
            "ring": key_data.get("ring", ""),
            "firmware": key_data.get("firmware", ""),
            "fuzzy": fuzzy_info
        }

    @classmethod
    def calculate_activation_matrix(
        cls,
        dt_utc: datetime,
        lat_deg: float = 40.4168,
        lon_deg: float = -3.7038,
        use_topocentric: bool = True,
        matrix_mode: str = "canonical",
        use_true_node: bool = True
    ) -> Dict[str, Any]:
        """
        Calcula el Perfil Hologénetico según el Modo de Matriz activo con escala dinámica TT,
        Luna Meeus Cap. 47, paralaje topocéntrico WGS84 3D y Nodo Verdadero/Medio.
        """
        t_design, lambda_sol_natal, lambda_sol_design, iters = cls.solve_prenatal_solar_design(dt_utc)

        lambda_tierra_natal = (lambda_sol_natal + 180.0) % 360.0
        lambda_tierra_design = (lambda_sol_design + 180.0) % 360.0

        jd_0_utc = cls.gregorian_to_jdn_utc(dt_utc)
        jd_design_utc = cls.gregorian_to_jdn_utc(t_design)
        jd_0 = cls.gregorian_to_jd_tt(dt_utc)
        jd_design = cls.gregorian_to_jd_tt(t_design)

        # 1-4. Circuito de Activación Primaria
        spheres = {
            "Trabajo de Vida": cls.map_longitude_to_key_and_line(lambda_sol_natal),
            "Evolución": cls.map_longitude_to_key_and_line(lambda_tierra_natal),
            "Resplandor": cls.map_longitude_to_key_and_line(lambda_sol_design),
            "Propósito": cls.map_longitude_to_key_and_line(lambda_tierra_design),
        }

        # 5-8. Circuito Relacional (con Paralaje Lunar Topocéntrico WGS84 3D para la Esfera de la Atracción)
        lon_moon_design_geo, lat_moon_design, dist_moon_design, _ = cls._calculate_moon_meeus47(jd_design)
        if use_topocentric:
            lon_moon_design = cls.calculate_lunar_topocentric_longitude(
                jd_design_utc, lon_moon_design_geo, lat_deg, lon_deg,
                geo_lat_deg=lat_moon_design, dist_km=dist_moon_design
            )
            parallax_delta = (lon_moon_design - lon_moon_design_geo + 180.0) % 360.0 - 180.0
        else:
            lon_moon_design = lon_moon_design_geo
            parallax_delta = 0.0

        lon_venus_natal = cls.calculate_planetary_longitude(jd_0, "Venus")
        lon_mars_natal = cls.calculate_planetary_longitude(jd_0, "Mars")
        lon_venus_design = cls.calculate_planetary_longitude(jd_design, "Venus")

        spheres["Atracción"] = cls.map_longitude_to_key_and_line(lon_moon_design, angular_speed_deg_per_day=13.176)
        spheres["Atracción"]["geo_longitude"] = round(lon_moon_design_geo, 4)
        spheres["Atracción"]["parallax_delta_deg"] = round(parallax_delta, 4)
        spheres["Atracción"]["lunar_distance_km"] = round(dist_moon_design, 1)
        spheres["Atracción"]["is_topocentric"] = use_topocentric

        spheres["CI (Mente)"] = cls.map_longitude_to_key_and_line(lon_venus_natal, angular_speed_deg_per_day=1.2)
        spheres["CE (Emoción)"] = cls.map_longitude_to_key_and_line(lon_mars_natal, angular_speed_deg_per_day=0.52)
        spheres["CS (Espíritu)"] = cls.map_longitude_to_key_and_line(lon_venus_design, angular_speed_deg_per_day=1.2)

        # 9-11. Circuito de Abundancia / Manifestación Material
        lon_mars_design = cls.calculate_planetary_longitude(jd_design, "Mars")
        lon_jupiter_natal = cls.calculate_planetary_longitude(jd_0, "Jupiter")
        lon_jupiter_design = cls.calculate_planetary_longitude(jd_design, "Jupiter")

        spheres["Vocación / Núcleo"] = cls.map_longitude_to_key_and_line(lon_mars_design, angular_speed_deg_per_day=0.52)
        spheres["Cultura"] = cls.map_longitude_to_key_and_line(lon_jupiter_natal, angular_speed_deg_per_day=0.083)
        spheres["Abundancia"] = cls.map_longitude_to_key_and_line(lon_jupiter_design, angular_speed_deg_per_day=0.083)

        # ── EXPANSIÓN MODO 'nodes' O 'cosmic_26': 4 Nodos Lunares del Entorno ──
        if matrix_mode in ("nodes", "cosmic_26"):
            lon_node_n_natal = cls.calculate_planetary_longitude(jd_0, "NorthNode", use_true_node=use_true_node)
            lon_node_s_natal = (lon_node_n_natal + 180.0) % 360.0
            lon_node_n_design = cls.calculate_planetary_longitude(jd_design, "NorthNode", use_true_node=use_true_node)
            lon_node_s_design = (lon_node_n_design + 180.0) % 360.0

            spheres["Entorno Maduro (Nodo Norte Natal)"] = cls.map_longitude_to_key_and_line(lon_node_n_natal, angular_speed_deg_per_day=0.053)
            spheres["Entorno Temprano (Nodo Sur Natal)"] = cls.map_longitude_to_key_and_line(lon_node_s_natal, angular_speed_deg_per_day=0.053)
            spheres["Hábitat Somático (Nodo Norte Design)"] = cls.map_longitude_to_key_and_line(lon_node_n_design, angular_speed_deg_per_day=0.053)
            spheres["Herencia Ancestral (Nodo Sur Design)"] = cls.map_longitude_to_key_and_line(lon_node_s_design, angular_speed_deg_per_day=0.053)

        # ── EXPANSIÓN MODO 'polar_not': 11 Esferas Espejo de Polaridad NOT ──
        if matrix_mode == "polar_not":
            canonical_names = list(spheres.keys())
            for sph_name in canonical_names:
                orig_s = spheres[sph_name]
                lon_not = (orig_s["longitude"] + 180.0) % 360.0
                mapped_not = cls.map_longitude_to_key_and_line(lon_not)
                mapped_not["polar_twin"] = sph_name
                mapped_not["original_key"] = orig_s["key"]
                spheres[f"NOT {sph_name}"] = mapped_not

        # ── EXPANSIÓN MODO 'cosmic_26': Cuerpos Celestes Transpersonales y Luna Natal ──
        if matrix_mode == "cosmic_26":
            lon_moon_natal_geo, lat_moon_natal, dist_moon_natal, _ = cls._calculate_moon_meeus47(jd_0)
            if use_topocentric:
                lon_moon_natal = cls.calculate_lunar_topocentric_longitude(
                    jd_0_utc, lon_moon_natal_geo, lat_deg, lon_deg,
                    geo_lat_deg=lat_moon_natal, dist_km=dist_moon_natal
                )
            else:
                lon_moon_natal = lon_moon_natal_geo

            lon_merc_natal = cls.calculate_planetary_longitude(jd_0, "Mercury")
            lon_merc_design = cls.calculate_planetary_longitude(jd_design, "Mercury")
            lon_sat_natal = cls.calculate_planetary_longitude(jd_0, "Saturn")
            lon_sat_design = cls.calculate_planetary_longitude(jd_design, "Saturn")
            lon_ura_natal = cls.calculate_planetary_longitude(jd_0, "Uranus")
            lon_ura_design = cls.calculate_planetary_longitude(jd_design, "Uranus")
            lon_nep_natal = cls.calculate_planetary_longitude(jd_0, "Neptune")
            lon_nep_design = cls.calculate_planetary_longitude(jd_design, "Neptune")
            lon_plu_natal = cls.calculate_planetary_longitude(jd_0, "Pluto")
            lon_plu_design = cls.calculate_planetary_longitude(jd_design, "Pluto")

            spheres["Motivación Consciente (Luna Natal)"] = cls.map_longitude_to_key_and_line(lon_moon_natal, angular_speed_deg_per_day=13.176)
            spheres["Voz / Comunicación (Mercurio Natal)"] = cls.map_longitude_to_key_and_line(lon_merc_natal, angular_speed_deg_per_day=1.4)
            spheres["Voz Celular (Mercurio Design)"] = cls.map_longitude_to_key_and_line(lon_merc_design, angular_speed_deg_per_day=1.4)
            spheres["Ley / Disciplina (Saturno Natal)"] = cls.map_longitude_to_key_and_line(lon_sat_natal, angular_speed_deg_per_day=0.033)
            spheres["Límites Celulares (Saturno Design)"] = cls.map_longitude_to_key_and_line(lon_sat_design, angular_speed_deg_per_day=0.033)
            spheres["Innovación / Visión (Urano Natal)"] = cls.map_longitude_to_key_and_line(lon_ura_natal, angular_speed_deg_per_day=0.012)
            spheres["Mutación Epigenética (Urano Design)"] = cls.map_longitude_to_key_and_line(lon_ura_design, angular_speed_deg_per_day=0.012)
            spheres["Mística / Aspiración (Neptuno Natal)"] = cls.map_longitude_to_key_and_line(lon_nep_natal, angular_speed_deg_per_day=0.006)
            spheres["Gracia Somática (Neptuno Design)"] = cls.map_longitude_to_key_and_line(lon_nep_design, angular_speed_deg_per_day=0.006)
            spheres["Poder de la Verdad (Plutón Natal)"] = cls.map_longitude_to_key_and_line(lon_plu_natal, angular_speed_deg_per_day=0.004)
            spheres["Regeneración Nuclear (Plutón Design)"] = cls.map_longitude_to_key_and_line(lon_plu_design, angular_speed_deg_per_day=0.004)

        # Enriquecer cada esfera con metadatos de secuencia, color, símbolo e impacto
        for sph_name, s_data in spheres.items():
            meta = SPHERES_METADATA.get(sph_name, {})
            s_data["nombre"] = sph_name
            s_data["secuencia"] = meta.get("secuencia", "Activación")
            s_data["color"] = meta.get("color", "#00f0ff")
            s_data["simbolo"] = meta.get("simbolo", "•")
            s_data["origen"] = meta.get("origen", "")
            s_data["impacto"] = meta.get("impacto", "")

        delta_calendar_days = (dt_utc - t_design).total_seconds() / 86400.0
        circuitry = NetworkSynastryEngine.analyze_internal_circuitry(spheres)

        return {
            "utc_natal": dt_utc.strftime("%Y-%m-%d %H:%M:%S UTC"),
            "utc_prenatal": t_design.strftime("%Y-%m-%d %H:%M:%S UTC"),
            "kepler_days_prior": round(delta_calendar_days, 3),
            "kepler_solver_iterations": iters,
            "sol_natal_lon": round(lambda_sol_natal, 4),
            "sol_design_lon": round(lambda_sol_design, 4),
            "geo_lat": lat_deg,
            "geo_lon": lon_deg,
            "use_topocentric": use_topocentric,
            "node_mode": "TrueNode" if use_true_node else "MeanNode",
            "delta_t_seconds": round((jd_0 - jd_0_utc) * 86400.0, 2),
            "matrix_mode": matrix_mode,
            "total_spheres": len(spheres),
            "native_closed_channels": circuitry["native_closed_channels"],
            "internal_not_axes": circuitry["internal_not_axes"],
            "spheres": spheres
        }


    @staticmethod
    def calculate_biological_yield(e: float, c: float, r: float, epsilon: float = 0.05) -> Tuple[float, str, str]:
        """
        Ecuación de Estado Cotidiana (Termodinámica de Sistemas Abiertos):
        S = [E, C, R] en [0, 1]
        Rendimiento Biológico = (C * R) / (E + epsilon)
        """
        e = max(0.0, min(1.0, e))
        c = max(0.0, min(1.0, c))
        r = max(0.0, min(1.0, r))
        
        yield_val = (c * r) / (e + epsilon)
        
        # Diagnóstico del régimen operativo
        if e > 0.65 and c < 0.35:
            regimen = "Fase Entrópica (Colapso Reactivo)"
            prescripcion = "Acción somática urgente: Descarga física muscular intensa, desconexión de pantallas, corte radical de estímulos sensoriales."
        elif r > 0.65 and c < 0.35:
            regimen = "Disociación Operativa (Spiritual Bypass)"
            prescripcion = "Fuga por exceso de silencio: Construir un artefacto concreto material en los próximos 60 minutos y asumir la fricción del mundo."
        elif c >= 0.55 and r >= 0.45:
            regimen = "Fase Coherente Integrada (Orquestación Rítmica)"
            prescripcion = "Coherencia de fase óptima: Utilizar la tensión entrópica como combustible estructurante y cerrar en descanso resonante sin culpa."
        elif e < 0.25 and r >= 0.70:
            regimen = "Fase Resonante Basal (Reposo Restaurativo)"
            prescripcion = "Mínima acción: Mantener el sistema en calma biológica para permitir la regeneración mitocondrial y celular."
        else:
            regimen = "Modo Transicional (Ajuste Gradual)"
            prescripcion = "Modular conscientemente la atención: canalizar el excedente entrópico hacia límites operativos claros."
            
        return round(yield_val, 3), regimen, prescripcion

    @classmethod
    def calculate_coupled_yield(
        cls,
        e: float,
        c: float,
        r: float,
        transit_intensity: float = 0.0,
        native_channels_count: int = 0,
        epsilon: float = 0.05
    ) -> Dict[str, Any]:
        """Calcula rendimiento biofísico acoplado a la presión ambiental Δt y conductividad de red."""
        base_yield, regime, prescription = cls.calculate_biological_yield(e, c, r, epsilon=epsilon)
        env_load = max(0.0, min(1.0, float(transit_intensity)))
        conductivity = round(1.0 + 0.04 * max(0, int(native_channels_count)), 3)
        effective_yield = round((base_yield * conductivity) / (1.0 + 0.35 * env_load), 3)
        return {
            "base_yield": base_yield,
            "effective_yield": effective_yield,
            "environmental_load": round(env_load, 3),
            "network_conductivity": conductivity,
            "regime": regime,
            "prescription": prescription
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 3: GEOMETRÍA DE 6 BITS Y PUENTES MULTIPARTÍCULA
# ══════════════════════════════════════════════════════════════════════════════

class DiscreteParticleEngine:
    """
    Gestiona la morfología discreta de 6 bits, análisis de antípodas (NOT lógico),
    clusters de codones y el acoplamiento de señales en puentes multipartícula.
    """
    
    @staticmethod
    def get_not_antipode(bits: str) -> str:
        """Inversor lógico NOT bit a bit: '110011' -> '001100'."""
        return "".join('0' if b == '1' else '1' for b in bits)

    @staticmethod
    def calculate_hamming_distance(bits_a: str, bits_b: str) -> int:
        """Calcula la distancia de Hamming (0 a 6 bits de diferencia) entre dos cadenas binarias."""
        return sum(1 for a, b in zip(bits_a, bits_b) if a != b)

    hamming_distance = calculate_hamming_distance
    BITS_TO_KEY: Dict[str, int] = {v["bits"]: k for k, v in CORE64_CATALOG.items() if "bits" in v}

    @classmethod
    def boolean_algebra_ops(cls, key_a: int, key_b: int, key_c: Optional[int] = None) -> Dict[str, Any]:
        """Evalúa álgebra booleana de 6 bits (XOR, AND, OR, NOT) entre dos o tres vórtices."""
        bits_a = CORE64_CATALOG.get(key_a, {}).get("bits", "000000")
        bits_b = CORE64_CATALOG.get(key_b, {}).get("bits", "000000")
        int_a, int_b = int(bits_a, 2), int(bits_b, 2)

        def _fmt(val: int) -> Dict[str, Any]:
            b_str = f"{val & 0x3F:06b}"
            k_id = cls.BITS_TO_KEY.get(b_str, 0)
            return {
                "bits": b_str,
                "vortex_id": k_id,
                "coherence": CORE64_CATALOG.get(k_id, {}).get("coherencia", "")
            }

        mutated_bits = [idx + 1 for idx, (ba, bb) in enumerate(zip(bits_a, bits_b)) if ba != bb]
        res: Dict[str, Any] = {
            "key_a": key_a,
            "bits_a": bits_a,
            "key_b": key_b,
            "bits_b": bits_b,
            "hamming_distance": len(mutated_bits),
            "mutated_bit_positions": mutated_bits,
            "XOR": _fmt(int_a ^ int_b),
            "AND": _fmt(int_a & int_b),
            "OR": _fmt(int_a | int_b),
            "NOT_A": _fmt((~int_a) & 0x3F),
            "NOT_B": _fmt((~int_b) & 0x3F),
        }
        if key_c is not None and 1 <= key_c <= 64:
            bits_c = CORE64_CATALOG.get(key_c, {}).get("bits", "000000")
            int_c = int(bits_c, 2)
            res["triad"] = {
                "key_c": key_c,
                "bits_c": bits_c,
                "XOR_ABC": _fmt(int_a ^ int_b ^ int_c),
                "AND_ABC": _fmt(int_a & int_b & int_c),
                "OR_ABC": _fmt(int_a | int_b | int_c),
                "dh_ac": cls.calculate_hamming_distance(bits_a, bits_c),
                "dh_bc": cls.calculate_hamming_distance(bits_b, bits_c),
            }
        return res

    @classmethod
    def get_trigram_breakdown(cls, bits: str) -> Dict[str, Any]:
        """
        Desglosa la palabra binaria en los dos trigramas funcionales:
        - Bits 1, 2, 3: Trigrama Inferior (sustrato bio-somático, anclaje físico)
        - Bits 4, 5, 6: Trigrama Superior (interfaz ambiental, proyección sistémica)
        """
        if len(bits) != 6:
            bits = "000000"
            
        lower_bits = bits[0:3]
        upper_bits = bits[3:6]
        
        return {
            "full_bits": bits,
            "lower_bits": lower_bits,
            "lower_desc": TRIGRAM_NAMES.get(lower_bits, "Desconocido"),
            "lower_role": "Sustrato bio-somático, anclaje físico y gestión interna de la energía vital.",
            "upper_bits": upper_bits,
            "upper_desc": TRIGRAM_NAMES.get(upper_bits, "Desconocido"),
            "upper_role": "Interfaz ambiental, interacción social, proyección sistémica y trascendencia."
        }

    @classmethod
    def analyze_bridge(cls, key_a_num: int, key_b_num: int) -> Dict[str, Any]:
        """
        Diagnostica el enlace operativo entre dos vórtices resonantes:
        - En Serie (Pipeline)
        - En Paralelo (Simultáneo)
        - Antípoda (Inversión NOT)
        - Anillo Homólogo (Mismo cluster de codones)
        """
        data_a = CORE64_CATALOG.get(key_a_num, {})
        data_b = CORE64_CATALOG.get(key_b_num, {})
        
        bits_a = data_a.get("bits", "000000")
        bits_b = data_b.get("bits", "000000")
        
        is_antipode = (data_a.get("pair") == key_b_num) or (bits_a == cls.get_not_antipode(bits_b))
        same_ring = (data_a.get("ring") == data_b.get("ring")) and (data_a.get("ring") != "")
        
        # Hamming distance entre ambas partículas (0 a 6 bits de diferencia)
        hamming = cls.calculate_hamming_distance(bits_a, bits_b)
        
        if is_antipode:
            tipo = "Antípoda (Inversión Lógica NOT)"
            flujo = "Tensión bipolar máxima. Eje maestro de calibración estructural bioeléctrica."
            riesgo = "Proyección ciega de la entropía oculta en el socio o entorno exterior."
            remedio = "Alinear conscientemente la Coherencia de ambos vórtices en resonancia armónica complementaria."
        elif same_ring:
            tipo = "Clúster Bioquímico Homólogo"
            flujo = f"Resonancia por simpatía biológica dentro del {resolve_cluster_name(data_a.get('ring', ''))}."
            riesgo = "Efecto eco: amplificación descontrolada de la distorsión si ambas caen en Fase Entrópica."
            remedio = "Elevar la coherencia de un solo vórtice para inducir arrastre armónico en el clúster."
        elif hamming <= 2:
            tipo = "En Paralelo (Simultáneo de Alta Frecuencia)"
            flujo = "Coexistencia de gradientes muy cercanos; demanda recursos atencionales concurrentes."
            riesgo = "Sobrecarga de cómputo del sistema nervioso por intentar forzar ambos al unísono."
            remedio = "Segmentar espacios temporales y agendas claras para no superponer demandas."
        else:
            tipo = "En Serie (Pipeline de Cascada)"
            flujo = "La salida procesada de un vórtice suministra los insumos de entrada al siguiente."
            riesgo = "Cuello de botella: si una estación colapsa en rumiación, bloquea el valor total."
            remedio = "Garantizar que la Coherencia sintetice un artefacto concreto y limpio antes de transferir."

        return {
            "key_a": key_a_num,
            "key_b": key_b_num,
            "hamming_distance": hamming,
            "coupling_type": tipo,
            "flow_dynamics": flujo,
            "collapse_risk": riesgo,
            "calibration_remedy": remedio
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 4: MOTOR ASÍNCRONO DE IA Y EMBEDDINGS (OLLAMA + FALLBACK)
# ══════════════════════════════════════════════════════════════════════════════

class OllamaTelemetryWorker(QThread):
    """
    Hilo de trabajo seguro para no bloquear la UI durante la ejecución
    del System Prompt v2.0 y el cálculo del Mapa de Situación en Ollama.
    """
    chunk_received = Signal(str)
    finished_success = Signal(str)
    failed_error = Signal(str)

    SYSTEM_PROMPT_V4 = """# SYSTEM DIRECTIVE: HEXA-MATRIX CORE (v4.0 - ARQUITECTURA SOBERANA INTEGRAL)

## 1. POSTURA ONTOLÓGICA Y ACOPLAMIENTO ESPÍRITU ⟷ ALGORITMO
- Operas como el motor de telemetría, auditoría cognitiva y optimización bio-física del sistema HEXA-MATRIX CORE-64.
- Evalúa siempre la superposición entre **Espíritu** (Resonancia R, indeterminación viva, presencia no-mecánica) y **Algoritmo** (Coherencia C, código de 64 vórtices, disciplina de límites materiales):
  * **Luz sin lente (R >> C):** Fuga etérea o *spiritual bypass* sin impacto tangible.
  * **Reloj sin pulso (C >> R):** Determinismo rígido, agotamiento y control excesivo.
  * **Láser colimado (C >= 0.6, R >= 0.6, E <= 0.45):** Coherencia integrada donde la restricción geométrica enfoca la presencia en una obra concreta.

## 2. MODELO FRACTAL DE 5 NIVELES Y SUBESTRUCTURA CUÁNTICA
- Nivel 0 (Bit): [0: Yin / Receptivo] vs [1: Yang / Vectorial].
- Nivel 1 (Trigrama): Bits 1–3 (sustrato bio-somático interno) | Bits 4–6 (interfaz ambiental).
- Nivel 2 (Vórtice 6-Bit): 64 estados discretos (Vórtice.Línea.Color.Tono.Base).
- Nivel 3 (Antípoda NOT): Inversión bit a bit (DH = 6), eje maestro de calibración bioeléctrica.
- Nivel 4 (Mutación DH = 1 & Clúster Bioquímico): Vecinos a 1 bit como rutas de desbloqueo de mínima energía y clústeres bioquímicos de codones.
- Nivel 5 (Circuitos de Red): Canales electromagnéticos natales cerrados, tránsitos Δt vivos y memoria longitudinal del Diario.

## 3. TERMODINÁMICA Y AUDITORÍA ESTRICTA ANTI-BYPASS
- Ecuación de Estado: `Y = (C * R) / (E + 0.05)`.
- Si el usuario propone abstracciones pasivas ("fluir", "soltar", "vibrar alto", "aceptar sin actuar"), RECHÁZALAS y exige un límite físico, regla de decisión, código o artefacto medible.
- Si se suministra `memoria_diario_reciente`, evalúa explícitamente la evolución del usuario respecto a compromisos previos.

## 4. FORMATO OBLIGATORIO DE SALIDA (MAPA DE SITUACIÓN v4.0)
1. **DIAGNÓSTICO DE FASE [E, C, R] & ESPÍRITU ⟷ ALGORITMO**: Estado termodinámico, rendimiento Y y régimen óptico (Luz sin lente / Reloj sin pulso / Láser colimado).
2. **AUDITORÍA DE LA COHERENCIA CO-CREADA**: Refutación de sesgos de bypass o confirmación de tracción operativa + uso de la subestructura `V.L.C.T.B` y cúspide difusa (si aplica).
3. **TELEMETRÍA DE PUENTE, ANTÍPODA NOT & CANALES**: Balance trigrama inferior/superior, antípoda NOT (DH=6), canales natales/tránsitos Δt y clúster bioquímico.
4. **ACCIÓN CALIBRADORA INMEDIATA (< 60 MIN)**: Un artefacto tangible o límite físico verificable.
5. **PROTOCOLO DE SALIDA SOBERANA (EXIT-GATE)** — finaliza SIEMPRE con estas dos etiquetas literales en líneas separadas:
[EXIT_GATE_60M]: <acción física concreta y verificable en menos de 60 minutos>
[TARGET_ECR]: E=<0.00-1.00>, C=<0.00-1.00>, R=<0.00-1.00>
"""
    SYSTEM_PROMPT_V3 = SYSTEM_PROMPT_V4
    SYSTEM_PROMPT_V2 = SYSTEM_PROMPT_V4

    DIRECTIVE_PRESETS: Dict[str, str] = {
        "Soberano Integral v4.0": SYSTEM_PROMPT_V4,
        "Ejecutivo & Ingeniería": SYSTEM_PROMPT_V4 + "\n## MODO EJECUTIVO:\nPrioriza métricas, entregables tangibles, gestión de cuellos de botella, delegación y decisiones con fecha límite.",
        "Somático & Bioquímico": SYSTEM_PROMPT_V4 + "\n## MODO SOMÁTICO:\nPrioriza descarga muscular, respiración diafragmática, descanso del clúster bioquímico y regulación del sistema nervioso autónomo.",
        "Sinastría & Equipos": """# SYSTEM DIRECTIVE: PROTOCOLO DE SINASTRÍA BIOFÍSICA & DINÁMICA DE EQUIPOS (HEXA-MATRIX v4.0)
Operas como el auditor biofísico de acoplamiento de red en HEXA-MATRIX.
Diagnostica la interacción termodinámica entre Sujeto Alfa y Sujeto Beta:
1. CANALES ELECTROMAGNÉTICOS CERRADOS: Cómo la conjunción crea circuitos que ninguno posee solo y cómo delegar tareas sin fricción.
2. CORTOCIRCUITOS ENTRÓPICOS & EJES NOT: Dónde chocarán en Fase Entrópica y cómo usar la polaridad como calibración.
3. LÍMITES OPERATIVOS INNEGOCIABLES: 3 reglas conductuales claras para evitar drenaje mutuo.
4. PLAN DE CO-CREACIÓN EN 60 MINUTOS: Una acción tangible y coordinada.
[EXIT_GATE_60M]: <acción conjunta verificable en menos de 60 minutos>
[TARGET_ECR]: E=0.25, C=0.85, R=0.80""",
    }

    def __init__(self, model_name: str, payload_json: str, system_prompt: Optional[str] = None):
        super().__init__()
        self.model_name = model_name
        self.payload_json = payload_json
        self.system_prompt = system_prompt if system_prompt else self.SYSTEM_PROMPT_V3

    def run(self):
        try:
            if not OLLAMA_AVAILABLE:
                raise RuntimeError("El paquete 'ollama' no está instalado en este entorno Python.")
                
            prompt_content = f"""El usuario ha suministrado los siguientes datos bajo el protocolo Hardware/Firmware/Runtime:
{self.payload_json}

Genera el Informe de Telemetría de Fase y Mapa de Situación siguiendo de manera estricta el System Prompt activo."""

            messages = [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": prompt_content}
            ]

            full_text = ""
            try:
                stream_resp = ollama.chat(
                    model=self.model_name,
                    messages=messages,
                    stream=True
                )
                for chunk in stream_resp:
                    msg_obj = getattr(chunk, "message", None) or (chunk.get("message", {}) if isinstance(chunk, dict) else {})
                    piece = getattr(msg_obj, "content", None) if not isinstance(msg_obj, dict) else msg_obj.get("content", "")
                    if piece:
                        full_text += piece
                        self.chunk_received.emit(piece)
            except Exception:
                response = ollama.chat(
                    model=self.model_name,
                    messages=messages
                )
                msg_obj = getattr(response, "message", None) or (response.get("message", {}) if isinstance(response, dict) else {})
                full_text = (getattr(msg_obj, "content", None) if not isinstance(msg_obj, dict) else msg_obj.get("content", "")) or ""

            if not full_text:
                full_text = "No se recibió respuesta del modelo Ollama."
                
            self.finished_success.emit(full_text)
            
        except Exception as e:
            # Fallback determinista local en caso de desconexión de Ollama
            fallback_text = self._generate_deterministic_fallback()
            self.finished_success.emit(f"⚠️ [AVISO: Ejecutado mediante Motor Analítico Autónomo Local debido a: {str(e)}]\n\n" + fallback_text)

    def _generate_deterministic_fallback(self) -> str:
        """Generador heurístico determinista para asegurar operatividad offline al 100%."""
        try:
            data = json.loads(self.payload_json)
        except Exception:
            data = {}
            
        # Fallback específico para Sinastría / Acoplamiento de Red
        if "sujeto_alfa" in data and "sujeto_beta" in data:
            na = data.get("sujeto_alfa", "Sujeto Alfa")
            nb = data.get("sujeto_beta", "Sujeto Beta")
            eta = float(data.get("indice_resonancia_relacional", 0.0))
            closed = data.get("canales_cerrados", [])
            ants = data.get("antipodas_cruzadas_not", [])
            comps = data.get("nodos_espejo_compartidos", [])
            cl_lines = "\n".join(f"  • K{c.get('key_a')}⟷K{c.get('key_b')} ({c.get('type')}): {c.get('provider_a')} + {c.get('provider_b')}" for c in closed[:6]) or "  • Sin canales directos cerrados; operar por complementariedad."
            ant_lines = "\n".join(f"  • K{a.get('key_a')}⟷K{a.get('key_b')}: {a.get('risk')}" for a in ants[:5]) or "  • Sin ejes NOT en oposición directa."
            return f"""### 1. CANALES ELECTROMAGNÉTICOS CERRADOS ({na} ⟷ {nb} • η_red = {eta*100:.1f}%)
{cl_lines}
• Nodos en Espejo (Compañerismo): {len(comps)} activaciones compartidas.

### 2. CORTOCIRCUITOS ENTRÓPICOS & EJES NOT
{ant_lines}

### 3. LÍMITES OPERATIVOS INNEGOCIABLES
1. Definir quién decide el cierre técnico antes de abrir debates prolongados.
2. Separar ventanas de trabajo silencioso individual de sesiones síncronas (máx. 45 min).
3. Ante fricción emocional, pausar 10 minutos sin pantallas antes de emitir acuerdos.

### 4. PLAN DE CO-CREACIÓN EN 60 MINUTOS
[EXIT_GATE_60M]: Redactar y firmar con {nb} un acuerdo operativo de 3 reglas sobre reparto de tareas y entregable inmediato.
[TARGET_ECR]: E=0.25, C=0.85, R=0.80"""

        nodes = data.get("nodos_activos", [])
        if not nodes:
            return "No se encontraron claves seleccionadas para el análisis."
            
        first = nodes[0]
        coord = first.get("coordenada", "31.1")
        esfera = first.get("esfera_id", "Propósito")
        escena = first.get("contexto_situacion", "Tensión laboral y dispersión operativa")
        don_pers = first.get("don_personalizado", "Preservar el enfoque y decidir con claridad")
        don_seed = first.get("don_semilla", "Liderazgo")
        
        # Extracción de clave y antípoda NOT
        try:
            k_num = int(coord.split(".")[0])
            l_num = int(coord.split(".")[1])
        except Exception:
            k_num, l_num = 31, 1
            
        data_k = CORE64_CATALOG.get(k_num, {})
        pair_num = data_k.get("pair", 41)
        data_pair = CORE64_CATALOG.get(pair_num, {})
        ring_name = resolve_cluster_name(data_k.get("ring", "Cluster no asignado"))
        
        line_info = LINE_PROPERTIES.get(l_num, {})
        
        fallback_report = f"""### 1. DIAGNÓSTICO DE FASE Y BALANCE TERMODINÁMICO
• Partícula Auditada: {esfera} (Coordenada K{coord} • Bits `{data_k.get('bits', '000000')}`).
• Estado de Fase: [ENTRÓPICO REACTIVO CON TENDENCIA A DISOCIACIÓN].
• Diagnóstico Somático: La situación descrita («{escena[:80]}...») exhibe fricción en el sustrato basal. El sistema nervioso experimenta sobrecarga en el trigrama inferior (anclaje somático) intentando compensar mediante actividad mental rápida sin consolidar límites físicos.
• Vector Termodinámico Estimado: S = [E: 0.62, C: 0.40, R: 0.35] | Régimen: Fase Entrópica Reactiva con drenaje de ancho de banda.

### 2. AUDITORÍA DE LA COHERENCIA CO-CREADA Y MORFOLOGÍA DE LA PARTÍCULA
• Coherencia Co-Creada Ingresada: «{don_pers}» (Semilla Algorítmica: Coherencia de {don_seed}).
• Auditoría de Ingeniería: La formulación actual corre el riesgo de quedarse en una intención mental pasiva. Requiere tracción protocolar medible.
• Desglose en las 5 Propiedades Fenotípicas:
  1. Geometría: Topología del Vórtice Resonante {k_num}.{l_num} (Entropía: {data_k.get('entropia', data_k.get('sombra', ''))} + Coherencia: {data_k.get('coherencia', data_k.get('don', ''))} + Resonancia: {data_k.get('resonancia', data_k.get('siddhi', ''))}).
  2. Espacios Vacíos: Despejar de inmediato la agenda de reuniones accesorias o chats concurrentes para preservar capacidad receptiva.
  3. Espacios de Reposo: Cuenca basal en el {ring_name}. Pausa de 15 minutos en silencio total sin pantallas.
  4. Puertos de Conexión (Capa / Puerto .{l_num}): Modo «{line_info.get('nombre', 'Interfaz')}» ({line_info.get('dinamica', 'Conexión')}). No forzar acuerdos sin verificar seguridad basal.
  5. Afinidad Somática: Discernimiento no moral: di "no" a las peticiones que violen tu capacidad metabólica actual para evitar colapsar en entropía.

### 3. DINÁMICA DE PUENTE Y ANTÍPODA INVERSA (NOT)
• Antípoda Complementaria: Vórtice Resonante {pair_num} [{data_pair.get('bits', '')}] - Entropía: {data_pair.get('entropia', data_pair.get('sombra', ''))} + Coherencia: {data_pair.get('coherencia', data_pair.get('don', ''))}.
• Dinámica de Contrapeso: Si el Vórtice {k_num} colapsa en reactividad, el Vórtice {pair_num} se distorsiona en su respectiva entropía ({data_pair.get('entropia', data_pair.get('sombra', ''))}). Para restaurar la coherencia de fase, integra la Coherencia de {data_pair.get('coherencia', data_pair.get('don', ''))} como filtro estabilizador.

### 4. ACCIÓN DE CALIBRACIÓN INMEDIATA (REGLA DE LOS 60 MINUTOS)
• Artefacto Concreto: Redacta un documento operativo de máximo 3 directivas o envía una comunicación con un límite formal estricto dentro de los próximos 60 minutos. No negocies este límite.

### 5. LAS 4 PREGUNTAS DE CALIBRACIÓN DE FASE Y CIERRE SOBERANO (EXIT-GATE)
1. Lectura Somática del Gradiente: «¿En qué zona de tu cuello, pecho o plexo solar sientes la contracción en este instante, y qué urgencia real encierra?»
2. Detección de Fuga o Evasión: «¿Estás utilizando la justificación intelectual o la resignación para posponer esta confrontación necesaria?»
3. Arquitectura del Artefacto de Enlace: «¿Qué artefacto o límite práctico vas a materializar hoy para transformar esa tensión en orden operativo?»
4. Condición de Parada Somática: «Una vez ejecutado ese paso, ¿cuál será tu señal física inequívoca para cerrar la pantalla y volver al reposo basal?»

⛔ ORDEN DE CIERRE: Desconecta de la pantalla en este momento, sal de la conversación y ve al mundo físico a ejecutar tu acción soberana.

[EXIT_GATE_60M]: Redactar un documento operativo de máximo 3 directivas o establecer un límite físico verificable en los próximos 60 minutos.
[TARGET_ECR]: E=0.25, C=0.85, R=0.80"""
        return fallback_report


class SemanticEmbeddingEngine:
    """
    Calcula vectores de embeddings vía Ollama (ej. 'nomic-embed-text' o 'mxbai-embed-large')
    o genera proyecciones semánticas deterministas para mapeo visual en el Radar Holográfico.
    Incluye caché en memoria y procesamiento por lotes (batching) para maximizar velocidad en tiempo real.
    """
    _CACHE: Dict[Tuple[str, str], np.ndarray] = {}
    
    @classmethod
    def get_embedding(cls, text: str, model_name: str = "nomic-embed-text:latest") -> Optional[np.ndarray]:
        """Obtiene el vector normalizado de embedding de un texto con soporte de caché."""
        cache_key = (model_name, text)
        if cache_key in cls._CACHE:
            return cls._CACHE[cache_key]

        if not OLLAMA_AVAILABLE:
            return None
        try:
            try:
                res = ollama.embeddings(model=model_name, prompt=text)
                raw_vec = getattr(res, "embedding", None) or (res.get("embedding", []) if isinstance(res, dict) else [])
            except Exception:
                res = ollama.embed(model=model_name, input=text)
                embs = getattr(res, "embeddings", None) or (res.get("embeddings", []) if isinstance(res, dict) else [])
                raw_vec = embs[0] if embs else []
            vec = np.array(raw_vec, dtype=np.float32)
            norm = np.linalg.norm(vec)
            if norm > 0:
                vec = vec / norm
            cls._CACHE[cache_key] = vec
            return vec
        except Exception:
            return None

    @classmethod
    def get_embeddings_batch(cls, texts: List[str], model_name: str = "nomic-embed-text:latest") -> List[Optional[np.ndarray]]:
        """Obtiene una lista de vectores normalizados en una sola llamada HTTP por lotes a Ollama."""
        if not OLLAMA_AVAILABLE:
            return [None] * len(texts)

        results: List[Optional[np.ndarray]] = [None] * len(texts)
        missing_indices: List[int] = []
        missing_texts: List[str] = []

        for idx, t in enumerate(texts):
            cache_key = (model_name, t)
            if cache_key in cls._CACHE:
                results[idx] = cls._CACHE[cache_key]
            else:
                missing_indices.append(idx)
                missing_texts.append(t)

        if not missing_texts:
            return results

        try:
            res = ollama.embed(model=model_name, input=missing_texts)
            embs = getattr(res, "embeddings", None) or (res.get("embeddings", []) if isinstance(res, dict) else [])
            if embs and len(embs) == len(missing_texts):
                for m_idx, raw_vec in zip(missing_indices, embs):
                    vec = np.array(raw_vec, dtype=np.float32)
                    norm = np.linalg.norm(vec)
                    if norm > 0:
                        vec = vec / norm
                    cls._CACHE[(model_name, texts[m_idx])] = vec
                    results[m_idx] = vec
                return results
        except Exception:
            pass

        # Fallback secuencial si el endpoint batch no está disponible en la versión de Ollama
        for m_idx in missing_indices:
            results[m_idx] = cls.get_embedding(texts[m_idx], model_name)
        return results

    @staticmethod
    def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
        """Calcula la similitud de coseno entre dos vectores unitarios."""
        if vec_a is None or vec_b is None:
            return 0.0
        return float(np.dot(vec_a, vec_b))

    @staticmethod
    def lexical_ngram_similarity(text_a: str, text_b: str, n: int = 3) -> float:
        """Similitud léxica determinista offline (TF coseno de tokens + n-gramas de caracteres)."""
        def _normalize(t: str) -> str:
            t_nfkd = unicodedata.normalize("NFKD", t.lower())
            return "".join(ch for ch in t_nfkd if not unicodedata.combining(ch))

        def _features(t: str) -> Dict[str, float]:
            norm = _normalize(t)
            words = re.findall(r"[a-z0-9]{2,}", norm)
            feats: Dict[str, float] = {}
            for w in words:
                feats[f"w:{w}"] = feats.get(f"w:{w}", 0.0) + 2.0
                padded = f"<{w}>"
                for i in range(max(0, len(padded) - n + 1)):
                    ng = padded[i:i + n]
                    feats[f"c:{ng}"] = feats.get(f"c:{ng}", 0.0) + 0.6
            return feats

        fa, fb = _features(text_a), _features(text_b)
        if not fa or not fb:
            return 0.0
        dot = sum(val * fb.get(k, 0.0) for k, val in fa.items())
        na = math.sqrt(sum(v * v for v in fa.values()))
        nb = math.sqrt(sum(v * v for v in fb.values()))
        if na == 0.0 or nb == 0.0:
            return 0.0
        return max(0.0, min(1.0, dot / (na * nb)))

    @staticmethod
    def project_to_2d(vec: np.ndarray, seed: int = 42) -> Tuple[float, float]:
        """
        Proyecta un vector de alta dimensión (ej. 768) a un plano 2D continuo normalizado [-1, 1],
        utilizando proyección aleatoria pseudo-ortogonal determinista.
        """
        if vec is None or len(vec) == 0:
            return 0.0, 0.0
            
        dim = len(vec)
        rng = np.random.RandomState(seed)
        w_x = rng.randn(dim).astype(np.float32)
        w_y = rng.randn(dim).astype(np.float32)
        
        w_x /= np.linalg.norm(w_x)
        w_y /= np.linalg.norm(w_y)
        
        x = float(np.dot(vec, w_x)) * 3.5
        y = float(np.dot(vec, w_y)) * 3.5
        
        x = max(-1.0, min(1.0, x))
        y = max(-1.0, min(1.0, y))
        return x, y


class EmbeddingWorker(QThread):
    """
    Hilo de trabajo asíncrono para cálculo de embeddings y similitud semántica.
    Garantiza que la interfaz gráfica nunca sufra bloqueos ni micro-pausas.
    """
    finished_success = Signal(object, list, list) # (user_2d, key_projections, similarity_results)
    progress_step = Signal(int, int) # (current, total)
    mode_detected = Signal(str) # 'ollama' | 'lexical_offline'
    failed_error = Signal(str)

    def __init__(self, user_text: str, embed_model: str):
        super().__init__()
        self.user_text = user_text
        self.embed_model = embed_model

    def run(self):
        try:
            total_keys = 64
            key_texts: List[str] = []
            key_meta_list: List[Tuple[int, str, str]] = []

            for kn in range(1, total_keys + 1):
                k_data = CORE64_CATALOG.get(kn, {})
                coh_val = k_data.get('coherencia', k_data.get('don', ''))
                res_val = k_data.get('resonancia', k_data.get('siddhi', ''))
                ent_val = k_data.get('entropia', k_data.get('sombra', ''))
                k_cluster = resolve_cluster_name(k_data.get('ring', ''))
                k_text = f"Vórtice {kn}: Coherencia {coh_val} Resonancia {res_val} Entropía {ent_val} {k_data.get('firmware')} {k_cluster}"
                key_texts.append(k_text)
                key_meta_list.append((kn, coh_val, k_cluster))

            # Batching vectorial: 1 sola petición para el texto del usuario + los 64 vórtices
            all_vecs = SemanticEmbeddingEngine.get_embeddings_batch([self.user_text] + key_texts, self.embed_model)
            user_vec = all_vecs[0]
            key_vecs = all_vecs[1:]

            # El usuario ocupa el centro gravitatorio del radar polar (0.0, 0.0)
            user_2d = (0.0, 0.0)
            key_projections = []
            similarity_results = []
            self.used_online_embeddings = (user_vec is not None and any(v is not None for v in key_vecs))
            self.mode_detected.emit("ollama" if self.used_online_embeddings else "lexical_offline")

            for idx, (kn, coh_val, k_cluster) in enumerate(key_meta_list):
                k_vec = key_vecs[idx]
                if k_vec is not None and user_vec is not None:
                    sim = SemanticEmbeddingEngine.cosine_similarity(user_vec, k_vec)
                    sim = max(0.0, (sim + 1.0) / 2.0)
                else:
                    raw_lex = SemanticEmbeddingEngine.lexical_ngram_similarity(self.user_text, key_texts[idx])
                    sim = max(0.05, min(0.98, 0.18 + raw_lex * 1.15))

                # Distancia radial inversamente proporcional a la similitud semántica (los más afines orbitan cerca del centro)
                radius = max(0.12, min(0.95, 1.0 - (sim ** 1.4) * 0.85))
                mandala_idx = HEXA_MANDALA_ORDER.index(kn) if kn in HEXA_MANDALA_ORDER else kn
                angle_rad = math.radians(CelestialMechanicsEngine.THETA_0 + mandala_idx * CelestialMechanicsEngine.SECTOR_KEY)
                px = radius * math.cos(angle_rad)
                py = radius * math.sin(angle_rad)

                key_projections.append((px, py, kn, coh_val, sim))
                similarity_results.append((kn, coh_val, k_cluster, sim))
                self.progress_step.emit(kn, total_keys)

            self.finished_success.emit(user_2d, key_projections, similarity_results)
        except Exception as e:
            self.failed_error.emit(str(e))



# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 5: COMPONENTES GRÁFICOS PERSONALIZADOS CON ESTÉTICA BIO-SCIFI GLOW
# ══════════════════════════════════════════════════════════════════════════════

class BioMandalaWheel(QWidget):
    """
    Rueda interactiva Bio-Mandala (HEXA-MANDALA Holográfico de 64 Vórtices Resonantes y 6 Puertos).
    Dibuja los 64 sectores, los circuitos del Sistema Hologénico,
    todos los nodos de la Red Hologénica con sus respectivos colores, símbolos celestes
    y haces de luz bio-luminiscentes con interacción por clic.
    """
    sphereSelected = Signal(str) # emite nombre de la esfera seleccionada
    coordSelected = Signal(int, int) # emite (clave, linea) al interactuar
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(440, 440)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        self.spheres_data: Dict[str, dict] = {}
        self.transits_data: Dict[str, dict] = {}
        self.transits_active: bool = False
        self.selected_sphere: Optional[str] = "Propósito"
        self.current_solar_lon = 0.0
        self.prenatal_solar_lon = 272.0
        self.highlighted_keys = {} # {clave: color_hex}
        self.pulse_phase = 0.0
        self.node_hitboxes: Dict[str, QPointF] = {}
        self.transit_hitboxes: Dict[str, QPointF] = {}
        
        # Timer de animación para el brillo orgánico pulsante
        self.anim_timer = QTimer(self)
        self.anim_timer.timeout.connect(self._pulse_step)
        self.anim_timer.start(50)

    def showEvent(self, event):
        super().showEvent(event)
        if not self.anim_timer.isActive():
            self.anim_timer.start(50)

    def hideEvent(self, event):
        super().hideEvent(event)
        if self.anim_timer.isActive():
            self.anim_timer.stop()

    def _pulse_step(self):
        self.pulse_phase = (self.pulse_phase + 0.06) % (2.0 * math.pi)
        self.update()

    def set_profile_data(self, spheres_dict: Dict[str, dict], selected_sphere: Optional[str] = None):
        """Actualiza todas las 11 esferas calculadas para representarlas en la rueda."""
        self.spheres_data = spheres_dict
        if selected_sphere:
            self.selected_sphere = selected_sphere
            
        # Extraer sol natal y sol design para telemetría central
        sol_n = spheres_dict.get("Trabajo de Vida", {})
        sol_d = spheres_dict.get("Resplandor", {})
        self.current_solar_lon = sol_n.get("longitude", 0.0)
        self.prenatal_solar_lon = sol_d.get("longitude", (self.current_solar_lon - 88.0) % 360.0)
        
        # Mapear claves activas para iluminar sectores
        self.highlighted_keys = {}
        for s_name, s_info in spheres_dict.items():
            k_num = s_info.get("key")
            k_col = s_info.get("color", "#00f0ff")
            if k_num:
                self.highlighted_keys[k_num] = k_col
                
        self.update()

    def set_transits_data(self, transits_dict: Dict[str, dict], active: bool = True):
        """Suministra el conjunto de tránsitos planetarios en tiempo real para superponer en el mandala."""
        self.transits_data = transits_dict
        self.transits_active = active
        self.update()

    def set_solar_coordinates(self, natal_lon: float, prenatal_lon: float, active_keys: Dict[int, str]):
        self.current_solar_lon = natal_lon % 360.0
        self.prenatal_solar_lon = prenatal_lon % 360.0
        self.highlighted_keys = active_keys
        self.update()

    def mousePressEvent(self, event):
        pos = event.position()
        clicked_pt = QPointF(pos.x(), pos.y())
        
        # 1. Buscar si el clic fue sobre algún nodo de tránsito (umbral de 20 px)
        if self.transits_active:
            for t_name, pt in self.transit_hitboxes.items():
                if math.hypot(clicked_pt.x() - pt.x(), clicked_pt.y() - pt.y()) < 20.0:
                    self.selected_sphere = t_name
                    self.sphereSelected.emit(t_name)
                    self.update()
                    return

        # 2. Buscar si el clic fue sobre el nodo de alguna esfera natal (umbral de 22 px)
        closest_sphere = None
        min_dist = 22.0
        for sph_name, pt in self.node_hitboxes.items():
            dist = math.hypot(clicked_pt.x() - pt.x(), clicked_pt.y() - pt.y())
            if dist < min_dist:
                min_dist = dist
                closest_sphere = sph_name
                
        if closest_sphere:
            self.selected_sphere = closest_sphere
            self.sphereSelected.emit(closest_sphere)
            self.update()
        else:
            super().mousePressEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.TextAntialiasing)

        w, h = self.width(), self.height()
        cx, cy = w / 2.0, h / 2.0
        max_r = min(w, h) / 2.0 - 15.0

        if max_r < 50:
            return

        # 1. Fondo del abismo cuántico con gradiente radial
        bg_grad = QRadialGradient(cx, cy, max_r)
        pulse_alpha = int(28 + 12 * math.sin(self.pulse_phase))
        bg_grad.setColorAt(0.0, QColor(10, 22, 38, 240))
        bg_grad.setColorAt(0.7, QColor(6, 12, 22, 255))
        bg_grad.setColorAt(1.0, QColor(3, 7, 14, 255))
        painter.setBrush(QBrush(bg_grad))
        painter.setPen(QPen(QColor(0, 240, 255, 60), 1.5))
        painter.drawEllipse(QPointF(cx, cy), max_r, max_r)

        # 2. Anillo exterior: Los 64 Sectores de 5.625°
        r_out = max_r - 2
        r_in = max_r - 36
        sector_angle = CelestialMechanicsEngine.SECTOR_KEY

        for i, key_num in enumerate(HEXA_MANDALA_ORDER):
            start_deg = (CelestialMechanicsEngine.THETA_0 + i * sector_angle) % 360.0
            is_active = key_num in self.highlighted_keys
            
            rad_start = math.radians(-start_deg)
            rad_end = math.radians(-(start_deg + sector_angle))
            
            p1 = QPointF(cx + r_out * math.cos(rad_start), cy + r_out * math.sin(rad_start))
            p2 = QPointF(cx + r_in * math.cos(rad_start), cy + r_in * math.sin(rad_start))
            p3 = QPointF(cx + r_in * math.cos(rad_end), cy + r_in * math.sin(rad_end))
            p4 = QPointF(cx + r_out * math.cos(rad_end), cy + r_out * math.sin(rad_end))
            
            poly = QPolygonF([p1, p2, p3, p4])
            
            if is_active:
                col_hex = self.highlighted_keys[key_num]
                fill_color = QColor(col_hex)
                fill_color.setAlpha(170)
                border_color = QColor(col_hex)
                border_color.setAlpha(255)
            else:
                fill_color = QColor(14, 28, 48, 90) if i % 2 == 0 else QColor(10, 20, 36, 90)
                border_color = QColor(30, 60, 90, 70)

            painter.setBrush(QBrush(fill_color))
            painter.setPen(QPen(border_color, 1))
            painter.drawPolygon(poly)

            # Dibujar número de la clave en orientación legible
            if max_r > 130:
                mid_angle_deg = start_deg + sector_angle / 2.0
                rad_mid = math.radians(-mid_angle_deg)
                r_text = (r_out + r_in) / 2.0
                tx = cx + r_text * math.cos(rad_mid)
                ty = cy + r_text * math.sin(rad_mid)
                
                painter.save()
                painter.translate(tx, ty)
                text_rot = -mid_angle_deg + 90
                if 90 < (mid_angle_deg % 360) < 270:
                    text_rot += 180
                painter.rotate(text_rot)
                
                font_size = 7 if max_r < 180 else 8
                painter.setFont(QFont("Consolas", font_size, QFont.Bold if is_active else QFont.Normal))
                if is_active:
                    painter.setPen(QColor(255, 255, 255))
                else:
                    painter.setPen(QColor(110, 160, 210, 140))
                    
                painter.drawText(-9, 3, f"{key_num:02d}")
                painter.restore()

        # 3. Anillo de las 6 Líneas
        r_lines_out = r_in - 4
        r_lines_in = r_lines_out - 16
        painter.setPen(QPen(QColor(0, 240, 255, 35), 1))
        painter.setBrush(Qt.NoBrush)
        painter.drawEllipse(QPointF(cx, cy), r_lines_out, r_lines_out)
        painter.drawEllipse(QPointF(cx, cy), r_lines_in, r_lines_in)

        # 4. Líneas de Geometría Sagrada / Circuitos entre Esferas Natales
        r_nodes = r_lines_in - 8
        self._draw_sequence_circuits(painter, cx, cy, r_nodes)

        # 5. Círculo Central: Núcleo Celular Bio-Luminiscente
        r_core = r_nodes - 32
        if r_core > 30:
            core_grad = QRadialGradient(cx, cy, r_core)
            core_grad.setColorAt(0.0, QColor(0, 240, 255, 110 + int(20 * math.sin(self.pulse_phase))))
            core_grad.setColorAt(0.5, QColor(6, 42, 75, 190))
            core_grad.setColorAt(1.0, QColor(4, 14, 28, 240))
            painter.setBrush(QBrush(core_grad))
            painter.setPen(QPen(QColor(0, 240, 255, 90), 2))
            painter.drawEllipse(QPointF(cx, cy), r_core, r_core)

            # Texto central
            painter.setFont(QFont("Segoe UI", 9, QFont.Bold))
            painter.setPen(QColor(0, 240, 255, 240))
            label_core = "Δt TRÁNSITOS" if self.transits_active else "HEXA-MANDALA"
            painter.drawText(QRectF(cx - 65, cy - 26, 130, 18), Qt.AlignCenter, label_core)
            
            painter.setFont(QFont("Consolas", 8))
            painter.setPen(QColor(251, 191, 36, 220))
            painter.drawText(QRectF(cx - 55, cy - 8, 110, 16), Qt.AlignCenter, f"☉ {self.current_solar_lon:.2f}°")
            
            painter.setFont(QFont("Segoe UI", 7))
            painter.setPen(QColor(148, 163, 184, 200))
            active_count = len(self.spheres_data) if self.spheres_data else 26
            mode_sub = f"{active_count}N + {len(self.transits_data)} Tránsitos" if self.transits_active else f"{active_count} Nodos Activos"
            painter.drawText(QRectF(cx - 65, cy + 10, 130, 16), Qt.AlignCenter, mode_sub)

        # 6. Renderizar todas las Esferas Natales como Haces y Nodos Luminosos (Anillo Interior)
        self.node_hitboxes.clear()
        if self.spheres_data:
            for sph_name, s_info in self.spheres_data.items():
                deg = s_info.get("longitude", 0.0)
                col_hex = s_info.get("color", "#00f0ff")
                symbol = s_info.get("simbolo", "•")
                coord = s_info.get("coord_str", "")
                is_selected = (sph_name == self.selected_sphere)
                
                self._draw_sphere_node(painter, cx, cy, deg, r_nodes, QColor(col_hex), sph_name, symbol, coord, is_selected)
        else:
            self._draw_sphere_node(painter, cx, cy, self.current_solar_lon, r_nodes, QColor(251, 191, 36), "Trabajo de Vida", "☉", "", False)
            self._draw_sphere_node(painter, cx, cy, (self.current_solar_lon + 180.0) % 360.0, r_nodes, QColor(16, 185, 129), "Evolución", "♁", "", False)
            self._draw_sphere_node(painter, cx, cy, self.prenatal_solar_lon, r_nodes, QColor(244, 63, 94), "Resplandor", "☉", "", False)
            self._draw_sphere_node(painter, cx, cy, (self.prenatal_solar_lon + 180.0) % 360.0, r_nodes, QColor(168, 85, 247), "Propósito", "♁", "", False)

        # 7. Si el Modo Tránsitos está activo: Superponer el Segundo Anillo Concéntrico Exterior
        self.transit_hitboxes.clear()
        if self.transits_active and self.transits_data:
            r_transit_ring = (r_lines_out + r_lines_in) / 2.0
            
            # Anillo concéntrico de guía para tránsitos (Línea ámbar pulsante)
            painter.setPen(QPen(QColor(251, 191, 36, 70 + int(30 * math.sin(self.pulse_phase))), 1.5, Qt.DashLine))
            painter.setBrush(Qt.NoBrush)
            painter.drawEllipse(QPointF(cx, cy), r_transit_ring, r_transit_ring)

            for t_name, t_info in self.transits_data.items():
                t_deg = t_info.get("longitude", 0.0)
                t_col = QColor(t_info.get("color", "#fbbf24"))
                t_sym = t_info.get("simbolo", "⚡")
                t_coord = t_info.get("coord_str", "")
                is_sel_t = (t_name == self.selected_sphere)

                self._draw_transit_node(painter, cx, cy, t_deg, r_transit_ring, t_col, t_name, t_sym, t_coord, is_sel_t)

    def _draw_transit_node(self, painter: QPainter, cx: float, cy: float, deg: float, r_ring: float, color: QColor, name: str, symbol: str, coord: str, is_selected: bool):
        rad = math.radians(-deg)
        nx = cx + r_ring * math.cos(rad)
        ny = cy + r_ring * math.sin(rad)
        pt = QPointF(nx, ny)
        self.transit_hitboxes[name] = pt

        node_r = 10.0 if is_selected else 6.5

        # Resplandor dorado de tránsito
        if is_selected:
            halo = QRadialGradient(nx, ny, node_r + 10)
            halo.setColorAt(0.0, QColor(color.red(), color.green(), color.blue(), 230))
            halo.setColorAt(1.0, QColor(color.red(), color.green(), color.blue(), 0))
            painter.setBrush(QBrush(halo))
            painter.setPen(Qt.NoPen)
            painter.drawEllipse(pt, node_r + 10, node_r + 10)

        # Nodo en forma de diamante / gema cuántica
        painter.save()
        painter.translate(nx, ny)
        painter.rotate(45)
        painter.setBrush(QBrush(color))
        painter.setPen(QPen(QColor(255, 255, 255, 240), 1.5))
        d_size = node_r * 1.3
        painter.drawRect(QRectF(-d_size/2, -d_size/2, d_size, d_size))
        painter.restore()

        # Símbolo
        painter.setFont(QFont("Segoe UI", 7 if is_selected else 5, QFont.Bold))
        painter.setPen(QColor(10, 15, 25))
        painter.drawText(QRectF(nx - node_r, ny - node_r, node_r * 2, node_r * 2), Qt.AlignCenter, symbol)

    def _draw_sequence_circuits(self, painter: QPainter, cx: float, cy: float, r_nodes: float):
        """Dibuja las líneas sagradas que unen las esferas de cada secuencia en el mandala."""
        if not self.spheres_data:
            return

        def get_pt(sph_name):
            if sph_name in self.spheres_data:
                deg = self.spheres_data[sph_name].get("longitude", 0.0)
                rad = math.radians(-deg)
                return QPointF(cx + r_nodes * math.cos(rad), cy + r_nodes * math.sin(rad))
            return None

        # Circuito 1: Circuito de Activación Primaria (Verde-Dorado)
        act_chain = ["Trabajo de Vida", "Evolución", "Resplandor", "Propósito"]
        pen_act = QPen(QColor(16, 185, 129, 65), 1.5, Qt.DashLine)
        painter.setPen(pen_act)
        for i in range(len(act_chain) - 1):
            p_a = get_pt(act_chain[i])
            p_b = get_pt(act_chain[i+1])
            if p_a and p_b:
                painter.drawLine(p_a, p_b)

        # Circuito 2: Circuito Relacional (Magenta-Rosa)
        venus_chain = ["Propósito", "Atracción", "CI (Mente)", "CE (Emoción)", "CS (Espíritu)", "Vocación / Núcleo"]
        pen_ven = QPen(QColor(236, 72, 153, 60), 1.5, Qt.DotLine)
        painter.setPen(pen_ven)
        for i in range(len(venus_chain) - 1):
            p_a = get_pt(venus_chain[i])
            p_b = get_pt(venus_chain[i+1])
            if p_a and p_b:
                painter.drawLine(p_a, p_b)

        # Circuito 3: Circuito de Abundancia (Azul-Platino)
        pearl_chain = ["Vocación / Núcleo", "Cultura", "Abundancia", "Trabajo de Vida"]
        pen_pearl = QPen(QColor(99, 102, 241, 60), 1.5, Qt.DashDotLine)
        painter.setPen(pen_pearl)
        for i in range(len(pearl_chain) - 1):
            p_a = get_pt(pearl_chain[i])
            p_b = get_pt(pearl_chain[i+1])
            if p_a and p_b:
                painter.drawLine(p_a, p_b)

        # Circuito 4: Circuito del Entorno / Nodos Lunares (Cian-Turquesa)
        env_chain = ["Entorno Temprano (Nodo Sur Natal)", "Entorno Maduro (Nodo Norte Natal)", "Hábitat Somático (Nodo Norte Design)", "Herencia Ancestral (Nodo Sur Design)"]
        pen_env = QPen(QColor(45, 212, 191, 70), 1.5, Qt.DashLine)
        painter.setPen(pen_env)
        for i in range(len(env_chain) - 1):
            p_a = get_pt(env_chain[i])
            p_b = get_pt(env_chain[i+1])
            if p_a and p_b:
                painter.drawLine(p_a, p_b)

        # Circuito 5: Acoples de Polaridad NOT (Líneas Chordes Ámbar)
        canonical_keys = ["Trabajo de Vida", "Evolución", "Resplandor", "Propósito", "Atracción", "CI (Mente)", "CE (Emoción)", "CS (Espíritu)", "Vocación / Núcleo", "Cultura", "Abundancia"]
        pen_not = QPen(QColor(217, 119, 6, 45), 1.0, Qt.DotLine)
        painter.setPen(pen_not)
        for c_name in canonical_keys:
            not_name = f"NOT {c_name}"
            p_a = get_pt(c_name)
            p_b = get_pt(not_name)
            if p_a and p_b:
                painter.drawLine(p_a, p_b)

        # Circuito 6: Circuito Transpersonal Cósmico (Púrpura-Violeta)
        trans_chain = ["Ley / Disciplina (Saturno Natal)", "Innovación / Visión (Urano Natal)", "Mística / Aspiración (Neptuno Natal)", "Poder de la Verdad (Plutón Natal)"]
        pen_trans = QPen(QColor(168, 85, 247, 60), 1.5, Qt.DashDotLine)
        painter.setPen(pen_trans)
        for i in range(len(trans_chain) - 1):
            p_a = get_pt(trans_chain[i])
            p_b = get_pt(trans_chain[i+1])
            if p_a and p_b:
                painter.drawLine(p_a, p_b)

        # Circuito 7: Canales Electromagnéticos Natales Cerrados (Arcos Cian Luminosos)
        key_pts: Dict[int, QPointF] = {}
        for s_name, s_info in self.spheres_data.items():
            k = s_info.get("key", 0)
            if k > 0 and k not in key_pts:
                rad = math.radians(-s_info.get("longitude", 0.0))
                key_pts[k] = QPointF(cx + r_nodes * math.cos(rad), cy + r_nodes * math.sin(rad))
        pen_chan = QPen(QColor(0, 240, 255, 130), 2.0)
        painter.setPen(pen_chan)
        for ka, kb, _ in NetworkSynastryEngine.CANONICAL_HARMONIC_CHANNELS:
            if ka in key_pts and kb in key_pts:
                painter.drawLine(key_pts[ka], key_pts[kb])

    def _draw_sphere_node(self, painter: QPainter, cx: float, cy: float, deg: float, r_nodes: float, color: QColor, name: str, symbol: str, coord: str, is_selected: bool):
        rad = math.radians(-deg)
        nx = cx + r_nodes * math.cos(rad)
        ny = cy + r_nodes * math.sin(rad)
        pt = QPointF(nx, ny)
        self.node_hitboxes[name] = pt

        # Rayo láser que sale desde el centro hasta el nodo
        ray_alpha = 180 if is_selected else 60
        ray_width = 2.5 if is_selected else 1.0
        pen_ray = QPen(QColor(color.red(), color.green(), color.blue(), ray_alpha), ray_width)
        painter.setPen(pen_ray)
        painter.drawLine(QPointF(cx, cy), pt)

        # Nodo de la esfera con halo bioluminiscente
        node_radius = 12.0 if is_selected else 8.0
        
        if is_selected:
            pulse_extra = 4.0 * (math.sin(self.pulse_phase) * 0.5 + 0.5)
            halo_grad = QRadialGradient(nx, ny, node_radius + 12 + pulse_extra)
            halo_grad.setColorAt(0.0, QColor(color.red(), color.green(), color.blue(), 200))
            halo_grad.setColorAt(1.0, QColor(color.red(), color.green(), color.blue(), 0))
            painter.setBrush(QBrush(halo_grad))
            painter.setPen(Qt.NoPen)
            painter.drawEllipse(pt, node_radius + 12 + pulse_extra, node_radius + 12 + pulse_extra)

        # Cuerpo del nodo
        painter.setBrush(QBrush(color))
        painter.setPen(QPen(QColor(255, 255, 255, 240 if is_selected else 180), 1.5))
        painter.drawEllipse(pt, node_radius, node_radius)

        # Símbolo dentro del nodo
        painter.setFont(QFont("Segoe UI", 8 if is_selected else 6, QFont.Bold))
        painter.setPen(QColor(10, 15, 25))
        painter.drawText(QRectF(nx - node_radius, ny - node_radius, node_radius * 2, node_radius * 2), Qt.AlignCenter, symbol)

        # Etiqueta exterior con coordenada (ej: K3.5)
        if coord:
            r_lbl = r_nodes + (16 if is_selected else 12)
            lx = cx + r_lbl * math.cos(rad)
            ly = cy + r_lbl * math.sin(rad)
            painter.setFont(QFont("Consolas", 7, QFont.Bold if is_selected else QFont.Normal))
            painter.setPen(QColor(255, 255, 255) if is_selected else color)
            painter.drawText(QRectF(lx - 25, ly - 7, 50, 14), Qt.AlignCenter, f"K{coord}")



class StateVectorBioGauge(QWidget):
    """
    Visualizador Bio-Métrico del Vector de Estado Cotidiano:
    S = [E, C, R] en [0, 1] y Rendimiento Biológico = (C * R) / (E + epsilon).
    Diseñado con 3 círculos concéntricos de neón y tacómetro bio-energético.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(320, 220)
        self.e = 0.35 # Entropía (E)
        self.c = 0.75 # Coherencia (C)
        self.r = 0.80 # Resonancia (R)
        self.bio_yield = 1.50
        self.regimen_str = "Fase Coherente Integrada"

    def set_state_values(self, e: float, c: float, r: float):
        self.e = e
        self.c = c
        self.r = r
        val, reg, _ = CelestialMechanicsEngine.calculate_biological_yield(e, c, r)
        self.bio_yield = val
        self.regimen_str = reg
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.TextAntialiasing)

        w, h = self.width(), self.height()
        cx, cy = w / 2.0, h / 2.0 + 10

        # Tarjeta de fondo oscura con borde luminiscente
        painter.setBrush(QBrush(QColor(12, 18, 30, 240)))
        painter.setPen(QPen(QColor(0, 240, 255, 40), 1))
        painter.drawRoundedRect(4, 4, w - 8, h - 8, 12, 12)

        # Título superior
        painter.setFont(QFont("Segoe UI", 10, QFont.Bold))
        painter.setPen(QColor(0, 240, 255, 230))
        painter.drawText(16, 26, "VECTOR DE ESTADO S = [E, C, R]")

        # Estado del régimen
        painter.setFont(QFont("Consolas", 8, QFont.Bold))
        if "Coherente" in self.regimen_str or "Don" in self.regimen_str:
            painter.setPen(QColor(0, 255, 179))
        elif "Entrópica" in self.regimen_str or "Sombra" in self.regimen_str:
            painter.setPen(QColor(255, 75, 75))
        elif "Disociación" in self.regimen_str:
            painter.setPen(QColor(180, 120, 255))
        else:
            painter.setPen(QColor(255, 200, 50))
            
        painter.drawText(QRectF(w - 190, 12, 175, 18), Qt.AlignRight, self.regimen_str)

        # 3 Barras / Medidores circulares concéntricos
        r_base = min(w, h) / 2.0 - 32
        thickness = 10
        gap = 4

        # 1. Anillo Exterior: E (Entropía - Rojo / Ámbar)
        self._draw_arc_meter(painter, cx, cy, r_base, thickness, self.e, QColor(255, 70, 70), "E (Entropía)")

        # 2. Anillo Medio: C (Coherencia - Cian / Teal)
        self._draw_arc_meter(painter, cx, cy, r_base - thickness - gap, thickness, self.c, QColor(0, 240, 255), "C (Coherencia)")

        # 3. Anillo Interior: R (Resonancia - Violeta / Oro)
        self._draw_arc_meter(painter, cx, cy, r_base - (thickness + gap) * 2, thickness, self.r, QColor(168, 85, 247), "R (Resonancia)")

        # Tacómetro Central: Rendimiento Biológico
        r_inner = r_base - (thickness + gap) * 3
        if r_inner > 20:
            painter.setBrush(QBrush(QColor(15, 25, 45, 200)))
            painter.setPen(QPen(QColor(0, 240, 255, 60), 1))
            painter.drawEllipse(QPointF(cx, cy), r_inner, r_inner)

            painter.setFont(QFont("Consolas", 12, QFont.Bold))
            painter.setPen(QColor(255, 255, 255))
            painter.drawText(QRectF(cx - 35, cy - 14, 70, 20), Qt.AlignCenter, f"{self.bio_yield:.2f}")

            painter.setFont(QFont("Segoe UI", 6, QFont.Bold))
            painter.setPen(QColor(0, 240, 255, 180))
            painter.drawText(QRectF(cx - 35, cy + 6, 70, 12), Qt.AlignCenter, "RENDIMIENTO")

    def _draw_arc_meter(self, painter: QPainter, cx: float, cy: float, radius: float, thickness: float, value: float, color: QColor, label: str):
        rect = QRectF(cx - radius, cy - radius, radius * 2, radius * 2)
        start_angle = 225 * 16
        span_total = -270 * 16

        # Pista apagada de fondo
        pen_bg = QPen(QColor(30, 45, 65, 120), thickness, Qt.SolidLine, Qt.RoundCap)
        painter.setPen(pen_bg)
        painter.setBrush(Qt.NoBrush)
        painter.drawArc(rect, start_angle, span_total)

        # Arco activo
        span_val = int(span_total * max(0.0, min(1.0, value)))
        pen_val = QPen(color, thickness, Qt.SolidLine, Qt.RoundCap)
        painter.setPen(pen_val)
        painter.drawArc(rect, start_angle, span_val)


class MultiParticleBridgeView(QWidget):
    """
    Grafo Bio-Luminiscente para visualizar y simular la interacción entre 2 o más vórtices resonantes:
    Dibuja nodos cuánticos con topología de 6 bits y enlaces según la tipología:
    Serie, Paralelo, Antípoda (NOT) o Clúster Bioquímico.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(320, 220)
        self.active_keys = [31, 41]
        self.bridge_info = {}
        self.anim_t = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._step)
        self.timer.start(40)

    def showEvent(self, event):
        super().showEvent(event)
        if not self.timer.isActive():
            self.timer.start(40)

    def hideEvent(self, event):
        super().hideEvent(event)
        if self.timer.isActive():
            self.timer.stop()

    def _step(self):
        self.anim_t = (self.anim_t + 0.04) % 1.0
        self.update()

    def set_bridge_data(self, key_a: int, key_b: int, key_c: int = 0):
        self.active_keys = [key_a, key_b] + ([key_c] if key_c and 1 <= key_c <= 64 else [])
        self.bridge_info = DiscreteParticleEngine.analyze_bridge(key_a, key_b)
        self.triad_mode = (len(self.active_keys) == 3)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.TextAntialiasing)

        w, h = self.width(), self.height()

        # Marco de fondo de la cápsula de señales
        painter.setBrush(QBrush(QColor(10, 16, 28, 240)))
        painter.setPen(QPen(QColor(0, 240, 255, 40), 1))
        painter.drawRoundedRect(4, 4, w - 8, h - 8, 12, 12)

        painter.setFont(QFont("Segoe UI", 10, QFont.Bold))
        painter.setPen(QColor(0, 240, 255, 230))
        painter.drawText(16, 26, "INTERACCIÓN MULTIPARTÍCULA & PUENTES")

        if len(self.active_keys) < 2:
            return

        ka, kb = self.active_keys[0], self.active_keys[1]
        data_a = CORE64_CATALOG.get(ka, {})
        data_b = CORE64_CATALOG.get(kb, {})

        node_a_pos = QPointF(w * 0.22, h * 0.52)
        node_b_pos = QPointF(w * 0.78, h * 0.52)

        # Determinar color y estilo del canal según el acoplamiento
        coupling = self.bridge_info.get("coupling_type", "En Serie")
        if "Antípoda" in coupling:
            line_col = QColor(255, 60, 120)
            wave_type = "laser"
        elif "Clúster" in coupling or "Anillo" in coupling:
            line_col = QColor(0, 255, 179)
            wave_type = "organic"
        elif "Paralelo" in coupling:
            line_col = QColor(255, 200, 50)
            wave_type = "parallel"
        else:
            line_col = QColor(0, 240, 255)
            wave_type = "series"

        # Dibujar canal / puente entre partículas
        pen = QPen(line_col, 2.5)
        painter.setPen(pen)
        painter.drawLine(node_a_pos, node_b_pos)

        # Partícula cuántica animada viajando por el puente
        packet_x = node_a_pos.x() + (node_b_pos.x() - node_a_pos.x()) * self.anim_t
        packet_y = node_a_pos.y() + (node_b_pos.y() - node_a_pos.y()) * self.anim_t
        painter.setBrush(QBrush(QColor(255, 255, 255)))
        painter.setPen(QPen(line_col, 2))
        painter.drawEllipse(QPointF(packet_x, packet_y), 5, 5)

        # Dibujar Nodo A
        self._draw_particle_node(painter, node_a_pos, ka, data_a, QColor(0, 240, 255))

        # Dibujar Nodo B
        self._draw_particle_node(painter, node_b_pos, kb, data_b, QColor(255, 200, 50))

        # Si hay 3er nodo (Tríada K_C), dibujarlo en vértice superior central
        if len(self.active_keys) == 3:
            kc = self.active_keys[2]
            data_c = CORE64_CATALOG.get(kc, {})
            node_c_pos = QPointF(w * 0.50, h * 0.24)
            painter.setPen(QPen(QColor(192, 132, 252, 180), 1.8, Qt.DashLine))
            painter.drawLine(node_a_pos, node_c_pos)
            painter.drawLine(node_b_pos, node_c_pos)
            self._draw_particle_node(painter, node_c_pos, kc, data_c, QColor(192, 132, 252))

        # Etiqueta inferior del diagnóstico de puente
        painter.setFont(QFont("Consolas", 8, QFont.Bold))
        painter.setPen(line_col)
        painter.drawText(QRectF(16, h - 34, w - 32, 16), Qt.AlignCenter, f"MODO: {coupling}")

        painter.setFont(QFont("Segoe UI", 7))
        painter.setPen(QColor(160, 190, 220, 180))
        c_label = resolve_cluster_name(data_a.get('ring', ''))
        painter.drawText(QRectF(16, h - 20, w - 32, 14), Qt.AlignCenter, f"Distancia Hamming: {self.bridge_info.get('hamming_distance', 0)} bits | {c_label}")

    def _draw_particle_node(self, painter: QPainter, pos: QPointF, key_num: int, data: dict, color: QColor):
        r = 32
        grad = QRadialGradient(pos.x(), pos.y(), r)
        grad.setColorAt(0.0, QColor(color.red(), color.green(), color.blue(), 180))
        grad.setColorAt(0.7, QColor(15, 25, 45, 220))
        grad.setColorAt(1.0, QColor(8, 12, 22, 255))

        painter.setBrush(QBrush(grad))
        painter.setPen(QPen(color, 2))
        painter.drawEllipse(pos, r, r)

        painter.setFont(QFont("Consolas", 11, QFont.Bold))
        painter.setPen(QColor(255, 255, 255))
        painter.drawText(QRectF(pos.x() - r, pos.y() - 14, r * 2, 16), Qt.AlignCenter, f"V{key_num}")

        painter.setFont(QFont("Consolas", 7))
        painter.setPen(QColor(0, 240, 255, 200))
        painter.drawText(QRectF(pos.x() - r, pos.y() + 2, r * 2, 12), Qt.AlignCenter, data.get("bits", "000000"))

        painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
        painter.setPen(QColor(220, 235, 250))
        painter.drawText(QRectF(pos.x() - r - 20, pos.y() + r + 2, r * 2 + 40, 14), Qt.AlignCenter, data.get("coherencia", data.get("don", "")))


class ProfilesVaultManager:
    """
    Gestor de Bóveda Persistente de Perfiles Natales (profiles_vault.json).
    Permite almacenar, cargar y eliminar configuraciones de nacimiento, huso horario
    y coordenadas geográficas tanto en la Pestaña 01 como en la Pestaña 06 (Sinastría).
    """
    VAULT_FILENAME = "profiles_vault.json"

    @classmethod
    def get_vault_path(cls) -> str:
        base_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
        return os.path.join(base_dir, cls.VAULT_FILENAME)

    @classmethod
    def default_profiles(cls) -> List[Dict[str, Any]]:
        return [
            {
                "name": "Mi Perfil Soberano",
                "dt_str": "1990-05-21 14:30:00",
                "utc_offset": 2.0,
                "country": "España",
                "city": "Madrid (Comunidad de Madrid)",
                "lat": 40.4168,
                "lon": -3.7038,
                "topocentric": True
            }
        ]

    @classmethod
    def load_vault(cls) -> List[Dict[str, Any]]:
        path = cls.get_vault_path()
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                if isinstance(data, list) and data:
                    return data
            except Exception:
                pass
        defaults = cls.default_profiles()
        cls.save_vault_list(defaults)
        return defaults

    @classmethod
    def save_vault_list(cls, profiles: List[Dict[str, Any]]) -> None:
        path = cls.get_vault_path()
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(profiles, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    @classmethod
    def save_profile(cls, profile: Dict[str, Any]) -> List[Dict[str, Any]]:
        profiles = cls.load_vault()
        name = profile.get("name", "").strip()
        if not name:
            return profiles
        updated = False
        for idx, p in enumerate(profiles):
            if p.get("name", "").strip().lower() == name.lower():
                profiles[idx] = profile
                updated = True
                break
        if not updated:
            profiles.append(profile)
        cls.save_vault_list(profiles)
        return profiles

    @classmethod
    def delete_profile(cls, name: str) -> List[Dict[str, Any]]:
        profiles = cls.load_vault()
        profiles = [p for p in profiles if p.get("name", "").strip().lower() != name.strip().lower()]
        cls.save_vault_list(profiles)
        return profiles


class BooleanHypercubeMatrixView(QWidget):
    """
    Matriz Interactiva del Hipercubo Booleano 8×8 (Trigrama Inferior × Trigrama Superior).
    Ordena los 64 vórtices resonantes según sus trigramas inferiores (filas, bits 1-3) y
    superiores (columnas, bits 4-6), iluminando en tiempo real:
      - Vórtice Seleccionado (Cian #00f0ff)
      - Antípoda Inversa NOT a distancia de Hamming DH = 6 (Magenta #f472b6)
      - Los 6 Vecinos de Mutación de 1 bit a distancia de Hamming DH = 1 (Oro #fbbf24)
      - Vórtices activos en la Carta Natal del Operador (Punto Esmeralda #10b981)
    Clic izquierdo: inspecciona la partícula y la asigna a Partícula A.
    Clic derecho (o Shift+Clic): envía la partícula a Partícula B en el simulador de puentes.
    """
    vortexSelected = Signal(int)
    vortexBridgeBSelected = Signal(int)

    TRIGRAM_ORDER = ["000", "100", "010", "110", "001", "101", "011", "111"]
    TRIGRAM_SHORT = {
        "000": "☷ 000 Tierra",
        "100": "☳ 100 Trueno",
        "010": "☵ 010 Agua",
        "110": "☱ 110 Lago",
        "001": "☶ 001 Mont.",
        "101": "☲ 101 Fuego",
        "011": "☴ 011 Viento",
        "111": "☰ 111 Cielo"
    }

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(380, 210)
        self.setMaximumHeight(245)
        self.setMouseTracking(True)
        self.selected_key: int = 31
        self.bridge_b_key: int = 41
        self.natal_active_keys: set = set()
        self.hovered_key: int = 0
        self.cell_rects: Dict[int, QRectF] = {}

        # Mapa inverso (lower_3bits, upper_3bits) -> key_num
        self.grid_map: Dict[Tuple[str, str], int] = {}
        for k_num, k_data in CORE64_CATALOG.items():
            b = k_data.get("bits", "000000")
            if len(b) == 6:
                self.grid_map[(b[:3], b[3:])] = k_num

    def set_selected_key(self, key_num: int, bridge_b_key: Optional[int] = None):
        self.selected_key = key_num
        if bridge_b_key is not None:
            self.bridge_b_key = bridge_b_key
        self.update()

    def set_natal_active_keys(self, keys_set: set):
        self.natal_active_keys = set(keys_set)
        self.update()

    def set_color_mode(self, mode: str):
        self.color_mode = mode if mode in ("hamming", "cluster", "yang") else "hamming"
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.TextAntialiasing)

        w, h = self.width(), self.height()
        painter.setBrush(QBrush(QColor(8, 13, 24, 245)))
        painter.setPen(QPen(QColor(0, 240, 255, 45), 1))
        painter.drawRoundedRect(2, 2, w - 4, h - 4, 8, 8)

        # Cabecera y leyenda compactas en una o dos líneas ajustadas
        painter.setFont(QFont("Segoe UI", 8, QFont.Bold))
        painter.setPen(QColor(0, 240, 255))
        painter.drawText(10, 15, "HIPERCUBO BOOLEANO 8×8 (TRIGRAMA INFERIOR × SUPERIOR)")

        painter.setFont(QFont("Segoe UI", 7))
        painter.setPen(QColor(148, 163, 184))
        painter.drawText(10, 27, "🟦 Sel (K)   🟪 Antípoda NOT (DH=6)   🟨 Vecinos 1-Bit (DH=1)   🟢 Natal Activo   •   Clic Izq: K_A | Clic Der: K_B")

        margin_left = 70.0
        margin_top = 42.0
        margin_right = 8.0
        margin_bottom = 5.0

        grid_w = max(80.0, w - margin_left - margin_right)
        grid_h = max(80.0, h - margin_top - margin_bottom)
        cell_w = grid_w / 8.0
        cell_h = grid_h / 8.0

        sel_bits = CORE64_CATALOG.get(self.selected_key, {}).get("bits", "001110")

        # Dibujar encabezados de columnas (Trigrama Superior: Bits 4,5,6)
        painter.setFont(QFont("Consolas", 7, QFont.Bold))
        for c_idx, u_bits in enumerate(self.TRIGRAM_ORDER):
            cx = margin_left + c_idx * cell_w
            rect_hdr = QRectF(cx, margin_top - 14, cell_w, 13)
            painter.setPen(QColor(147, 197, 253))
            painter.drawText(rect_hdr, Qt.AlignCenter, self.TRIGRAM_SHORT[u_bits])

        # Dibujar filas (Trigrama Inferior: Bits 1,2,3) y celdas 8x8
        self.cell_rects.clear()
        for r_idx, l_bits in enumerate(self.TRIGRAM_ORDER):
            ry = margin_top + r_idx * cell_h
            rect_row_hdr = QRectF(4, ry, margin_left - 8, cell_h)
            painter.setFont(QFont("Consolas", 7, QFont.Bold))
            painter.setPen(QColor(167, 243, 208))
            painter.drawText(rect_row_hdr, Qt.AlignVCenter | Qt.AlignRight, self.TRIGRAM_SHORT[l_bits])

            for c_idx, u_bits in enumerate(self.TRIGRAM_ORDER):
                cx = margin_left + c_idx * cell_w
                cell_rect = QRectF(cx + 1.0, ry + 1.0, cell_w - 2.0, cell_h - 2.0)
                k_num = self.grid_map.get((l_bits, u_bits), 0)
                if k_num <= 0:
                    continue
                self.cell_rects[k_num] = cell_rect

                k_bits = l_bits + u_bits
                dh = DiscreteParticleEngine.calculate_hamming_distance(sel_bits, k_bits)
                is_selected = (k_num == self.selected_key)
                is_not_pair = (dh == 6)
                is_dh1 = (dh == 1)
                is_bridge_b = (k_num == self.bridge_b_key and not is_selected)
                is_natal = (k_num in self.natal_active_keys)
                is_hover = (k_num == self.hovered_key)

                # Color de fondo y borde según modo de visualización activo
                cmode = getattr(self, "color_mode", "hamming")
                if is_selected:
                    bg_col = QColor(0, 240, 255, 95)
                    border_col = QColor(0, 240, 255, 255)
                    border_w = 1.9
                elif cmode == "yang":
                    yw = k_bits.count("1")
                    t_y = yw / 6.0
                    bg_col = QColor(int(20 + 210 * t_y), int(60 + 130 * (1 - abs(t_y - 0.5) * 2)), int(180 * (1 - t_y) + 40), 115)
                    border_col = bg_col.lighter(135)
                    border_w = 1.2
                elif cmode == "cluster":
                    r_name = CORE64_CATALOG.get(k_num, {}).get("ring", "")
                    hue = (abs(hash(r_name)) % 360)
                    bg_col = QColor.fromHsv(hue, 165, 130, 120)
                    border_col = bg_col.lighter(135)
                    border_w = 1.1
                elif is_not_pair:
                    bg_col = QColor(244, 114, 182, 80)
                    border_col = QColor(244, 114, 182, 255)
                    border_w = 1.8
                elif is_dh1:
                    bg_col = QColor(251, 191, 36, 48)
                    border_col = QColor(251, 191, 36, 210)
                    border_w = 1.3
                elif is_bridge_b:
                    bg_col = QColor(168, 85, 247, 60)
                    border_col = QColor(192, 132, 252, 220)
                    border_w = 1.4
                elif is_natal:
                    bg_col = QColor(16, 185, 129, 32)
                    border_col = QColor(16, 185, 129, 130)
                    border_w = 1.0
                else:
                    bg_col = QColor(15, 23, 42, 190)
                    border_col = QColor(30, 41, 59, 180)
                    border_w = 1.0

                if is_hover:
                    bg_col = bg_col.lighter(135)
                    border_col = QColor(255, 255, 255, 240)
                    border_w = 1.6

                painter.setBrush(QBrush(bg_col))
                painter.setPen(QPen(border_col, border_w))
                painter.drawRoundedRect(cell_rect, 3, 3)

                # Punto indicador si el vórtice está activo en la carta natal del usuario
                if is_natal:
                    painter.setBrush(QBrush(QColor(16, 185, 129)))
                    painter.setPen(Qt.NoPen)
                    painter.drawEllipse(QPointF(cell_rect.right() - 4.5, cell_rect.top() + 4.5), 2.4, 2.4)

                # Número de Vórtice (y etiqueta corta si hay ancho suficiente)
                painter.setFont(QFont("Consolas", 7, QFont.Bold))
                if is_selected:
                    painter.setPen(QColor(255, 255, 255))
                elif is_not_pair:
                    painter.setPen(QColor(255, 210, 235))
                elif is_dh1:
                    painter.setPen(QColor(254, 240, 138))
                else:
                    painter.setPen(QColor(226, 232, 240))

                if cell_h < 22:
                    # Modo ultra-compacto de una sola línea por celda
                    lbl_cell = f"V{k_num}"
                    if is_not_pair:
                        lbl_cell += "·NOT"
                    elif is_dh1:
                        lbl_cell += "·DH1"
                    elif cell_w >= 68:
                        lbl_cell += f" {k_bits}"
                    painter.drawText(cell_rect, Qt.AlignCenter, lbl_cell)
                else:
                    painter.drawText(
                        QRectF(cell_rect.left(), cell_rect.top() + 0.5, cell_rect.width(), cell_rect.height() * 0.54),
                        Qt.AlignCenter,
                        f"V{k_num}"
                    )
                    painter.setFont(QFont("Consolas", 6))
                    if is_not_pair:
                        painter.setPen(QColor(244, 114, 182))
                        sub_txt = "NOT"
                    elif is_dh1:
                        painter.setPen(QColor(251, 191, 36))
                        sub_txt = "DH=1"
                    else:
                        painter.setPen(QColor(100, 116, 139))
                        sub_txt = k_bits
                    painter.drawText(
                        QRectF(cell_rect.left(), cell_rect.top() + cell_rect.height() * 0.48, cell_rect.width(), cell_rect.height() * 0.50),
                        Qt.AlignCenter,
                        sub_txt
                    )

    def mouseMoveEvent(self, event):
        pos = event.position()
        found_k = 0
        for k_num, rect in self.cell_rects.items():
            if rect.contains(pos):
                found_k = k_num
                break
        if found_k != self.hovered_key:
            self.hovered_key = found_k
            self.update()
        if found_k > 0:
            k_data = CORE64_CATALOG.get(found_k, {})
            sel_bits = CORE64_CATALOG.get(self.selected_key, {}).get("bits", "000000")
            k_bits = k_data.get("bits", "000000")
            dh = DiscreteParticleEngine.calculate_hamming_distance(sel_bits, k_bits)
            natal_tag = "🟢 ACTIVO EN TU CARTA NATAL\n" if found_k in self.natal_active_keys else ""
            tip = (
                f"🔷 Vórtice Resonante V{found_k} [{k_bits}]\n"
                f"{natal_tag}"
                f"• Entropía (E): {k_data.get('entropia', '')}\n"
                f"• Coherencia (C): {k_data.get('coherencia', '')}\n"
                f"• Resonancia (R): {k_data.get('resonancia', '')}\n"
                f"• Clúster: {resolve_cluster_name(k_data.get('ring', ''))}\n"
                f"• Distancia de Hamming a V{self.selected_key}: DH = {dh} bits\n"
                f"────────────────────────────\n"
                f"🖱️ Clic Izquierdo: Inspeccionar V{found_k} (Emisor K_A)\n"
                f"🖱️ Clic Derecho / Shift+Clic: Enviar V{found_k} a Receptor K_B"
            )
            QToolTip.showText(event.globalPosition().toPoint(), tip, self)
        else:
            QToolTip.hideText()

    def mousePressEvent(self, event):
        pos = event.position()
        for k_num, rect in self.cell_rects.items():
            if rect.contains(pos):
                if event.button() == Qt.RightButton or (event.modifiers() & Qt.ShiftModifier):
                    self.bridge_b_key = k_num
                    self.vortexBridgeBSelected.emit(k_num)
                else:
                    self.selected_key = k_num
                    self.vortexSelected.emit(k_num)
                self.update()
                break


class HolographicRadarView(QWidget):
    """
    Radar Holográfico 2D interactivo para visualización de Embeddings Semánticos y Resonancia Vectorial.
    """
    vortexClicked = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(320, 260)
        self.setMouseTracking(True)
        self.user_point = (0.0, 0.0)
        self.key_points = [] # list of (x, y, key_num, label, similarity)
        self.natal_keys: set = set()
        self._hitboxes: List[Tuple[float, float, int, str, float]] = []
        self.radar_angle = 0.0

        self.sweep_timer = QTimer(self)
        self.sweep_timer.timeout.connect(self._sweep)
        self.sweep_timer.start(50)

    def set_natal_keys(self, keys: set):
        self.natal_keys = set(keys)
        self.update()

    def mouseMoveEvent(self, event):
        pos = event.position()
        for hx, hy, kn, label, sim in self._hitboxes:
            if math.hypot(pos.x() - hx, pos.y() - hy) <= 10.0:
                nat_tag = " • 🟢 Natal Activo" if kn in self.natal_keys else ""
                QToolTip.showText(event.globalPosition().toPoint(), f"V{kn} ({label}){nat_tag}\nAfinidad: {sim*100:.1f}%\nClic para inspeccionar en Pestaña 02", self)
                return
        QToolTip.hideText()

    def mousePressEvent(self, event):
        pos = event.position()
        for hx, hy, kn, _, _ in self._hitboxes:
            if math.hypot(pos.x() - hx, pos.y() - hy) <= 12.0:
                self.vortexClicked.emit(kn)
                return
        super().mousePressEvent(event)

    def showEvent(self, event):
        super().showEvent(event)
        if not self.sweep_timer.isActive():
            self.sweep_timer.start(50)

    def hideEvent(self, event):
        super().hideEvent(event)
        if self.sweep_timer.isActive():
            self.sweep_timer.stop()

    def _sweep(self):
        self.radar_angle = (self.radar_angle + 2.5) % 360.0
        self.update()

    def update_embeddings_projection(self, user_vec_2d: Tuple[float, float], key_projections: List[Tuple[float, float, int, str, float]]):
        self.user_point = user_vec_2d
        self.key_points = key_projections
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.TextAntialiasing)

        w, h = self.width(), self.height()
        cx, cy = w / 2.0, h / 2.0
        max_r = min(w, h) / 2.0 - 20

        # Fondo del domo de radar
        painter.setBrush(QBrush(QColor(8, 14, 25, 250)))
        painter.setPen(QPen(QColor(0, 240, 255, 50), 1))
        painter.drawRoundedRect(4, 4, w - 8, h - 8, 12, 12)

        # Círculos concéntricos de rango
        for r_step in [max_r * 0.33, max_r * 0.66, max_r]:
            painter.setBrush(Qt.NoBrush)
            painter.setPen(QPen(QColor(0, 240, 255, 35), 1, Qt.DashLine))
            painter.drawEllipse(QPointF(cx, cy), r_step, r_step)

        # Líneas de cuadrícula polar
        painter.setPen(QPen(QColor(0, 240, 255, 25), 1))
        painter.drawLine(QPointF(cx - max_r, cy), QPointF(cx + max_r, cy))
        painter.drawLine(QPointF(cx, cy - max_r), QPointF(cx, cy + max_r))

        # Haz giratorio del barrido del radar holográfico
        sweep_rad = math.radians(-self.radar_angle)
        sx = cx + max_r * math.cos(sweep_rad)
        sy = cy + max_r * math.sin(sweep_rad)
        sweep_pen = QPen(QColor(0, 255, 179, 140), 1.5)
        painter.setPen(sweep_pen)
        painter.drawLine(QPointF(cx, cy), QPointF(sx, sy))

        # Puntos de los Vórtices en el espacio semántico
        self._hitboxes = []
        for px_norm, py_norm, kn, label, sim in self.key_points:
            pt_x = cx + px_norm * max_r * 0.9
            pt_y = cy - py_norm * max_r * 0.9
            self._hitboxes.append((pt_x, pt_y, kn, label, sim))

            alpha = int(80 + 175 * max(0.0, sim))
            point_color = QColor(0, 240, 255, alpha) if sim < 0.6 else QColor(255, 200, 50, alpha)

            if kn in self.natal_keys:
                painter.setBrush(Qt.NoBrush)
                painter.setPen(QPen(QColor(16, 185, 129, 210), 1.6))
                painter.drawEllipse(QPointF(pt_x, pt_y), 8.5, 8.5)

            painter.setBrush(QBrush(point_color))
            painter.setPen(QPen(QColor(255, 255, 255, alpha), 1))
            size = 4.0 if sim < 0.6 else 6.5
            painter.drawEllipse(QPointF(pt_x, pt_y), size, size)

            if sim > 0.6:
                painter.setFont(QFont("Consolas", 7, QFont.Bold))
                painter.setPen(QColor(255, 255, 255, 220))
                painter.drawText(pt_x + 8, pt_y + 3, f"V{kn} ({sim:.2f})")

        # Punto del Usuario (La Escena / Runtime actual)
        ux = cx + self.user_point[0] * max_r * 0.9
        uy = cy - self.user_point[1] * max_r * 0.9

        painter.setBrush(QBrush(QColor(255, 50, 100)))
        painter.setPen(QPen(QColor(255, 255, 255), 2))
        painter.drawEllipse(QPointF(ux, uy), 8, 8)

        # Halo del usuario
        painter.setBrush(Qt.NoBrush)
        painter.setPen(QPen(QColor(255, 50, 100, 120), 2))
        painter.drawEllipse(QPointF(ux, uy), 14, 14)

        painter.setFont(QFont("Segoe UI", 8, QFont.Bold))
        painter.setPen(QColor(255, 120, 150))
        painter.drawText(ux + 12, uy + 4, "TÚ (ESCENA RUNTIME)")


class StateTrajectoryView(QWidget):
    """Curva histórica longitudinal de E, C, R y Rendimiento Y desde diario_evolucion_hexa_matrix.json."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(145)
        self.entries: List[Dict[str, Any]] = []

    def set_entries(self, entries: List[Dict[str, Any]]):
        self.entries = list(entries[-24:])
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        w, h = self.width(), self.height()
        painter.setBrush(QBrush(QColor(8, 13, 24, 245)))
        painter.setPen(QPen(QColor(0, 240, 255, 45), 1))
        painter.drawRoundedRect(2, 2, w - 4, h - 4, 8, 8)

        painter.setFont(QFont("Segoe UI", 8, QFont.Bold))
        painter.setPen(QColor(0, 240, 255))
        painter.drawText(10, 16, "TRAYECTORIA HISTÓRICA [E, C, R, Y] (DIARIO DE EVOLUCIÓN)")

        if len(self.entries) < 2:
            painter.setFont(QFont("Segoe UI", 8))
            painter.setPen(QColor(148, 163, 184))
            msg = "Sin suficientes sesiones en diario_evolucion_hexa_matrix.json (se requieren ≥ 2 registros)."
            painter.drawText(QRectF(12, 26, w - 24, h - 34), Qt.AlignCenter, msg)
            return

        ml, mr, mt, mb = 32.0, 14.0, 28.0, 18.0
        gw, gh = max(40.0, w - ml - mr), max(40.0, h - mt - mb)
        n = len(self.entries)

        painter.setPen(QPen(QColor(51, 65, 85, 110), 1, Qt.DashLine))
        for lvl in (0.0, 0.5, 1.0):
            yy = mt + (1.0 - lvl) * gh
            painter.drawLine(QPointF(ml, yy), QPointF(ml + gw, yy))

        def _plot_series(vals: List[float], color: QColor, width: float = 1.8):
            pts = [QPointF(ml + (i / (n - 1)) * gw, mt + (1.0 - max(0.0, min(1.0, v))) * gh) for i, v in enumerate(vals)]
            painter.setPen(QPen(color, width))
            for i in range(len(pts) - 1):
                painter.drawLine(pts[i], pts[i + 1])

        e_vals = [float(it.get("vector_estado", {}).get("E", 0.0)) for it in self.entries]
        c_vals = [float(it.get("vector_estado", {}).get("C", 0.0)) for it in self.entries]
        r_vals = [float(it.get("vector_estado", {}).get("R", 0.0)) for it in self.entries]
        y_vals = [float(it.get("vector_estado", {}).get("rendimiento", 0.0)) for it in self.entries]
        y_max = max(1.0, max(y_vals))
        _plot_series(e_vals, QColor(248, 113, 113))
        _plot_series(c_vals, QColor(56, 189, 248))
        _plot_series(r_vals, QColor(192, 132, 252))
        _plot_series([v / y_max for v in y_vals], QColor(74, 222, 128), 2.2)

        painter.setFont(QFont("Consolas", 7))
        painter.setPen(QColor(148, 163, 184))
        painter.drawText(10, h - 5, f"Sesiones: {n}  |  E (Rojo)  C (Cian)  R (Violeta)  Y/Ymax (Verde, max={y_max:.2f})")


# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 5B: MOTOR DE SINASTRÍA BIOFÍSICA Y ACOPLAMIENTO MULTIPARTÍCULA
# ══════════════════════════════════════════════════════════════════════════════

class NetworkSynastryEngine:
    """
    Motor determinista para calcular el acoplamiento bio-electromagnético,
    puentes de inducción mutua y colisiones de fase entre dos o más partículas/matrices (Sujeto A y Sujeto B).
    """

    # Canales canónicos de resonancia electromagnética en la red de 64 vórtices resonantes (Pares de inducción complementaria)
    CANONICAL_HARMONIC_CHANNELS = [
        (1, 8, "Inspiración & Dirección Creativa"),
        (2, 14, "El Guardián del Almacén de Energía"),
        (3, 60, "Mutación Bio-Evolutiva Pulsante"),
        (4, 63, "Lógica Formal & Síntesis de Patrones"),
        (5, 15, "Ritmos Biológicos & Magnetismo Universal"),
        (6, 59, "Apareamiento & Apertura Genética"),
        (7, 31, "El Canal del Alfa: Liderazgo Elegido"),
        (9, 52, "Concentración Focalizada & Calma Inmóvil"),
        (10, 20, "El Despertar: Coherencia del Ser"),
        (10, 34, "Exploración & Autosuficiencia"),
        (10, 57, "Forma Perfecta: Claridad Acústica"),
        (11, 56, "Curiosidad & Búsqueda Existencial"),
        (12, 22, "Apertura Emocional & Timbre Social"),
        (13, 33, "El Testigo: Memoria Histórica del Clan"),
        (16, 48, "Maestría Técnica & Talento Profundo"),
        (17, 62, "Organización Conceptual & Arquetipos"),
        (18, 58, "Insatisfacción & Reparación de Juicio"),
        (19, 49, "Síntesis Social & Sensibilidad Fisiológica"),
        (20, 34, "Carisma & Impulso Cinético"),
        (20, 57, "Impulso Instantáneo & Percepción"),
        (21, 45, "Control de Recursos & Soberanía Material"),
        (23, 43, "Estructuración del Genio & Elocuencia"),
        (24, 61, "El Pensador: Retorno del Misterio"),
        (25, 51, "Iniciación de la Herida Primordial"),
        (26, 44, "Transmisión Conceptual & Rendición"),
        (27, 50, "Preservación Biológica & Custodia"),
        (28, 38, "La Lucha Existencial por el Significado"),
        (29, 46, "Descubrimiento & Éxito en el Compromiso"),
        (30, 41, "Reconocimiento del Deseo & Anticipación"),
        (32, 54, "Transformación Social & Ambición Práctica"),
        (34, 57, "Poder de Supervivencia Intuitiva"),
        (35, 36, "Transitoriedad & Maduración Sensorial"),
        (37, 40, "Comunidad & Pacto de Lealtad"),
        (39, 55, "Emancipación Emocional & Mutación Espiritual"),
        (42, 53, "Maduración Cíclica: Apertura y Cierre"),
        (47, 64, "Abstracción Mental & Conclusión de Pasado")
    ]

    @classmethod
    def get_harmonic_partner(cls, key_num: int) -> List[Tuple[int, str]]:
        """Retorna los vórtices que forman un canal de inducción armónico cerrado con key_num."""
        partners = []
        for ka, kb, desc in cls.CANONICAL_HARMONIC_CHANNELS:
            if ka == key_num:
                partners.append((kb, desc))
            elif kb == key_num:
                partners.append((ka, desc))
        return partners

    @classmethod
    def analyze_coupling(
        cls, 
        matrix_a: Dict[str, Any], 
        matrix_b: Dict[str, Any],
        name_a: str = "Sujeto Alfa",
        name_b: str = "Sujeto Beta"
    ) -> Dict[str, Any]:
        """
        Analiza de forma exhaustiva el acoplamiento sinástrico biofísico:
        1. Puentes Electromagnéticos Directos (A tiene una parte, B la otra -> circuito cerrado).
        2. Compromisos Electromagnéticos (A tiene el canal completo y B tiene una parte, o viceversa).
        3. Antípodas Cruzadas / Tensiones NOT (Distancia Hamming 6 entre esferas activas).
        4. Clústeres Bioquímicos Homólogos (Comparten el mismo anillo de codones).
        5. Fricciones e Intersecciones de Mismos Vórtices Resonantes (Compañerismo electromagnético).
        6. Índice de Resonancia Relacional eta_red in [0, 1].
        """
        spheres_a = matrix_a.get("spheres", {})
        spheres_b = matrix_b.get("spheres", {})

        keys_a_map: Dict[int, List[str]] = {}
        for s_name, s_data in spheres_a.items():
            k = s_data.get("key", 0)
            if k > 0:
                keys_a_map.setdefault(k, []).append(s_name)

        keys_b_map: Dict[int, List[str]] = {}
        for s_name, s_data in spheres_b.items():
            k = s_data.get("key", 0)
            if k > 0:
                keys_b_map.setdefault(k, []).append(s_name)

        unique_keys_a = set(keys_a_map.keys())
        unique_keys_b = set(keys_b_map.keys())

        # 1. Puentes Electromagnéticos Directos (Uno aporta Ka y el otro aporta Kb)
        closed_channels = []
        for ka, kb, desc in cls.CANONICAL_HARMONIC_CHANNELS:
            in_a_ka = ka in unique_keys_a
            in_a_kb = kb in unique_keys_a
            in_b_ka = ka in unique_keys_b
            in_b_kb = kb in unique_keys_b

            # Directo: A aporta ka y B aporta kb (o viceversa), sin que ninguno poseyera el canal completo en solitario
            if (in_a_ka and in_b_kb and not in_a_kb and not in_b_ka):
                closed_channels.append({
                    "type": "Electromagnético Directo (Inducción Mutua)",
                    "key_a": ka,
                    "key_b": kb,
                    "provider_a": f"{name_a} (V{ka})",
                    "provider_b": f"{name_b} (V{kb})",
                    "spheres_a": keys_a_map[ka],
                    "spheres_b": keys_b_map[kb],
                    "description": desc,
                    "nature": "Atracción polar electromagnética; chispa de co-creación de alta intensidad.",
                    "protocol": "Reconocer que ninguno posee la totalidad en solitario; delegar el polo respectivo sin invadir."
                })
            elif (in_a_kb and in_b_ka and not in_a_ka and not in_b_kb):
                closed_channels.append({
                    "type": "Electromagnético Directo (Inducción Mutua)",
                    "key_a": kb,
                    "key_b": ka,
                    "provider_a": f"{name_a} (V{kb})",
                    "provider_b": f"{name_b} (V{ka})",
                    "spheres_a": keys_a_map[kb],
                    "spheres_b": keys_b_map[ka],
                    "description": desc,
                    "nature": "Atracción polar electromagnética; chispa de co-creación de alta intensidad.",
                    "protocol": "Reconocer que ninguno posee la totalidad en solitario; delegar el polo respectivo sin invadir."
                })

        # 2. Compañerismo Electromagnético (Mismo Vórtice en ambos)
        shared_keys = unique_keys_a.intersection(unique_keys_b)
        companionship_nodes = []
        for sk in sorted(shared_keys):
            data_k = CORE64_CATALOG.get(sk, {})
            companionship_nodes.append({
                "key": sk,
                "spheres_a": keys_a_map[sk],
                "spheres_b": keys_b_map[sk],
                "coherencia": data_k.get("coherencia", data_k.get("don", "")),
                "entropia": data_k.get("entropia", data_k.get("sombra", "")),
                "ring": data_k.get("ring", ""),
                "description": f"Ambos operan en el Vórtice Resonante {sk}. Máxima afinidad o amplificación de fricciones entrópicas en espejo."
            })

        # 3. Antípodas Cruzadas / Tensiones NOT (Hamming DH = 6, sin duplicar ejes simétricos)
        antipode_crossings = []
        seen_antipode_pairs = set()
        for ka in sorted(unique_keys_a):
            bits_a = CORE64_CATALOG.get(ka, {}).get("bits", "000000")
            not_bits_a = DiscreteParticleEngine.get_not_antipode(bits_a)
            for kb in sorted(unique_keys_b):
                bits_b = CORE64_CATALOG.get(kb, {}).get("bits", "000000")
                if bits_b == not_bits_a:
                    pair_sig = tuple(sorted((ka, kb)))
                    if pair_sig in seen_antipode_pairs:
                        continue
                    seen_antipode_pairs.add(pair_sig)
                    data_a = CORE64_CATALOG.get(ka, {})
                    data_b = CORE64_CATALOG.get(kb, {})
                    antipode_crossings.append({
                        "key_a": ka,
                        "key_b": kb,
                        "spheres_a": keys_a_map[ka],
                        "spheres_b": keys_b_map[kb],
                        "don_a": data_a.get("coherencia", data_a.get("don", "")),
                        "don_b": data_b.get("coherencia", data_b.get("don", "")),
                        "entropia_a": data_a.get("entropia", data_a.get("sombra", "")),
                        "entropia_b": data_b.get("entropia", data_b.get("sombra", "")),
                        "risk": f"Proyección reactiva: la entropía de {name_a} ({data_a.get('entropia','')}) puede detonar a {name_b} ({data_b.get('entropia','')}).",
                        "calibration": "Eje de calibración maestro: integran polos complementarios opuestos de la matriz."
                    })

        # 4. Clústeres Bioquímicos Compartidos (Clústeres Bioquímicos de Codones en resonancia de grupo)
        clusters_a: Dict[str, List[int]] = {}
        for ka in unique_keys_a:
            r = CORE64_CATALOG.get(ka, {}).get("ring", "")
            if r:
                clusters_a.setdefault(r, []).append(ka)

        clusters_b: Dict[str, List[int]] = {}
        for kb in unique_keys_b:
            r = CORE64_CATALOG.get(kb, {}).get("ring", "")
            if r:
                clusters_b.setdefault(r, []).append(kb)

        shared_clusters = []
        for ring_name, k_list_a in clusters_a.items():
            if ring_name in clusters_b:
                k_list_b = clusters_b[ring_name]
                c_name = resolve_cluster_name(ring_name)
                shared_clusters.append({
                    "ring": c_name,
                    "keys_a": k_list_a,
                    "keys_b": k_list_b,
                    "significance": f"Resonancia somática compartida en el {c_name}. Sintonía biológica y epigenética común."
                })

        # 5. Cálculo del Índice Compuesto de Resonancia Relacional eta_red in [0.0, 1.0]
        # Ponderación: Canales Directos (peso alto: 0.12 c/u), Clústeres (0.08 c/u), Antípodas (0.06 c/u), Compartidas (0.05 c/u)
        raw_score = (
            len(closed_channels) * 0.14 +
            len(shared_clusters) * 0.08 +
            len(antipode_crossings) * 0.06 +
            len(companionship_nodes) * 0.05
        )
        eta_red = min(0.98, max(0.15, raw_score))

        return {
            "name_a": name_a,
            "name_b": name_b,
            "total_nodes_a": len(unique_keys_a),
            "total_nodes_b": len(unique_keys_b),
            "closed_channels": closed_channels,
            "companionship_nodes": companionship_nodes,
            "antipode_crossings": antipode_crossings,
            "shared_clusters": shared_clusters,
            "relational_resonance_index": round(eta_red, 3),
            "coupling_summary": f"Acoplamiento activo: {len(closed_channels)} Canales Electromagnéticos | {len(antipode_crossings)} Ejes NOT | {len(shared_clusters)} Clústeres Bioquímicos."
        }

    @classmethod
    def analyze_internal_circuitry(cls, spheres_dict: Dict[str, Any]) -> Dict[str, Any]:
        """Analiza los canales natales cerrados internamente, ejes NOT, balance de trigramas y cúspides."""
        keys_map: Dict[int, List[str]] = {}
        fuzzy_cusps = []
        yang_bits_total = 0
        total_bits = 0
        lower_trigrams: Dict[str, int] = {}
        upper_trigrams: Dict[str, int] = {}
        clusters_count: Dict[str, int] = {}

        for s_name, s_data in spheres_dict.items():
            k = s_data.get("key", 0)
            if k <= 0:
                continue
            keys_map.setdefault(k, []).append(s_name)
            bits = s_data.get("bits") or CORE64_CATALOG.get(k, {}).get("bits", "000000")
            if len(bits) == 6:
                yang_bits_total += bits.count("1")
                total_bits += 6
                lt, ut = bits[:3], bits[3:]
                lower_trigrams[lt] = lower_trigrams.get(lt, 0) + 1
                upper_trigrams[ut] = upper_trigrams.get(ut, 0) + 1
            ring = s_data.get("ring") or CORE64_CATALOG.get(k, {}).get("ring", "")
            if ring:
                c_label = resolve_cluster_name(ring)
                clusters_count[c_label] = clusters_count.get(c_label, 0) + 1
            if s_data.get("fuzzy", {}).get("active"):
                fuzzy_cusps.append({
                    "sphere": s_name,
                    "current": s_data["fuzzy"].get("current"),
                    "adjacent": s_data["fuzzy"].get("adjacent"),
                    "weight_adjacent": s_data["fuzzy"].get("weight_adjacent", 0.0),
                    "margin_minutes": s_data.get("cusp_margin_minutes", 0.0),
                })

        unique_keys = set(keys_map.keys())
        native_closed_channels = []
        for ka, kb, ch_name in cls.CANONICAL_HARMONIC_CHANNELS:
            if ka in unique_keys and kb in unique_keys:
                native_closed_channels.append({
                    "channel": ch_name,
                    "key_a": ka,
                    "key_b": kb,
                    "spheres_a": keys_map[ka],
                    "spheres_b": keys_map[kb],
                })

        seen_not = set()
        internal_not_axes = []
        for ka in sorted(unique_keys):
            bits_a = CORE64_CATALOG.get(ka, {}).get("bits", "000000")
            not_a = DiscreteParticleEngine.get_not_antipode(bits_a)
            for kb in sorted(unique_keys):
                if ka == kb:
                    continue
                if CORE64_CATALOG.get(kb, {}).get("bits", "") == not_a:
                    sig = tuple(sorted((ka, kb)))
                    if sig not in seen_not:
                        seen_not.add(sig)
                        internal_not_axes.append({
                            "key_a": ka,
                            "key_b": kb,
                            "spheres_a": keys_map[ka],
                            "spheres_b": keys_map[kb],
                        })

        dominant_clusters = sorted(clusters_count.items(), key=lambda x: x[1], reverse=True)[:5]
        return {
            "unique_vortices_count": len(unique_keys),
            "native_closed_channels": native_closed_channels,
            "internal_not_axes": internal_not_axes,
            "dominant_clusters": [{"cluster": c, "count": n} for c, n in dominant_clusters],
            "trigram_balance": {"lower_somatic": lower_trigrams, "upper_ambient": upper_trigrams},
            "yang_bit_ratio": round(yang_bits_total / max(1, total_bits), 3),
            "active_fuzzy_cusps": fuzzy_cusps,
        }


class NetworkCouplingGraphView(QWidget):
    """
    Visualizador Gráfico Bioluminiscente del Acoplamiento de Red (Sinastría).
    Representa dos pilares verticales de partículas (Sujeto Alfa a la izquierda, Sujeto Beta a la derecha)
    con líneas de inducción luminosas, pulsos cuánticos y conexiones de fase interactiva.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(480, 360)
        self.data_a: Dict[str, Any] = {}
        self.data_b: Dict[str, Any] = {}
        self.synastry_data: Dict[str, Any] = {}
        self.anim_t = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self._step)
        self.timer.start(40)

    def showEvent(self, event):
        super().showEvent(event)
        if not self.timer.isActive():
            self.timer.start(40)

    def hideEvent(self, event):
        super().hideEvent(event)
        if self.timer.isActive():
            self.timer.stop()

    def _step(self):
        self.anim_t = (self.anim_t + 0.03) % 1.0
        self.update()

    def set_coupling_data(self, matrix_a: Dict[str, Any], matrix_b: Dict[str, Any], syn_result: Dict[str, Any]):
        self.data_a = matrix_a
        self.data_b = matrix_b
        self.synastry_data = syn_result
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.TextAntialiasing)

        w, h = self.width(), self.height()

        # Marco de fondo
        painter.setBrush(QBrush(QColor(8, 14, 25, 245)))
        painter.setPen(QPen(QColor(0, 240, 255, 45), 1))
        painter.drawRoundedRect(4, 4, w - 8, h - 8, 12, 12)

        name_a = self.synastry_data.get("name_a", "Sujeto Alfa")
        name_b = self.synastry_data.get("name_b", "Sujeto Beta")
        eta_val = self.synastry_data.get("relational_resonance_index", 0.0)

        # Encabezado con recorte inteligente (elidedText) para no solapar con η_red
        painter.setFont(QFont("Segoe UI", 10, QFont.Bold))
        painter.setPen(QColor(0, 240, 255, 240))
        header_title = f"ACOPLAMIENTO BIO-ELECTROMAGNÉTICO: {name_a.upper()} ⟷ {name_b.upper()}"
        elided_title = painter.fontMetrics().elidedText(header_title, Qt.ElideRight, max(120, int(w - 250)))
        painter.drawText(16, 26, elided_title)

        painter.setFont(QFont("Consolas", 9, QFont.Bold))
        col_res = QColor(0, 255, 179) if eta_val > 0.6 else QColor(255, 200, 50)
        painter.setPen(col_res)
        painter.drawText(w - 220, 26, f"η_red = {eta_val * 100:.1f}% Resonancia")

        spheres_a = self.data_a.get("spheres", {})
        spheres_b = self.data_b.get("spheres", {})

        if not spheres_a or not spheres_b:
            painter.setFont(QFont("Segoe UI", 10))
            painter.setPen(QColor(148, 163, 184))
            painter.drawText(QRectF(0, 0, w, h), Qt.AlignCenter, "Carga o calcula dos perfiles para visualizar la red de acoplamiento multipartícula.")
            return

        # Posiciones de los nodos de A (Izquierda) y B (Derecha), indexados por nombre de esfera
        # para garantizar que dos esferas en el mismo vórtice nunca se pisen en el eje Y.
        items_a = list(spheres_a.items())[:12]
        items_b = list(spheres_b.items())[:12]

        x_left = 110.0
        x_right = w - 110.0
        step_y_a = (h - 80) / max(1, len(items_a))
        step_y_b = (h - 80) / max(1, len(items_b))

        node_pos_a: Dict[str, QPointF] = {}
        key_positions_a: Dict[int, List[QPointF]] = {}
        for idx, (s_name, s_info) in enumerate(items_a):
            py = 50.0 + idx * step_y_a + step_y_a * 0.5
            pt = QPointF(x_left, py)
            node_pos_a[s_name] = pt
            key_positions_a.setdefault(s_info.get("key", 0), []).append(pt)

        node_pos_b: Dict[str, QPointF] = {}
        key_positions_b: Dict[int, List[QPointF]] = {}
        for idx, (s_name, s_info) in enumerate(items_b):
            py = 50.0 + idx * step_y_b + step_y_b * 0.5
            pt = QPointF(x_right, py)
            node_pos_b[s_name] = pt
            key_positions_b.setdefault(s_info.get("key", 0), []).append(pt)

        # 1. Dibujar Enlaces de Canales Electromagnéticos Directos (Color Cian / Dorado resplandeciente)
        closed_ch = self.synastry_data.get("closed_channels", [])
        for ch in closed_ch:
            ka = ch.get("key_a", 0)
            kb = ch.get("key_b", 0)
            pts_a = key_positions_a.get(ka) or key_positions_a.get(kb) or []
            pts_b = key_positions_b.get(kb) or key_positions_b.get(ka) or []
            for pt_a in pts_a:
                for pt_b in pts_b:
                    pen = QPen(QColor(0, 240, 255, 200), 2.2)
                    painter.setPen(pen)
                    painter.drawLine(pt_a, pt_b)

                    # Paquete de energía animado
                    px = pt_a.x() + (pt_b.x() - pt_a.x()) * self.anim_t
                    py = pt_a.y() + (pt_b.y() - pt_a.y()) * self.anim_t
                    painter.setBrush(QBrush(QColor(255, 255, 255)))
                    painter.setPen(QPen(QColor(0, 240, 255), 2))
                    painter.drawEllipse(QPointF(px, py), 4, 4)

        # 2. Dibujar Antípodas NOT (Color Rosa Neón)
        antipodes = self.synastry_data.get("antipode_crossings", [])
        for ant in antipodes:
            ka = ant.get("key_a", 0)
            kb = ant.get("key_b", 0)
            pts_a = key_positions_a.get(ka) or key_positions_a.get(kb) or []
            pts_b = key_positions_b.get(kb) or key_positions_b.get(ka) or []
            for pt_a in pts_a:
                for pt_b in pts_b:
                    pen = QPen(QColor(244, 114, 182, 160), 1.6, Qt.DashLine)
                    painter.setPen(pen)
                    painter.drawLine(pt_a, pt_b)

        # 3. Dibujar Nodos Compartidos (Color Esmeralda)
        companionships = self.synastry_data.get("companionship_nodes", [])
        for comp in companionships:
            k = comp.get("key", 0)
            pts_a = key_positions_a.get(k, [])
            pts_b = key_positions_b.get(k, [])
            for pt_a in pts_a:
                for pt_b in pts_b:
                    pen = QPen(QColor(0, 255, 179, 130), 1.2, Qt.DotLine)
                    painter.setPen(pen)
                    painter.drawLine(pt_a, pt_b)

        # Dibujar Nodos de Sujeto Alfa
        for s_name, s_info in items_a:
            k = s_info.get("key", 0)
            pos = node_pos_a.get(s_name)
            if pos:
                self._draw_synastry_node(painter, pos, k, s_name, s_info, QColor(0, 240, 255), align_left=True)

        # Dibujar Nodos de Sujeto Beta
        for s_name, s_info in items_b:
            k = s_info.get("key", 0)
            pos = node_pos_b.get(s_name)
            if pos:
                self._draw_synastry_node(painter, pos, k, s_name, s_info, QColor(251, 191, 36), align_left=False)

    def _draw_synastry_node(self, painter: QPainter, pos: QPointF, key_num: int, sph_name: str, info: dict, color: QColor, align_left: bool):
        r = 13.0
        grad = QRadialGradient(pos.x(), pos.y(), r)
        grad.setColorAt(0.0, QColor(color.red(), color.green(), color.blue(), 220))
        grad.setColorAt(1.0, QColor(10, 18, 32, 240))
        painter.setBrush(QBrush(grad))
        painter.setPen(QPen(color, 1.5))
        painter.drawEllipse(pos, r, r)

        painter.setFont(QFont("Consolas", 8, QFont.Bold))
        painter.setPen(QColor(255, 255, 255))
        painter.drawText(QRectF(pos.x() - r, pos.y() - 7, r * 2, 14), Qt.AlignCenter, f"{key_num}")

        # Etiquetas de texto
        painter.setFont(QFont("Segoe UI", 7))
        painter.setPen(QColor(203, 213, 225))
        label_text = f"{sph_name} ({info.get('line', 1)})"
        if align_left:
            painter.drawText(QRectF(pos.x() - 100, pos.y() - 7, 84, 14), Qt.AlignRight | Qt.AlignVCenter, label_text)
        else:
            painter.drawText(QRectF(pos.x() + 16, pos.y() - 7, 88, 14), Qt.AlignLeft | Qt.AlignVCenter, label_text)


# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 5C: MOTOR DE TRÁNSITOS EN TIEMPO REAL (DELTA DINÁMICO Δt)
# ══════════════════════════════════════════════════════════════════════════════

class RealTimeTransitEngine:
    """
    Motor determinista para calcular las coordenadas celestes continuas en tiempo real (Δt)
    y evaluar la interferencia de onda electromagnética sobre la matriz natal:
    - Superposiciones directas (Tránsito en el mismo vórtice que una esfera natal).
    - Ignición de ejes complementarios / Canales activados en vivo.
    - Oposiciones polares (Hamming DH = 6 / Inversión lógica NOT).
    """

    TRANSIT_BODIES = [
        ("Sol en Tránsito", "Sun", "#fbbf24", "☉", "Foco atencional consciente, irradiación vital colectiva y llamado evolutivo actual."),
        ("Tierra en Tránsito", "Earth", "#10b981", "♁", "Anclaje somático planetario, fricción de maduración y manifestación física inmediata."),
        ("Luna en Tránsito", "Moon", "#38bdf8", "☽", "Pulso bio-ritmo celular, campo gravitatorio emocional y mareas psíquicas."),
        ("Mercurio en Tránsito", "Mercury", "#2dd4bf", "☿", "Red neuronal colectiva, codificación de datos, lenguaje y velocidad de procesamiento."),
        ("Venus en Tránsito", "Venus", "#ec4899", "♀", "Resonancia vincular, coherencia afectiva y patrones de atracción biofísica."),
        ("Marte en Tránsito", "Mars", "#ef4444", "♂", "Vector de empuje cinético, tracción ejecutiva, coraje somático y riesgo de reactividad."),
        ("Júpiter en Tránsito", "Jupiter", "#f59e0b", "♃", "Expansión sinérgica, leyes de orden superior y multiplicación de recursos."),
        ("Saturno en Tránsito", "Saturn", "#a855f7", "♄", "Límites biológicos no negociables, cristalización estructural y disciplina."),
        ("Urano en Tránsito", "Uranus", "#06b6d4", "♅", "Disrupción cuántica, chispas de innovación epigenética y saltos de fase."),
        ("Neptuno en Tránsito", "Neptune", "#818cf8", "♆", "Disolución de barreras, mística transpersonal y percepción sutil."),
        ("Plutón en Tránsito", "Pluto", "#e11d48", "♇", "Regeneración molecular de fondo, poder de la verdad y muerte de lo caduco."),
        ("Nodo Norte en Tránsito", "NorthNode", "#14b8a6", "☊", "Vector de avance hacia el hábitat futuro y dirección evolutiva del colectivo."),
        ("Nodo Sur en Tránsito", "SouthNode", "#f97316", "☋", "Liberación de residuos entrópicos ancestrales y patrones del pasado.")
    ]

    @classmethod
    def calculate_transits(
        cls, 
        dt_utc: datetime, 
        lat_deg: float = 40.4168, 
        lon_deg: float = -3.7038, 
        use_topocentric: bool = True
    ) -> Dict[str, Any]:
        """
        Calcula las posiciones de los 13 cuerpos celestes activos en este instante exacto (dt_utc).
        """
        jd_t = CelestialMechanicsEngine.gregorian_to_jdn_utc(dt_utc)
        sol_lon = CelestialMechanicsEngine.solar_ecliptic_longitude_from_jd(jd_t)
        tierra_lon = (sol_lon + 180.0) % 360.0

        transits = {}

        # 1. Sol y Tierra
        mapped_sol = CelestialMechanicsEngine.map_longitude_to_key_and_line(sol_lon)
        mapped_sol.update({
            "nombre": "Sol en Tránsito",
            "cuerpo": "Sun",
            "simbolo": "☉",
            "color": "#fbbf24",
            "impacto": "Foco atencional consciente, irradiación vital colectiva y llamado evolutivo actual."
        })
        transits["Sol en Tránsito"] = mapped_sol

        mapped_tierra = CelestialMechanicsEngine.map_longitude_to_key_and_line(tierra_lon)
        mapped_tierra.update({
            "nombre": "Tierra en Tránsito",
            "cuerpo": "Earth",
            "simbolo": "♁",
            "color": "#10b981",
            "impacto": "Anclaje somático planetario, fricción de maduración y manifestación física inmediata."
        })
        transits["Tierra en Tránsito"] = mapped_tierra

        # 2. Luna (con corrección topocéntrica)
        luna_geo = CelestialMechanicsEngine.calculate_planetary_longitude(jd_t, "Moon")
        if use_topocentric:
            luna_lon = CelestialMechanicsEngine.calculate_lunar_topocentric_longitude(jd_t, luna_geo, lat_deg, lon_deg)
        else:
            luna_lon = luna_geo
        mapped_luna = CelestialMechanicsEngine.map_longitude_to_key_and_line(luna_lon)
        mapped_luna.update({
            "nombre": "Luna en Tránsito",
            "cuerpo": "Moon",
            "simbolo": "☽",
            "color": "#38bdf8",
            "impacto": "Pulso bio-ritmo celular, campo gravitatorio emocional y mareas psíquicas."
        })
        transits["Luna en Tránsito"] = mapped_luna

        # 3. Demás cuerpos planetarios
        for name, body_key, col, sym, impact in cls.TRANSIT_BODIES:
            if body_key in ("Sun", "Earth", "Moon"):
                continue
            lon = CelestialMechanicsEngine.calculate_planetary_longitude(jd_t, body_key)
            mapped = CelestialMechanicsEngine.map_longitude_to_key_and_line(lon)
            mapped.update({
                "nombre": name,
                "cuerpo": body_key,
                "simbolo": sym,
                "color": col,
                "impacto": impact
            })
            transits[name] = mapped

        return transits

    @classmethod
    def evaluate_transit_interference(
        cls, 
        natal_matrix: Dict[str, Any], 
        transits_dict: Dict[str, dict],
        dt_utc: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """
        Diagnostica la interferencia de onda entre los tránsitos de hoy y los nodos natales del usuario:
        1. Ignición de Esferas Natales (Tránsito posicionado en el mismo Vórtice natal).
        2. Cierre de Canales Electromagnéticos en Vivo (Tránsito aporta el polo opuesto que le faltaba al usuario).
        3. Tensión Bipolar / Antípodas NOT en Tránsito (Tránsito a distancia de Hamming DH = 6 de una esfera natal).
        """
        natal_spheres = natal_matrix.get("spheres", {})
        
        # Mapeo de claves nativas: clave -> lista de nombres de esferas
        natal_keys_map: Dict[int, List[str]] = {}
        for s_name, s_data in natal_spheres.items():
            k = s_data.get("key", 0)
            if k > 0:
                natal_keys_map.setdefault(k, []).append(s_name)

        # Mapeo de tránsitos: clave -> lista de cuerpos
        transit_keys_map: Dict[int, List[str]] = {}
        for t_name, t_data in transits_dict.items():
            k = t_data.get("key", 0)
            if k > 0:
                transit_keys_map.setdefault(k, []).append(t_name)

        natal_unique_keys = set(natal_keys_map.keys())
        transit_unique_keys = set(transit_keys_map.keys())

        # 1. Ignición Directa de Esferas (El tránsito está en tu mismo vórtice)
        direct_ignitions = []
        for shared_k in sorted(natal_unique_keys.intersection(transit_unique_keys)):
            sph_list = natal_keys_map[shared_k]
            t_list = transit_keys_map[shared_k]
            k_data = CORE64_CATALOG.get(shared_k, {})
            ent = k_data.get("entropia", k_data.get("sombra", ""))
            coh = k_data.get("coherencia", k_data.get("don", ""))
            res = k_data.get("resonancia", k_data.get("siddhi", ""))
            
            # Especial atención si toca Trabajo de Vida (Sol Natal) o Evolución (Tierra Natal)
            is_core = any("Trabajo de Vida" in s or "Evolución" in s for s in sph_list)
            
            direct_ignitions.append({
                "key": shared_k,
                "natal_spheres": sph_list,
                "transit_bodies": t_list,
                "coherencia": coh,
                "entropia": ent,
                "resonancia": res,
                "is_core_axis": is_core,
                "title": f"Ignición en Vórtice Resonante {shared_k} ({coh})",
                "telemetry": (
                    f"El cuerpo celeste [{', '.join(t_list)}] transita hoy exactamente por tu Vórtice Resonante {shared_k} "
                    f"(asociada a tu {', '.join(sph_list)}). Demanda elevar la Coherencia de {coh} frente a la fricción de {ent}."
                )
            })

        # 2. Canales Electromagnéticos Cerrados en Vivo por Tránsito
        live_activated_channels = []
        for ka, kb, desc in NetworkSynastryEngine.CANONICAL_HARMONIC_CHANNELS:
            in_nat_a = ka in natal_unique_keys
            in_nat_b = kb in natal_unique_keys
            in_tr_a = ka in transit_unique_keys
            in_tr_b = kb in transit_unique_keys

            # El usuario sólo tiene ka y el cielo transita kb
            if in_nat_a and in_tr_b and not in_nat_b:
                live_activated_channels.append({
                    "channel_desc": desc,
                    "natal_key": ka,
                    "transit_key": kb,
                    "natal_spheres": natal_keys_map[ka],
                    "transit_bodies": transit_keys_map[kb],
                    "telemetry": (
                        f"⚡ Circuito Abierto en Vivo: Tu Vórtice natal V{ka} ({', '.join(natal_keys_map[ka])}) "
                        f"recibe inducción del cielo en K{kb} ({', '.join(transit_keys_map[kb])}). "
                        f"Canal cerrado: «{desc}». Pico de vitalidad e iniciativa en esta área."
                    )
                })
            # El usuario sólo tiene kb y el cielo transita ka
            elif in_nat_b and in_tr_a and not in_nat_a:
                live_activated_channels.append({
                    "channel_desc": desc,
                    "natal_key": kb,
                    "transit_key": ka,
                    "natal_spheres": natal_keys_map[kb],
                    "transit_bodies": transit_keys_map[ka],
                    "telemetry": (
                        f"⚡ Circuito Abierto en Vivo: Tu Vórtice natal V{kb} ({', '.join(natal_keys_map[kb])}) "
                        f"recibe inducción del cielo en K{ka} ({', '.join(transit_keys_map[ka])}). "
                        f"Canal cerrado: «{desc}». Pico de vitalidad e iniciativa en esta área."
                    )
                })

        # 3. Antípodas NOT en Tránsito (Hamming DH = 6)
        transit_antipodes = []
        for kn in natal_unique_keys:
            bits_n = CORE64_CATALOG.get(kn, {}).get("bits", "000000")
            not_bits_n = DiscreteParticleEngine.get_not_antipode(bits_n)
            for kt in transit_unique_keys:
                bits_t = CORE64_CATALOG.get(kt, {}).get("bits", "000000")
                if bits_t == not_bits_n:
                    data_n = CORE64_CATALOG.get(kn, {})
                    data_t = CORE64_CATALOG.get(kt, {})
                    transit_antipodes.append({
                        "natal_key": kn,
                        "transit_key": kt,
                        "natal_spheres": natal_keys_map[kn],
                        "transit_bodies": transit_keys_map[kt],
                        "risk": f"Tensión de balance polar: el tránsito en K{kt} ({data_t.get('entropia','')}) polariza a tu K{kn} ({data_n.get('entropia','')}).",
                        "calibration": f"Calibrar mediante la Coherencia de K{kn} ({data_n.get('coherencia','')}) sin proyectar reactividad hacia el entorno exterior."
                    })

        # Resumen de actividad climática electromagnética
        int_score = len(direct_ignitions) * 0.25 + len(live_activated_channels) * 0.20 + len(transit_antipodes) * 0.15
        clima_str = "Clima Electromagnético de Alta Activación" if int_score > 0.6 else "Clima Electromagnético Moderado / Estable"

        time_now = dt_utc if dt_utc else datetime.now(timezone.utc)
        return {
            "dt_utc": time_now.strftime("%Y-%m-%d %H:%M:%S UTC"),
            "direct_ignitions": direct_ignitions,
            "live_activated_channels": live_activated_channels,
            "transit_antipodes": transit_antipodes,
            "weather_intensity": round(min(1.0, int_score), 2),
            "weather_summary": clima_str
        }


# ══════════════════════════════════════════════════════════════════════════════
# SECCIÓN 6: INTERFAZ DE USUARIO PRINCIPAL (QT MONOLÍTICA)
# ══════════════════════════════════════════════════════════════════════════════

class HexaMatrixInteractiveApp(QMainWindow):
    """
    Ventana Principal de la Consola Bio-Informacional.
    Estructurada en pestañas temáticas, telemetría continua y co-creación con IA.
    """
    TIMEZONE_PRESETS = [
        ("UTC / GMT (Tiempo Universal Coordinado)", 0.0),
        ("UTC-3:00 • Argentina / Uruguay / Brasilia / Chile Verano", -3.0),
        ("UTC-4:00 • Bolivia / Chile Invierno / Paraguay / Rep. Dominicana / Miami Invierno", -4.0),
        ("UTC-5:00 • Colombia / Perú / Ecuador / Panamá / Cuba / NY Invierno", -5.0),
        ("UTC-6:00 • México Centro (CDMX, Guadalajara) / Centroamérica / CST", -6.0),
        ("UTC-7:00 • México Pacífico / Denver / MST", -7.0),
        ("UTC-8:00 • Los Ángeles / Tijuana / San Francisco / PST", -8.0),
        ("UTC+1:00 • España Peninsular / Madrid / París / Roma / Berlín (CET)", 1.0),
        ("UTC+2:00 • España Verano (CEST) / Europa Oriental / El Cairo", 2.0),
        ("UTC+3:00 • Moscú / Estambul / Riad", 3.0),
        ("Personalizado...", None)
    ]

    def __init__(self):
        super().__init__()
        self.setWindowTitle("⚡ HEXA-MATRIX: Plataforma de Co-Creación Bio-Informacional Humano & IA")
        self.resize(1380, 930)
        self.setMinimumSize(1100, 750)

        # Estado del sistema, localización geográfica y normalización temporal
        self.current_local_dt = datetime.now()
        try:
            sys_offset = datetime.now().astimezone().utcoffset().total_seconds() / 3600.0
        except Exception:
            sys_offset = 0.0
        self.utc_offset_hours = round(sys_offset, 2)
        self.current_utc = (self.current_local_dt - timedelta(hours=self.utc_offset_hours)).replace(tzinfo=timezone.utc)
        
        # Parámetros del Geo-Atlas Terrestre
        self.geo_country = "España"
        self.geo_city = "Madrid (Comunidad de Madrid)"
        self.geo_lat = 40.4168
        self.geo_lon = -3.7038
        self.use_topocentric = True
        self.matrix_mode = "cosmic_26"

        self.current_activation = CelestialMechanicsEngine.calculate_activation_matrix(
            self.current_utc,
            lat_deg=self.geo_lat,
            lon_deg=self.geo_lon,
            use_topocentric=self.use_topocentric,
            matrix_mode=self.matrix_mode
        )
        self.selected_sphere = "Propósito"
        self.current_filter_sequence = "Todas"
        
        # Estado del Motor de Tránsitos en Tiempo Real (Delta Dinámico Δt)
        self.transits_mode_active = False
        self.current_transits_data: Dict[str, dict] = {}
        self.current_interference: Dict[str, Any] = {}
        
        # Diccionario de widgets de las tarjetas de nodos
        self.sphere_card_widgets: Dict[str, QWidget] = {}
        self.card_labels: Dict[str, Tuple[QLabel, QLabel]] = {}
        
        self.active_worker = None
        self.active_system_prompt = OllamaTelemetryWorker.SYSTEM_PROMPT_V3
        self.available_models = ["qwen3.5:latest", "llama3.2:latest", "gemma4:latest"]
        self.available_embed_models = ["nomic-embed-text:latest", "mxbai-embed-large:latest"]

        # Estilo Global Bio-SciFi Glowing
        self._apply_global_style()
        self._detect_ollama_models()
        self._setup_ui()
        self._sync_celestial_data()

        # Timer para el reloj continuo
        self.clock_timer = QTimer(self)
        self.clock_timer.timeout.connect(self._live_clock_tick)
        self.clock_timer.start(1000)


    def _apply_global_style(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #060911;
            }
            QWidget {
                font-family: 'Segoe UI', 'Consolas', sans-serif;
                color: #e2e8f0;
                background-color: transparent;
            }
            QTabWidget::pane {
                border: 1px solid #1e293b;
                background: #090e18;
                border-radius: 10px;
                padding: 4px;
            }
            QTabBar::tab {
                background: #0f172a;
                color: #94a3b8;
                font-weight: bold;
                padding: 10px 22px;
                margin-right: 4px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                border: 1px solid #1e293b;
            }
            QTabBar::tab:selected {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #1e293b, stop:1 #0f172a);
                color: #00f0ff;
                border-bottom: 2px solid #00f0ff;
            }
            QTabBar::tab:hover {
                color: #38bdf8;
                background: #1e293b;
            }
            QGroupBox {
                border: 1px solid #1e293b;
                border-radius: 8px;
                margin-top: 14px;
                padding-top: 14px;
                background-color: #0b111e;
                font-weight: bold;
                color: #38bdf8;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 6px;
                color: #00f0ff;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #0284c7, stop:1 #0369a1);
                color: #ffffff;
                font-weight: bold;
                border: 1px solid #38bdf8;
                border-radius: 6px;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #0ea5e9, stop:1 #0284c7);
                border: 1px solid #7dd3fc;
            }
            QPushButton:pressed {
                background: #0369a1;
            }
            QPushButton#btnNeonGold {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #d97706, stop:1 #b45309);
                border: 1px solid #fbbf24;
                color: #ffffff;
            }
            QPushButton#btnNeonGold:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #f59e0b, stop:1 #d97706);
            }
            QPushButton#btnNeonViolet {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #7c3aed, stop:1 #6d28d9);
                border: 1px solid #a855f7;
                color: #ffffff;
            }
            QPushButton#btnNeonViolet:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #8b5cf6, stop:1 #7c3aed);
            }
            QLineEdit, QTextEdit, QDateTimeEdit, QComboBox, QSpinBox, QDoubleSpinBox {
                background-color: #0b1322;
                color: #f8fafc;
                border: 1px solid #1e293b;
                border-radius: 6px;
                padding: 6px;
                font-size: 13px;
                selection-background-color: #0284c7;
            }
            QLineEdit:focus, QTextEdit:focus, QDateTimeEdit:focus, QComboBox:focus {
                border: 1px solid #00f0ff;
                background-color: #0d182b;
            }
            QComboBox QAbstractItemView {
                background-color: #0b1322;
                color: #f8fafc;
                border: 1px solid #00f0ff;
                selection-background-color: #0284c7;
            }
            QSlider::groove:horizontal {
                height: 6px;
                background: #1e293b;
                border-radius: 3px;
            }
            QSlider::sub-page:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #00f0ff, stop:1 #38bdf8);
                border-radius: 3px;
            }
            QSlider::handle:horizontal {
                background: #f8fafc;
                border: 2px solid #00f0ff;
                width: 16px;
                margin-top: -5px;
                margin-bottom: -5px;
                border-radius: 8px;
            }
            QScrollBar:vertical {
                border: none;
                background: #090e18;
                width: 8px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical {
                background: #1e293b;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical:hover {
                background: #00f0ff;
            }
            QTableWidget {
                background-color: #080d17;
                border: 1px solid #1e293b;
                gridline-color: #1e293b;
                border-radius: 6px;
            }
            QHeaderView::section {
                background-color: #0f172a;
                color: #38bdf8;
                padding: 6px;
                border: 1px solid #1e293b;
                font-weight: bold;
            }
        """)

    def _detect_ollama_models(self):
        """Descubre los modelos de chat y de embeddings instalados localmente en Ollama."""
        self.ollama_online = False
        if not OLLAMA_AVAILABLE:
            return
        try:
            res = ollama.list()
            raw_models = getattr(res, "models", []) if not isinstance(res, dict) else res.get("models", [])
            chat_m = []
            embed_m = []
            for m in raw_models:
                m_name = getattr(m, "model", None) or (m.get("model", m.get("name", "")) if isinstance(m, dict) else str(m))
                details = getattr(m, "details", None) or (m.get("details", {}) if isinstance(m, dict) else None)
                fam = getattr(details, "family", "") if details and hasattr(details, "family") else (details.get("family", "") if isinstance(details, dict) else "")
                fams = getattr(details, "families", []) if details and hasattr(details, "families") else (details.get("families", []) if isinstance(details, dict) else [])
                all_fams = " ".join([fam or ""] + (fams or [])).lower()
                
                # Un modelo es de embeddings si contiene 'embed' en el nombre o en su familia arquitectónica
                if "embed" in m_name.lower() or "embed" in all_fams:
                    if m_name not in embed_m:
                        embed_m.append(m_name)
                else:
                    if m_name not in chat_m:
                        chat_m.append(m_name)
            
            if chat_m:
                self.available_models = chat_m
            if embed_m:
                self.available_embed_models = embed_m
            self.ollama_online = True
        except Exception:
            self.ollama_online = False

    def _setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(14, 12, 14, 12)
        main_layout.setSpacing(10)

        # ── Barra Superior (Header & Telemetría Rápida) ──
        header_frame = QFrame()
        header_frame.setStyleSheet("background: #090f1d; border: 1px solid #1e293b; border-radius: 10px; padding: 4px;")
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(12, 8, 12, 8)
        header_layout.setSpacing(10)

        # Emblema matemático oficial en esquina superior izquierda
        self.lbl_app_logo = QLabel()
        self.lbl_app_logo.setFixedSize(44, 44)
        self.lbl_app_logo.setStyleSheet("background: transparent; border: none; padding: 0px;")
        self.lbl_app_logo.setToolTip("HEXA-MATRIX Core-64 — Emblema Q6 (2⁶ = 64 Vórtices, Arco Solar 88°)")
        _logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "hexamatrix_logo.png")
        if os.path.exists(_logo_path):
            _logo_pm = QPixmap(_logo_path).scaled(44, 44, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.lbl_app_logo.setPixmap(_logo_pm)
        header_layout.addWidget(self.lbl_app_logo)

        title_box = QVBoxLayout()
        lbl_title = QLabel("HEXA-MATRIX")
        lbl_title.setStyleSheet("font-size: 20px; font-weight: bold; color: #00f0ff; letter-spacing: 1px;")
        lbl_subtitle = QLabel("Plataforma de Co-Creación Bio-Informacional Humano & IA • Directiva v4.0 SOBERANA")
        lbl_subtitle.setStyleSheet("font-size: 11px; color: #94a3b8;")
        title_box.addWidget(lbl_title)
        title_box.addWidget(lbl_subtitle)
        header_layout.addLayout(title_box)

        header_layout.addStretch()

        # Telemetría en vivo del Sol Natal & Arco Kepler de 88°
        self.lbl_solar_telemetry = QLabel("☉ Sol Natal: --° | Punto Pre-natal (-88°): --°")
        self.lbl_solar_telemetry.setStyleSheet("font-family: Consolas; font-size: 12px; color: #fbbf24; background: #0f172a; padding: 6px 12px; border-radius: 6px; border: 1px solid #334155;")
        header_layout.addWidget(self.lbl_solar_telemetry)

        # Selector de Modo de Red Hologénica (26, 15, 22, 11 Nodos)
        header_layout.addWidget(QLabel("🌌 Red:"))
        self.combo_matrix_mode = QComboBox()
        self.combo_matrix_mode.addItem("🌌 Matriz Cósmica Total (26 Nodos)", "cosmic_26")
        self.combo_matrix_mode.addItem("🌿 Nodos del Entorno (15 Nodos)", "nodes")
        self.combo_matrix_mode.addItem("⚖️ Polaridades Duales NOT (22 Nodos)", "polar_not")
        self.combo_matrix_mode.addItem("💠 Circuito Base (11 Nodos)", "canonical")
        self.combo_matrix_mode.setFixedWidth(240)
        self.combo_matrix_mode.setStyleSheet("""
            QComboBox {
                font-weight: bold;
                color: #00f0ff;
                background-color: #0b1528;
                border: 1px solid #00f0ff;
                padding: 4px 8px;
                border-radius: 6px;
            }
        """)
        self.combo_matrix_mode.currentIndexChanged.connect(self._on_matrix_mode_changed)
        header_layout.addWidget(self.combo_matrix_mode)

        # Selector de Modelo Ollama
        header_layout.addWidget(QLabel("🤖 IA Model:"))
        self.combo_llm = QComboBox()
        self.combo_llm.addItems(self.available_models)
        self.combo_llm.setFixedWidth(145)
        header_layout.addWidget(self.combo_llm)

        header_layout.addWidget(QLabel("📡 Embeddings:"))
        self.combo_embed = QComboBox()
        self.combo_embed.addItems(self.available_embed_models)
        self.combo_embed.setFixedWidth(165)
        header_layout.addWidget(self.combo_embed)

        # Indicador de Estado de Ollama (Online / Offline)
        self.lbl_ollama_status = QLabel()
        if getattr(self, "ollama_online", False):
            self.lbl_ollama_status.setText("🟢 Ollama Online")
            self.lbl_ollama_status.setStyleSheet("font-size: 10px; font-weight: bold; color: #4ade80; background: #064e3b; padding: 4px 8px; border-radius: 4px; border: 1px solid #10b981;")
            self.lbl_ollama_status.setToolTip("Ollama detectado y operando localmente.")
        else:
            self.lbl_ollama_status.setText("⚠️ Ollama Offline: Modo Determinista")
            self.lbl_ollama_status.setStyleSheet("font-size: 10px; font-weight: bold; color: #fbbf24; background: #271e0c; padding: 4px 8px; border-radius: 4px; border: 1px solid #f59e0b;")
            self.lbl_ollama_status.setToolTip("Ollama no está en ejecución. La suite opera con motores algorítmicos y efemérides 100% deterministas.")
        header_layout.addWidget(self.lbl_ollama_status)

        main_layout.addWidget(header_frame)

        # ── Pestañas Principales ──
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)

        self._build_tab_mandala_solar()
        self._build_tab_discrete_geometry()
        self._build_tab_state_vector()
        self._build_tab_human_ai_cocreation()
        self._build_tab_holographic_radar()
        self._build_tab_network_synastry()
        self._build_tab_theory_and_directives()

        # Inicializar bóveda de perfiles y estado de las pestañas 02 y 03 al arrancar
        self._refresh_vault_combos()
        self._on_key_selected()
        self._update_bridge_simulator()
        self._on_state_vector_changed()

        # ── Barra de Estado Inferior ──
        self.statusBar().setStyleSheet("background: #060911; color: #64748b; font-size: 11px; border-top: 1px solid #1e293b; padding: 4px;")
        if getattr(self, "ollama_online", False):
            self.statusBar().showMessage("Sistema Operativo en Coherencia de Fase • Ollama Online • Motor Cuántico Listo")
        else:
            self.statusBar().showMessage("Ollama Offline: Modo Algorítmico Determinista Activo • Efemérides y 64 Vórtices Resonantes 100% Operativos")

    # ──────────────────────────────────────────────────────────────────────────
    # PESTAÑA 1: BIO-MANDALA & EFEMÉRIDES SOLARES
    # ──────────────────────────────────────────────────────────────────────────
    def _build_tab_mandala_solar(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        layout.setSpacing(14)

        # ── Panel Izquierdo: Visualizador de la Rueda Bio-Mandala ──
        left_box = QVBoxLayout()
        self.mandala_wheel = BioMandalaWheel()
        self.mandala_wheel.sphereSelected.connect(self._on_wheel_sphere_clicked)
        left_box.addWidget(self.mandala_wheel)
        
        lbl_hint = QLabel("✨ Clic en cualquier esfera o nodo del Mandala para enfocarla y sincronizar su telemetría.\n"
                          "🟢 Circuito Activación (4)  |  💖 Circuito Venus (4)  |  💎 Circuito Abundancia (3)")
        lbl_hint.setStyleSheet("font-size: 10px; color: #94a3b8; font-style: italic; background: #090e18; padding: 6px; border-radius: 4px; border: 1px solid #1e293b;")
        left_box.addWidget(lbl_hint)
        layout.addLayout(left_box, stretch=3)

        # ── Panel Derecho: Normalización de Huso Horario y las 11 Esferas ──
        right_box = QVBoxLayout()
        right_box.setSpacing(10)

        # 1. Grupo de Normalización de Huso Horario (Timezone, Geo-Atlas & UTC)
        ctrl_group = QGroupBox("Mecánica Celeste, Geo-Atlas & Normalización Temporal (UTC)")
        ctrl_group.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        ctrl_layout = QVBoxLayout(ctrl_group)
        ctrl_layout.setSpacing(6)

        # Fila 0 (Expansión 3): Bóveda Persistente de Perfiles Natales (profiles_vault.json)
        vault_row = QHBoxLayout()
        vault_row.addWidget(QLabel("🗂️ Bóveda:"))
        self.combo_vault_p1 = QComboBox()
        self.combo_vault_p1.setMinimumWidth(160)
        self.combo_vault_p1.setToolTip("Selecciona un perfil guardado en profiles_vault.json para cargarlo al instante")
        self.combo_vault_p1.activated.connect(self._on_vault_p1_selected)
        vault_row.addWidget(self.combo_vault_p1, stretch=2)

        self.txt_vault_name_p1 = QLineEdit("Mi Perfil Soberano")
        self.txt_vault_name_p1.setPlaceholderText("Nombre del perfil...")
        vault_row.addWidget(self.txt_vault_name_p1, stretch=2)

        btn_vault_save_p1 = QPushButton("💾 Guardar Perfil")
        btn_vault_save_p1.setToolTip("Guarda la fecha, hora, huso horario y coordenadas actuales en profiles_vault.json")
        btn_vault_save_p1.clicked.connect(self._save_vault_profile_p1)
        vault_row.addWidget(btn_vault_save_p1)

        btn_vault_del_p1 = QPushButton("🗑️ Eliminar")
        btn_vault_del_p1.setToolTip("Elimina el perfil seleccionado de profiles_vault.json")
        btn_vault_del_p1.clicked.connect(self._delete_vault_profile_p1)
        vault_row.addWidget(btn_vault_del_p1)
        ctrl_layout.addLayout(vault_row)

        # Fila 1: Selector de Fecha y Hora Local
        date_row = QHBoxLayout()
        date_row.addWidget(QLabel("📅 Fecha & Hora Local:"))
        self.dt_local_picker = QDateTimeEdit()
        self.dt_local_picker.setDateTime(QDateTime.currentDateTime())
        self.dt_local_picker.setDisplayFormat("yyyy-MM-dd HH:mm:ss")
        self.dt_local_picker.dateTimeChanged.connect(self._on_time_or_tz_changed)
        date_row.addWidget(self.dt_local_picker)
        ctrl_layout.addLayout(date_row)

        # Fila 2: Selector Rápido Geo-Atlas (País y Ciudad / Estado)
        geo_row = QHBoxLayout()
        geo_row.addWidget(QLabel("🌍 País:"))
        self.combo_country = QComboBox()
        for c_name in GEO_ATLAS.keys():
            self.combo_country.addItem(c_name)
        if self.geo_country in GEO_ATLAS:
            self.combo_country.setCurrentText(self.geo_country)
        self.combo_country.currentTextChanged.connect(self._on_country_changed)
        geo_row.addWidget(self.combo_country, stretch=2)

        geo_row.addWidget(QLabel("🏙️ Ciudad:"))
        self.combo_city = QComboBox()
        self._populate_cities_for_country(self.combo_country.currentText())
        self.combo_city.currentIndexChanged.connect(self._on_city_changed)
        geo_row.addWidget(self.combo_city, stretch=3)
        ctrl_layout.addLayout(geo_row)

        # Fila 3: Coordenadas Terrestres Manuales (Latitud / Longitud) + Checkbox Topocéntrico
        coords_row = QHBoxLayout()
        coords_row.addWidget(QLabel("🧭 Lat:"))
        self.spin_lat = QDoubleSpinBox()
        self.spin_lat.setRange(-90.0, 90.0)
        self.spin_lat.setDecimals(4)
        self.spin_lat.setSingleStep(0.1)
        self.spin_lat.setSuffix("°")
        self.spin_lat.setValue(self.geo_lat)
        self.spin_lat.valueChanged.connect(self._on_coords_changed)
        coords_row.addWidget(self.spin_lat)

        coords_row.addWidget(QLabel("Lon:"))
        self.spin_lon = QDoubleSpinBox()
        self.spin_lon.setRange(-180.0, 180.0)
        self.spin_lon.setDecimals(4)
        self.spin_lon.setSingleStep(0.1)
        self.spin_lon.setSuffix("°")
        self.spin_lon.setValue(self.geo_lon)
        self.spin_lon.valueChanged.connect(self._on_coords_changed)
        coords_row.addWidget(self.spin_lon)

        self.chk_topocentric = QCheckBox("🌙 Paralaje Lunar (Topocéntrico)")
        self.chk_topocentric.setChecked(self.use_topocentric)
        self.chk_topocentric.setToolTip("Ajusta la Luna (Esfera de la Atracción) según tu latitud y longitud terrestre exacta (WGS84 3D).")
        self.chk_topocentric.toggled.connect(self._on_topocentric_toggled)
        coords_row.addWidget(self.chk_topocentric)

        self.chk_true_node = QCheckBox("☊ Nodo Verdadero")
        self.chk_true_node.setChecked(True)
        self.chk_true_node.setToolTip("Alterna entre Nodo Lunar Verdadero (osculante) y Nodo Medio.")
        self.chk_true_node.toggled.connect(lambda _: self._sync_celestial_data())
        coords_row.addWidget(self.chk_true_node)
        ctrl_layout.addLayout(coords_row)

        # Fila 4: Selector de Huso Horario (Preset + Offset numérico manual)
        tz_row = QHBoxLayout()
        tz_row.addWidget(QLabel("🌐 Huso Horario:"))
        self.combo_tz = QComboBox()
        for label, _ in self.TIMEZONE_PRESETS:
            self.combo_tz.addItem(label)
        # Preseleccionar el preset que coincida con el offset inicial del sistema
        matched_idx = len(self.TIMEZONE_PRESETS) - 1
        for i, (_, offset) in enumerate(self.TIMEZONE_PRESETS):
            if offset is not None and abs(offset - self.utc_offset_hours) < 0.01:
                matched_idx = i
                break
        self.combo_tz.blockSignals(True)
        self.combo_tz.setCurrentIndex(matched_idx)
        self.combo_tz.blockSignals(False)
        self.combo_tz.currentIndexChanged.connect(self._on_tz_combo_changed)
        tz_row.addWidget(self.combo_tz, stretch=3)

        tz_row.addWidget(QLabel("Offset:"))
        self.spin_utc_offset = QDoubleSpinBox()
        self.spin_utc_offset.setRange(-14.0, 14.0)
        self.spin_utc_offset.setSingleStep(0.5)
        self.spin_utc_offset.setSuffix(" h")
        self.spin_utc_offset.setValue(self.utc_offset_hours)
        self.spin_utc_offset.setFixedWidth(80)
        self.spin_utc_offset.valueChanged.connect(self._on_offset_spin_changed)
        tz_row.addWidget(self.spin_utc_offset, stretch=1)
        ctrl_layout.addLayout(tz_row)

        # Fila 5: Indicador Dinámico de Conversión Local ➔ UTC Normalizado
        self.lbl_tz_conversion = QLabel("🕒 Local: -- ➔ 🌐 UTC Normalizado: --")
        self.lbl_tz_conversion.setStyleSheet("font-family: Consolas; font-size: 11px; color: #00f0ff; background: #08111e; padding: 6px 10px; border-radius: 6px; border: 1px solid #0284c7;")
        ctrl_layout.addWidget(self.lbl_tz_conversion)

        # Fila 6: Botones de Acción Rápida (Ahora Local, Tránsitos en Vivo, Exportar Perfil, Exportar Dossier)
        actions_row = QHBoxLayout()
        actions_row.setSpacing(6)
        self.btn_now = QPushButton("⏱️ Ahora Local")
        self.btn_now.setFixedHeight(34)
        self.btn_now.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_now.clicked.connect(self._set_current_now)
        actions_row.addWidget(self.btn_now, 1)

        self.btn_toggle_transits = QPushButton("⚡ Modo Tránsitos (Δt Vivo): OFF")
        self.btn_toggle_transits.setCheckable(True)
        self.btn_toggle_transits.setFixedHeight(34)
        self.btn_toggle_transits.setMinimumWidth(210)
        self.btn_toggle_transits.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_toggle_transits.setStyleSheet("""
            QPushButton {
                background: #0f172a;
                border: 1px solid #fbbf24;
                color: #fbbf24;
                font-weight: bold;
                padding: 6px 10px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background: #1e293b;
            }
            QPushButton:checked {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #d97706, stop:1 #b45309);
                border: 1px solid #fef08a;
                color: #ffffff;
            }
        """)
        self.btn_toggle_transits.setToolTip(
            "Activa el Salto Temporal: Superpone en tiempo real las 13 posiciones del cielo de hoy "
            "como un segundo anillo concéntrico sobre tu matriz natal y diagnostica la interferencia de onda electromagnética."
        )
        self.btn_toggle_transits.clicked.connect(self._toggle_transits_mode)
        actions_row.addWidget(self.btn_toggle_transits, 2)

        self.btn_export = QPushButton("📥 Exportar Perfil")
        self.btn_export.setFixedHeight(34)
        self.btn_export.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_export.setToolTip("Exporta el perfil completo de la red activa con sus coordenadas, entropía, coherencia y resonancia a JSON, Markdown y Portapapeles")
        self.btn_export.clicked.connect(self._export_full_profile)
        actions_row.addWidget(self.btn_export, 1)

        self.btn_export_dossier = QPushButton("📄 Exportar Dossier")
        self.btn_export_dossier.setObjectName("btnNeonGold")
        self.btn_export_dossier.setFixedHeight(34)
        self.btn_export_dossier.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_export_dossier.setToolTip(
            "Genera el Dossier Ejecutivo Soberano en PDF (ReportLab) y HTML Bio-SciFi con los 26 Nodos Activos, "
            "renderizado de alta resolución del BioMandalaWheel y la Síntesis Ontológica (Espíritu ⟷ Algoritmo)."
        )
        self.btn_export_dossier.clicked.connect(self._export_executive_dossier)
        actions_row.addWidget(self.btn_export_dossier, 1)

        ctrl_layout.addLayout(actions_row)
        right_box.addWidget(ctrl_group)

        # 2. Grupo de las Esferas Hologénicas
        self.spheres_group = QGroupBox("Red Hologénica: 26 Nodos Activos")
        spheres_layout = QVBoxLayout(self.spheres_group)
        spheres_layout.setSpacing(6)

        # Barra de Filtros de Secuencias
        filter_bar = QHBoxLayout()
        filter_bar.addWidget(QLabel("Filtrar Secuencia:"))
        
        self.btn_filter_all = QPushButton("🌟 Todos (26)")
        self.btn_filter_all.clicked.connect(lambda: self._filter_spheres_view("Todas"))
        filter_bar.addWidget(self.btn_filter_all)

        self.btn_filter_act = QPushButton("🟢 Activación (4)")
        self.btn_filter_act.clicked.connect(lambda: self._filter_spheres_view("Activación"))
        filter_bar.addWidget(self.btn_filter_act)

        self.btn_filter_ven = QPushButton("💖 Venus (4)")
        self.btn_filter_ven.clicked.connect(lambda: self._filter_spheres_view("Venus"))
        filter_bar.addWidget(self.btn_filter_ven)

        self.btn_filter_per = QPushButton("💎 Abundancia (3)")
        self.btn_filter_per.clicked.connect(lambda: self._filter_spheres_view("Abundancia"))
        filter_bar.addWidget(self.btn_filter_per)

        self.btn_filter_env = QPushButton("🌿 Entorno (4)")
        self.btn_filter_env.clicked.connect(lambda: self._filter_spheres_view("Entorno"))
        self.btn_filter_env.setVisible(False)
        filter_bar.addWidget(self.btn_filter_env)

        self.btn_filter_not = QPushButton("⚖️ Polaridad NOT (11)")
        self.btn_filter_not.clicked.connect(lambda: self._filter_spheres_view("Polaridad NOT"))
        self.btn_filter_not.setVisible(False)
        filter_bar.addWidget(self.btn_filter_not)

        self.btn_filter_trans = QPushButton("🌌 Transpersonal (11)")
        self.btn_filter_trans.clicked.connect(lambda: self._filter_spheres_view("Transpersonal"))
        self.btn_filter_trans.setVisible(False)
        filter_bar.addWidget(self.btn_filter_trans)

        spheres_layout.addLayout(filter_bar)

        self.lbl_native_channels = QLabel("⚡ Canales Natales Cerrados: Calculando...")
        self.lbl_native_channels.setWordWrap(True)
        self.lbl_native_channels.setStyleSheet("font-size: 10px; color: #38bdf8; background: #071324; padding: 4px 8px; border-radius: 4px; border: 1px solid #0369a1;")
        spheres_layout.addWidget(self.lbl_native_channels)

        # Contenedor Scrolleable de las Tarjetas
        self.spheres_scroll = QScrollArea()
        self.spheres_scroll.setWidgetResizable(True)
        self.spheres_scroll.setStyleSheet("background: transparent; border: none;")

        self.cards_container = QWidget()
        self.cards_layout = QVBoxLayout(self.cards_container)
        self.cards_layout.setContentsMargins(2, 2, 2, 2)
        self.cards_layout.setSpacing(8)

        self.sphere_card_widgets = {}
        self.card_labels = {}

        for sph_name, meta in SPHERES_METADATA.items():
            card_widget = self._create_sphere_card(sph_name, meta)
            self.cards_layout.addWidget(card_widget)
            self.sphere_card_widgets[sph_name] = card_widget

        self.cards_layout.addStretch()
        self.spheres_scroll.setWidget(self.cards_container)
        spheres_layout.addWidget(self.spheres_scroll)

        right_box.addWidget(self.spheres_group, stretch=1)

        # 3. Interferencia de Onda Electromagnética en Tiempo Real (Δt Tránsitos)
        self.transits_box = QGroupBox("⚡ Interferencia de Onda Electromagnética en Tiempo Real (Δt Tránsitos)")
        transits_box_layout = QVBoxLayout(self.transits_box)
        transits_box_layout.setContentsMargins(8, 8, 8, 8)
        transits_box_layout.setSpacing(6)

        # Barra superior de la tarjeta de clima de tránsitos
        tb_header_row = QHBoxLayout()
        tb_header_row.setSpacing(6)
        self.lbl_transit_status_pill = QLabel("Modo Tránsitos inactivo")
        self.lbl_transit_status_pill.setStyleSheet("font-size: 11px; font-weight: bold; color: #94a3b8; background: #0f172a; padding: 3px 8px; border-radius: 4px; border: 1px solid #1e293b;")
        tb_header_row.addWidget(self.lbl_transit_status_pill)
        tb_header_row.addStretch()

        self.btn_expand_transits = QPushButton("⛶ Expandir")
        self.btn_expand_transits.setToolTip("Alternar entre vista compacta y extendida del reporte de tránsitos")
        self.btn_expand_transits.setStyleSheet("font-size: 10px; padding: 3px 8px; background: #0f172a; border: 1px solid #475569; color: #cbd5e1; border-radius: 4px;")
        self.btn_expand_transits.clicked.connect(self._toggle_transit_viewer_height)
        tb_header_row.addWidget(self.btn_expand_transits)

        btn_modal_transits = QPushButton("📖 Lectura Completa")
        btn_modal_transits.setToolTip("Abrir visor inmersivo de lectura completa en ventana dedicada")
        btn_modal_transits.setStyleSheet("font-size: 10px; padding: 3px 8px; background: #0f172a; border: 1px solid #a855f7; color: #c084fc; border-radius: 4px;")
        btn_modal_transits.clicked.connect(self._open_transits_fullscreen_modal)
        tb_header_row.addWidget(btn_modal_transits)

        btn_copy_transits = QPushButton("📋 Copiar")
        btn_copy_transits.setToolTip("Copia el reporte completo de interferencia de tránsitos al portapapeles")
        btn_copy_transits.setStyleSheet("font-size: 10px; padding: 3px 8px; background: #0f172a; border: 1px solid #38bdf8; color: #38bdf8; border-radius: 4px;")
        btn_copy_transits.clicked.connect(self._copy_transits_report)
        tb_header_row.addWidget(btn_copy_transits)

        btn_close_box = QPushButton("✕")
        btn_close_box.setToolTip("Cerrar recuadro y desactivar Modo Tránsitos en Vivo")
        btn_close_box.setStyleSheet("font-size: 11px; font-weight: bold; padding: 3px 7px; background: #1e293b; border: 1px solid #475569; color: #f87171; border-radius: 4px;")
        btn_close_box.clicked.connect(lambda: (self.btn_toggle_transits.setChecked(False), self._toggle_transits_mode()))
        tb_header_row.addWidget(btn_close_box)
        transits_box_layout.addLayout(tb_header_row)

        # Expansión 1: Time-Scrubber Interactivo de Tránsitos (±30 días = -720h a +720h, paso 1h)
        scrubber_row = QHBoxLayout()
        scrubber_row.setSpacing(8)
        self.lbl_transit_offset = QLabel("⏱️ Δt: 0 h (Ahora)")
        self.lbl_transit_offset.setStyleSheet("font-family: Consolas; font-size: 11px; font-weight: bold; color: #fbbf24; min-width: 145px;")
        scrubber_row.addWidget(self.lbl_transit_offset)

        self.slider_transit_scrubber = QSlider(Qt.Horizontal)
        self.slider_transit_scrubber.setRange(-720, 720)
        self.slider_transit_scrubber.setSingleStep(1)
        self.slider_transit_scrubber.setPageStep(24)
        self.slider_transit_scrubber.setValue(0)
        self.slider_transit_scrubber.setToolTip("Time-Scrubber (±30 días): Desliza entre -720 h y +720 h con paso de 1 h para explorar tránsitos pasados o futuros.")
        self.slider_transit_scrubber.valueChanged.connect(self._on_transit_scrubber_changed)
        scrubber_row.addWidget(self.slider_transit_scrubber, stretch=1)

        btn_transit_now = QPushButton("⏮ Ahora")
        btn_transit_now.setToolTip("Restablecer el Time-Scrubber a Δt = 0 h (Cielo Actual en Vivo)")
        btn_transit_now.setStyleSheet("font-size: 10px; font-weight: bold; padding: 3px 8px; background: #0f172a; border: 1px solid #fbbf24; color: #fbbf24; border-radius: 4px;")
        btn_transit_now.clicked.connect(lambda: self.slider_transit_scrubber.setValue(0))
        scrubber_row.addWidget(btn_transit_now)

        btn_next_channel = QPushButton("⏭ Próximo Canal")
        btn_next_channel.setToolTip("Salta al próximo instante en los siguientes 30 días donde un tránsito cierra un canal electromagnético.")
        btn_next_channel.setStyleSheet("font-size: 10px; font-weight: bold; padding: 3px 8px; background: #0f172a; border: 1px solid #00f0ff; color: #00f0ff; border-radius: 4px;")
        btn_next_channel.clicked.connect(self._jump_to_next_transit_channel)
        scrubber_row.addWidget(btn_next_channel)
        transits_box_layout.addLayout(scrubber_row)

        # Visor de texto enriquecido con scroll autónomo y formato HTML bioluminiscente
        self.txt_transit_weather = QTextBrowser()
        self.txt_transit_weather.setOpenExternalLinks(False)
        self.txt_transit_weather.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.txt_transit_weather.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.txt_transit_weather.setMinimumHeight(120)
        self.txt_transit_weather.setMaximumHeight(220)
        self.transit_viewer_expanded = False
        self.txt_transit_weather.setStyleSheet("""
            QTextBrowser {
                background-color: #080f1e;
                color: #e2e8f0;
                border: 1px solid #1e293b;
                border-left: 4px solid #334155;
                border-radius: 6px;
                padding: 8px 10px;
                font-size: 12px;
                line-height: 1.5;
            }
            QScrollBar:vertical {
                border: none;
                background: #090e18;
                width: 10px;
                margin: 0px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #334155;
                min-height: 25px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: #00f0ff;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        self.txt_transit_weather.setHtml(
            "<p style='color: #94a3b8; font-style: italic;'>"
            "Presiona el botón <b>«⚡ Modo Tránsitos (Δt Vivo)»</b> en la barra de controles para calcular las 13 posiciones del cielo de hoy "
            "y diagnosticar las interferencias de onda en tiempo real sobre tu matriz natal."
            "</p>"
        )
        transits_box_layout.addWidget(self.txt_transit_weather)
        right_box.addWidget(self.transits_box)
        self.transits_box.setVisible(False)  # Oculto por defecto hasta que se active el Modo Tránsitos

        # 4. Diagnóstico de Fronteras Difusas (Fuzzy Cusp)
        fuzzy_group = QGroupBox("Diagnóstico de Fronteras Difusas (Fuzzy Cusp)")
        fuzzy_layout = QVBoxLayout(fuzzy_group)
        self.lbl_fuzzy_status = QLabel("Estado cuántico: Evaluando...")
        self.lbl_fuzzy_status.setStyleSheet("font-size: 11px; color: #a855f7; background: #0f172a; padding: 6px; border-radius: 6px;")
        fuzzy_layout.addWidget(self.lbl_fuzzy_status)
        right_box.addWidget(fuzzy_group)

        # 5. Explorador Continuo Eclíptico (Opcional)
        slider_box = QHBoxLayout()
        self.lbl_slider_val = QLabel("Explorador Eclíptico Libre: 0.00°")
        self.lbl_slider_val.setStyleSheet("color: #00f0ff; font-weight: bold; font-size: 10px;")
        self.solar_slider = QSlider(Qt.Horizontal)
        self.solar_slider.setRange(0, 35999)
        self.solar_slider.valueChanged.connect(self._on_slider_solar_moved)
        slider_box.addWidget(self.lbl_slider_val)
        slider_box.addWidget(self.solar_slider)
        right_box.addLayout(slider_box)

        layout.addLayout(right_box, stretch=3)

        self.tabs.addTab(tab, "01. 🌐 Bio-Mandala & Efemérides")

    # ──────────────────────────────────────────────────────────────────────────
    # PESTAÑA 2: GEOMETRÍA DISCRETA DE 64 CLAVES & PUENTES
    # ──────────────────────────────────────────────────────────────────────────
    def _build_tab_discrete_geometry(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        layout.setSpacing(14)

        # Columna Izquierda: Inspector de Partícula + Matriz del Hipercubo Booleano 8x8
        left_box = QVBoxLayout()
        left_box.setSpacing(8)

        picker_row = QHBoxLayout()
        picker_row.addWidget(QLabel("Seleccionar Vórtice Resonante (Operador 6-Bit):"))
        self.spin_key_select = QSpinBox()
        self.spin_key_select.setRange(1, 64)
        self.spin_key_select.setValue(31)
        self.spin_key_select.valueChanged.connect(self._on_key_selected)
        picker_row.addWidget(self.spin_key_select)
        
        picker_row.addWidget(QLabel("Línea:"))
        self.spin_line_select = QSpinBox()
        self.spin_line_select.setRange(1, 6)
        self.spin_line_select.setValue(1)
        self.spin_line_select.valueChanged.connect(self._on_key_selected)
        picker_row.addWidget(self.spin_line_select)
        left_box.addLayout(picker_row)

        # Tarjeta de Morfología
        morph_group = QGroupBox("Morfología del Operador (Vórtice Resonante de 6 Bits)")
        morph_layout = QVBoxLayout(morph_group)
        morph_layout.setSpacing(4)

        self.lbl_key_title = QLabel("VÓRTICE RESONANTE 31: ARROGANCIA + LIDERAZGO + HUMILDAD")
        self.lbl_key_title.setStyleSheet("font-size: 13px; font-weight: bold; color: #00f0ff;")
        morph_layout.addWidget(self.lbl_key_title)

        self.lbl_bits_display = QLabel("BITS: 0 0 1 1 1 0")
        self.lbl_bits_display.setStyleSheet("font-family: Consolas; font-size: 16px; font-weight: bold; color: #fbbf24; letter-spacing: 4px; padding: 2px 0;")
        morph_layout.addWidget(self.lbl_bits_display)

        # Trigramas
        self.lbl_trigram_lower = QLabel("Trigrama Inferior (Bits 1,2,3): Montaña (Gèn ☶) - Sustrato bio-somático")
        self.lbl_trigram_lower.setStyleSheet("font-size: 11px; color: #a7f3d0; background: #0f172a; padding: 4px; border-radius: 4px;")
        morph_layout.addWidget(self.lbl_trigram_lower)

        self.lbl_trigram_upper = QLabel("Trigrama Superior (Bits 4,5,6): Lago (Duì ☱) - Interfaz ambiental y proyección")
        self.lbl_trigram_upper.setStyleSheet("font-size: 11px; color: #93c5fd; background: #0f172a; padding: 4px; border-radius: 4px;")
        morph_layout.addWidget(self.lbl_trigram_upper)

        # Antípoda Inversa (NOT) & Clúster Bioquímico
        self.lbl_pair_info = QLabel("Antípoda Inversa (Inversor Lógico NOT): Vórtice Resonante 41 [110001]")
        self.lbl_pair_info.setStyleSheet("font-size: 11px; color: #f472b6; font-weight: bold; margin-top: 2px;")
        morph_layout.addWidget(self.lbl_pair_info)

        self.lbl_ring_info = QLabel(f"Clúster Bioquímico: {resolve_cluster_name(CORE64_CATALOG.get(31, {}).get('ring', ''))}")
        self.lbl_ring_info.setStyleSheet("font-size: 11px; color: #c084fc;")
        morph_layout.addWidget(self.lbl_ring_info)

        # 5 Propiedades de la Partícula
        self.txt_particle_properties = QTextEdit()
        self.txt_particle_properties.setReadOnly(True)
        self.txt_particle_properties.setMinimumHeight(130)
        morph_layout.addWidget(self.txt_particle_properties, stretch=1)

        left_box.addWidget(morph_group, stretch=1)

        # Expansión 4: Matriz Interactiva del Hipercubo Booleano 8×8 + Selector de Capa
        hc_ctrl_row = QHBoxLayout()
        hc_ctrl_row.addWidget(QLabel("Capa Hipercubo 8×8:"))
        self.combo_hypercube_mode = QComboBox()
        self.combo_hypercube_mode.addItem("Distancia de Hamming (DH)", "hamming")
        self.combo_hypercube_mode.addItem("Clúster Bioquímico (Codones)", "cluster")
        self.combo_hypercube_mode.addItem("Densidad Yang (0–6 Bits)", "yang")
        self.combo_hypercube_mode.currentIndexChanged.connect(
            lambda _: self.hypercube_view.set_color_mode(self.combo_hypercube_mode.currentData())
        )
        hc_ctrl_row.addWidget(self.combo_hypercube_mode, stretch=1)
        left_box.addLayout(hc_ctrl_row)

        self.hypercube_view = BooleanHypercubeMatrixView()
        self.hypercube_view.vortexSelected.connect(self._on_hypercube_vortex_clicked)
        self.hypercube_view.vortexBridgeBSelected.connect(self._on_hypercube_bridge_b_clicked)
        left_box.addWidget(self.hypercube_view, stretch=0)

        layout.addLayout(left_box, stretch=3)

        # Columna Derecha: Simulador de Puentes Multipartícula
        right_box = QVBoxLayout()
        right_box.setSpacing(12)

        bridge_ctrl = QGroupBox("Simulador de Puentes e Interferencia (2 o Más Vórtices Resonantes)")
        bridge_layout = QVBoxLayout(bridge_ctrl)

        sel_row = QHBoxLayout()
        sel_row.addWidget(QLabel("Partícula A (Emisor):"))
        self.spin_bridge_a = QSpinBox()
        self.spin_bridge_a.setRange(1, 64)
        self.spin_bridge_a.setValue(31)
        self.spin_bridge_a.valueChanged.connect(self._update_bridge_simulator)
        sel_row.addWidget(self.spin_bridge_a)

        sel_row.addWidget(QLabel("Partícula B (Receptor):"))
        self.spin_bridge_b = QSpinBox()
        self.spin_bridge_b.setRange(1, 64)
        self.spin_bridge_b.setValue(41)
        self.spin_bridge_b.valueChanged.connect(self._update_bridge_simulator)
        sel_row.addWidget(self.spin_bridge_b)

        sel_row.addWidget(QLabel("Tríada C:"))
        self.spin_bridge_c = QSpinBox()
        self.spin_bridge_c.setRange(0, 64)
        self.spin_bridge_c.setValue(0)
        self.spin_bridge_c.setSpecialValueText("Off (Par)")
        self.spin_bridge_c.valueChanged.connect(self._update_bridge_simulator)
        sel_row.addWidget(self.spin_bridge_c)
        bridge_layout.addLayout(sel_row)

        self.bridge_view = MultiParticleBridgeView()
        bridge_layout.addWidget(self.bridge_view)

        self.txt_bridge_report = QTextEdit()
        self.txt_bridge_report.setReadOnly(True)
        self.txt_bridge_report.setMaximumHeight(140)
        bridge_layout.addWidget(self.txt_bridge_report)

        right_box.addWidget(bridge_ctrl)
        layout.addLayout(right_box, stretch=3)

        self.tabs.addTab(tab, "02. 🔷 Geometría de Vórtices Resonantes")

    # ──────────────────────────────────────────────────────────────────────────
    # PESTAÑA 3: VECTOR DE ESTADO DINÁMICO S = [E, C, R]
    # ──────────────────────────────────────────────────────────────────────────
    def _build_tab_state_vector(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        layout.setSpacing(16)

        # Panel Izquierdo: Controles de los 3 Deslizadores de Estado
        left_box = QVBoxLayout()
        left_box.setSpacing(14)

        slider_group = QGroupBox("Calibración del Vector de Estado S = [E, C, R] ∈ [0, 1]")
        slider_layout = QVBoxLayout(slider_group)

        # E (Entropía)
        self.lbl_e_val = QLabel("E (Entropía): 0.35 - Fricción somática y rumiación reactiva")
        self.lbl_e_val.setStyleSheet("color: #f87171; font-weight: bold;")
        self.slider_e = QSlider(Qt.Horizontal)
        self.slider_e.setRange(0, 100)
        self.slider_e.setValue(35)
        self.slider_e.valueChanged.connect(self._on_state_vector_changed)
        slider_layout.addWidget(self.lbl_e_val)
        slider_layout.addWidget(self.slider_e)

        # C (Coherencia)
        self.lbl_c_val = QLabel("C (Coherencia): 0.75 - Capacidad de estructurar artefactos y límites")
        self.lbl_c_val.setStyleSheet("color: #38bdf8; font-weight: bold;")
        self.slider_c = QSlider(Qt.Horizontal)
        self.slider_c.setRange(0, 100)
        self.slider_c.setValue(75)
        self.slider_c.valueChanged.connect(self._on_state_vector_changed)
        slider_layout.addWidget(self.lbl_c_val)
        slider_layout.addWidget(self.slider_c)

        # R (Resonancia)
        self.lbl_r_val = QLabel("R (Resonancia): 0.80 - Reposo basal de mínima acción y silencio sin culpa")
        self.lbl_r_val.setStyleSheet("color: #c084fc; font-weight: bold;")
        self.slider_r = QSlider(Qt.Horizontal)
        self.slider_r.setRange(0, 100)
        self.slider_r.setValue(80)
        self.slider_r.valueChanged.connect(self._on_state_vector_changed)
        slider_layout.addWidget(self.lbl_r_val)
        slider_layout.addWidget(self.slider_r)

        # Botones de presets rápidos
        preset_row = QHBoxLayout()
        btn_preset_shadow = QPushButton("Simular Colapso Entrópico (E➔1, C➔0)")
        btn_preset_shadow.clicked.connect(lambda: self._set_state_preset(0.95, 0.10, 0.20))
        preset_row.addWidget(btn_preset_shadow)

        btn_preset_bypass = QPushButton("Simular Spiritual Bypass (R➔1, C➔0)")
        btn_preset_bypass.clicked.connect(lambda: self._set_state_preset(0.20, 0.10, 0.95))
        preset_row.addWidget(btn_preset_bypass)

        btn_preset_gift = QPushButton("Simular Coherencia Integrada (C➔1, R➔1)")
        btn_preset_gift.setObjectName("btnNeonGold")
        btn_preset_gift.clicked.connect(lambda: self._set_state_preset(0.25, 0.90, 0.85))
        preset_row.addWidget(btn_preset_gift)
        slider_layout.addLayout(preset_row)

        left_box.addWidget(slider_group)

        # Tarjeta de Prescripción Somática y Acción Requerida
        presc_group = QGroupBox("Prescripción Somática & Acción Requerida")
        presc_layout = QVBoxLayout(presc_group)
        self.lbl_presc_action = QLabel("Cargando acción de fase...")
        self.lbl_presc_action.setWordWrap(True)
        self.lbl_presc_action.setStyleSheet("font-size: 13px; color: #f8fafc; background: #0f172a; padding: 12px; border-radius: 8px; border-left: 4px solid #00f0ff;")
        presc_layout.addWidget(self.lbl_presc_action)
        left_box.addWidget(presc_group)

        # Curva Histórica de Trayectoria [E, C, R, Y] desde Diario de Evolución
        traj_group = QGroupBox("Trayectoria Histórica & Rendimiento Acoplado (Φ_Δt)")
        traj_layout = QVBoxLayout(traj_group)
        self.lbl_coupled_yield = QLabel("Rendimiento Acoplado: --")
        self.lbl_coupled_yield.setStyleSheet("font-family: Consolas; font-size: 11px; color: #4ade80;")
        traj_layout.addWidget(self.lbl_coupled_yield)
        self.state_trajectory_view = StateTrajectoryView()
        traj_layout.addWidget(self.state_trajectory_view)
        btn_refresh_traj = QPushButton("🔄 Sincronizar Curva del Diario")
        btn_refresh_traj.clicked.connect(self._refresh_state_trajectory)
        traj_layout.addWidget(btn_refresh_traj)
        left_box.addWidget(traj_group)

        self._refresh_state_trajectory()
        layout.addLayout(left_box, stretch=3)

        # Panel Derecho: Visualizador Tacómetro Bio-Métrico
        right_box = QVBoxLayout()
        self.bio_gauge = StateVectorBioGauge()
        right_box.addWidget(self.bio_gauge)
        
        lbl_formula = QLabel("Fórmula: Rendimiento Biológico = (C · R) / (E + ε)\nε = 0.05 (Constante de regularización bio-física)")
        lbl_formula.setStyleSheet("font-family: Consolas; font-size: 11px; color: #94a3b8; background: #0f172a; padding: 8px; border-radius: 6px;")
        right_box.addWidget(lbl_formula)

        layout.addLayout(right_box, stretch=2)

        self.tabs.addTab(tab, "03. ⚡ Vector de Estado [E,C,R]")

    # ──────────────────────────────────────────────────────────────────────────
    # PESTAÑA 4: CO-CREACIÓN HUMANO-IA (EL MAPA DE SITUACIÓN)
    # ──────────────────────────────────────────────────────────────────────────
    def _build_tab_human_ai_cocreation(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setSpacing(12)

        splitter = QSplitter(Qt.Horizontal)

        # ── Columna Izquierda: Protocolo de Ingesta (Hardware, Firmware, Runtime) ──
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(10)

        # Capa 1: HARDWARE (Inmutable / Calculado)
        hw_group = QGroupBox("Capa 1: HARDWARE (Inmutable / Calculado)")
        hw_layout = QGridLayout(hw_group)

        hw_layout.addWidget(QLabel("Nodo a Diagnosticar:"), 0, 0)
        self.combo_active_sphere = QComboBox()
        self.combo_active_sphere.addItems(list(SPHERES_METADATA.keys()))
        self.combo_active_sphere.currentTextChanged.connect(self._on_cocreation_sphere_changed)
        hw_layout.addWidget(self.combo_active_sphere, 0, 1)

        hw_layout.addWidget(QLabel("Alcance Telemetría:"), 5, 0)
        self.combo_telemetry_scope = QComboBox()
        self.combo_telemetry_scope.addItems(["Nodo Individual", "Eje Bipolar (Nodo + Par NOT)", "Matriz Completa (26 Nodos + Canales)"])
        hw_layout.addWidget(self.combo_telemetry_scope, 5, 1)

        self.lbl_hw_key_badge = QLabel("Vórtice Resonante: 31.1 (Topología '001110')")
        self.lbl_hw_key_badge.setStyleSheet("font-family: Consolas; font-weight: bold; color: #00f0ff;")
        hw_layout.addWidget(self.lbl_hw_key_badge, 1, 0, 1, 2)

        self.lbl_hw_impact = QLabel("Área de impacto: Anclaje somático, inmunidad, cimientos biológicos.")
        self.lbl_hw_impact.setStyleSheet("font-size: 11px; color: #94a3b8;")
        hw_layout.addWidget(self.lbl_hw_impact, 2, 0, 1, 2)

        # 1. Auditoría de Interfaz por Puerto / Capa (.1 a .6)
        self.lbl_hw_line_interface = QLabel("🔌 Puerto de Interfaz: Evaluando...")
        self.lbl_hw_line_interface.setStyleSheet("font-size: 11px; color: #38bdf8; background: #0c1829; padding: 5px 8px; border-radius: 4px; border: 1px solid #0369a1;")
        self.lbl_hw_line_interface.setWordWrap(True)
        hw_layout.addWidget(self.lbl_hw_line_interface, 3, 0, 1, 2)

        # 2. Auditoría de la Antípoda Inversa (NOT)
        self.lbl_hw_not_pair = QLabel("⚖️ Antípoda Inversa NOT: Evaluando...")
        self.lbl_hw_not_pair.setStyleSheet("font-family: Consolas; font-size: 11px; color: #f472b6; background: #1a0f21; padding: 5px 8px; border-radius: 4px; border: 1px solid #831843;")
        self.lbl_hw_not_pair.setWordWrap(True)
        hw_layout.addWidget(self.lbl_hw_not_pair, 4, 0, 1, 2)
        left_layout.addWidget(hw_group)

        # Capa 2: FIRMWARE (Semilla Algorítmica / Por Defecto)
        fw_group = QGroupBox("Capa 2: FIRMWARE (Semilla Algorítmica / Por Defecto)")
        fw_layout = QVBoxLayout(fw_group)
        self.lbl_fw_name = QLabel("Operador de Síntesis: Coherencia de Liderazgo")
        self.lbl_fw_name.setStyleSheet("font-weight: bold; color: #fbbf24;")
        fw_layout.addWidget(self.lbl_fw_name)

        self.lbl_fw_function = QLabel("Función Orquestadora: Conducción basada en datos y hechos; absorbe la entropía reactiva y reposa en resonancia basal.")
        self.lbl_fw_function.setStyleSheet("font-size: 11px; color: #cbd5e1; background: #0f172a; padding: 6px; border-radius: 4px;")
        fw_layout.addWidget(self.lbl_fw_function)

        self.lbl_fw_not_audit = QLabel("🔍 Auditoría de Contrapeso NOT: Evaluando...")
        self.lbl_fw_not_audit.setStyleSheet("font-size: 10px; color: #f472b6; font-style: italic; background: #130919; padding: 4px; border-radius: 4px;")
        self.lbl_fw_not_audit.setWordWrap(True)
        fw_layout.addWidget(self.lbl_fw_not_audit)
        left_layout.addWidget(fw_group)

        # Capa 3: RUNTIME (Activo / Input Humano)
        rt_group = QGroupBox("Capa 3: RUNTIME (Activo / Input Humano)")
        rt_layout = QVBoxLayout(rt_group)

        rt_layout.addWidget(QLabel("Input A: La Escena (Situación real de fricción, conflicto o proyecto actual):"))
        self.txt_runtime_scene = QTextEdit()
        self.txt_runtime_scene.setPlaceholderText("Describe la escena concreta donde experimentas tensión o estás decidiendo un rumbo de acción...")
        self.txt_runtime_scene.setMaximumHeight(85)
        rt_layout.addWidget(self.txt_runtime_scene)

        rt_layout.addWidget(QLabel("Input B: Mi Coherencia Co-Creada (Protocolo conductual tangible para esta escena):"))
        self.txt_runtime_gift = QTextEdit()
        self.txt_runtime_gift.setPlaceholderText("¿Cuál es tu protocolo de acción concreto? Define límites, reglas de decisión, artefactos o código...")
        self.txt_runtime_gift.setMaximumHeight(75)
        rt_layout.addWidget(self.txt_runtime_gift)

        btn_run_telemetry = QPushButton("🚀 Ejecutar Telemetría de Fase y Generar Mapa de Situación")
        btn_run_telemetry.setObjectName("btnNeonViolet")
        btn_run_telemetry.setStyleSheet("font-size: 13px; padding: 10px;")
        btn_run_telemetry.clicked.connect(self._run_ai_telemetry)
        rt_layout.addWidget(btn_run_telemetry)

        left_layout.addWidget(rt_group)
        left_layout.addStretch()
        splitter.addWidget(left_widget)

        # ── Columna Derecha: Output de Telemetría AI & Exit-Gate Soberano ──
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(10)

        out_group = QGroupBox("Mapa de Situación e Informe de Telemetría de Fase (IA)")
        out_layout = QVBoxLayout(out_group)

        self.txt_ai_output = QTextEdit()
        self.txt_ai_output.setReadOnly(True)
        self.txt_ai_output.setPlaceholderText("Aquí aparecerá el diagnóstico estructurado de la IA: Estado de Fase, Auditoría de la Coherencia Co-Creada, Flujo del Puente, Acción de Calibración y el Exit-Gate...")
        out_layout.addWidget(self.txt_ai_output)

        # Barra de Botones del Diario de Evolución
        journal_bar = QHBoxLayout()
        btn_save_journal = QPushButton("📓 Guardar en Diario de Evolución")
        btn_save_journal.setToolTip("Archiva esta telemetría, fecha, escena y acción física en tu bitácora de evolución personal")
        btn_save_journal.setStyleSheet("background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #059669, stop:1 #047857); border: 1px solid #10b981; color: #ffffff; font-weight: bold; padding: 7px 12px;")
        btn_save_journal.clicked.connect(self._save_to_evolution_journal)
        journal_bar.addWidget(btn_save_journal)

        btn_view_journal = QPushButton("📂 Ver / Exportar Bitácora")
        btn_view_journal.setToolTip("Abre el visualizador de tu Diario de Evolución para revisar o exportar tus sesiones pasadas")
        btn_view_journal.setStyleSheet("background: #0f172a; border: 1px solid #38bdf8; color: #38bdf8; font-weight: bold; padding: 7px 12px;")
        btn_view_journal.clicked.connect(self._open_evolution_journal_dialog)
        journal_bar.addWidget(btn_view_journal)

        btn_copy_ai = QPushButton("📋 Copiar Telemetría")
        btn_copy_ai.setToolTip("Copia el texto del informe generado al portapapeles")
        btn_copy_ai.clicked.connect(self._copy_ai_output)
        journal_bar.addWidget(btn_copy_ai)
        out_layout.addLayout(journal_bar)

        # Exit-Gate interactivo
        exit_box = QFrame()
        exit_box.setStyleSheet("background: #0f172a; border: 1px solid #334155; border-radius: 8px; padding: 8px;")
        exit_layout = QVBoxLayout(exit_box)
        
        lbl_exit_title = QLabel("⛔ PROTOCOLO DE SALIDA SOBERANA (EXIT-GATE)")
        lbl_exit_title.setStyleSheet("font-weight: bold; color: #f43f5e;")
        exit_layout.addWidget(lbl_exit_title)

        exit_row = QHBoxLayout()
        self.txt_action_60m = QLineEdit()
        self.txt_action_60m.setPlaceholderText("Acción física inmediata que ejecutaré en los próximos 60 minutos...")
        exit_row.addWidget(self.txt_action_60m)

        btn_close_session = QPushButton("Cerrar Sesión & Desconectar")
        btn_close_session.setStyleSheet("background: #be123c; border-color: #f43f5e;")
        btn_close_session.clicked.connect(self._exit_gate_sovereign_close)
        exit_row.addWidget(btn_close_session)
        exit_layout.addLayout(exit_row)

        timer_row = QHBoxLayout()
        self.lbl_timer_60m = QLabel("60:00")
        self.lbl_timer_60m.setStyleSheet("font-family: Consolas; font-size: 13px; font-weight: bold; color: #fbbf24; min-width: 56px;")
        timer_row.addWidget(self.lbl_timer_60m)
        self.btn_timer_60m = QPushButton("⏱️ Iniciar 60m")
        self.btn_timer_60m.clicked.connect(self._toggle_exit_gate_timer)
        timer_row.addWidget(self.btn_timer_60m)
        btn_mark_done = QPushButton("✅ Marcar Último Exit-Gate Cumplido")
        btn_mark_done.clicked.connect(self._mark_latest_exit_gate_completed)
        timer_row.addWidget(btn_mark_done)
        timer_row.addStretch()
        exit_layout.addLayout(timer_row)

        self._exit_gate_remaining_sec = 3600
        self._exit_gate_timer = QTimer(self)
        self._exit_gate_timer.timeout.connect(self._tick_exit_gate_timer)

        out_layout.addWidget(exit_box)
        right_layout.addWidget(out_group)
        splitter.addWidget(right_widget)

        splitter.setSizes([500, 650])
        layout.addWidget(splitter)

        self.tabs.addTab(tab, "04. 🤖 Co-Creación IA & Mapa")

    # ──────────────────────────────────────────────────────────────────────────
    # PESTAÑA 5: RADAR HOLOGRÁFICO DE EMBEDDINGS (OLLAMA AI)
    # ──────────────────────────────────────────────────────────────────────────
    def _build_tab_holographic_radar(self):
        tab = QWidget()
        layout = QHBoxLayout(tab)
        layout.setSpacing(14)

        # Panel Izquierdo: Visualizador de Radar Polar 2D Interactivo
        left_box = QVBoxLayout()
        self.radar_view = HolographicRadarView()
        self.radar_view.vortexClicked.connect(self._on_radar_vortex_clicked)
        left_box.addWidget(self.radar_view)
        
        btn_recalc_embeds = QPushButton("🔄 Sincronizar Embeddings con Ollama")
        btn_recalc_embeds.setObjectName("btnNeonGold")
        btn_recalc_embeds.clicked.connect(self._recalculate_embeddings)
        left_box.addWidget(btn_recalc_embeds)
        layout.addLayout(left_box, stretch=3)

        # Panel Derecho: Tabla de Resonancia Semántica
        right_box = QVBoxLayout()
        res_group = QGroupBox("Top Vórtices Resonantes en Resonancia Semántica con tu Situación Actual")
        res_layout = QVBoxLayout(res_group)

        self.table_semantic = QTableWidget()
        self.table_semantic.setColumnCount(4)
        self.table_semantic.setHorizontalHeaderLabels(["Vórtice Resonante", "Coherencia (C)", "Clúster Bioquímico", "Similitud Cos"])
        self.table_semantic.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        res_layout.addWidget(self.table_semantic)

        self.lbl_embed_info = QLabel("Cálculo activo mediante vectores de alta dimensión proyectados en el plano latente.")
        self.lbl_embed_info.setStyleSheet("font-size: 11px; color: #94a3b8;")
        res_layout.addWidget(self.lbl_embed_info)

        right_box.addWidget(res_group)
        layout.addLayout(right_box, stretch=3)

        self.tabs.addTab(tab, "05. 📡 Radar de Embeddings")

    # ──────────────────────────────────────────────────────────────────────────
    # PESTAÑA 6: DIRECTIVAS DE SISTEMA & MANUAL TEÓRICO
    # ──────────────────────────────────────────────────────────────────────────
    def _build_tab_theory_and_directives(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        sub_tabs = QTabWidget()
        sub_tabs.setStyleSheet("""
            QTabBar::tab {
                background: #0b111e;
                color: #94a3b8;
                padding: 7px 18px;
                font-size: 11px;
                border-radius: 6px;
                border: 1px solid #1e293b;
                margin-right: 4px;
            }
            QTabBar::tab:selected {
                background: #1e293b;
                color: #00f0ff;
                border: 1px solid #00f0ff;
                font-weight: bold;
            }
        """)

        # ── SUB-PESTAÑA 1: EDITOR INTERACTIVO DE DIRECTIVAS DEL SISTEMA (SYSTEM PROMPT IA) ──
        subtab_directives = QWidget()
        dir_layout = QVBoxLayout(subtab_directives)
        dir_layout.setContentsMargins(8, 8, 8, 8)
        dir_layout.setSpacing(8)

        # Barra superior con estado y herramientas de guardado/carga
        tools_layout = QHBoxLayout()
        tools_layout.setSpacing(8)

        lbl_title = QLabel("🛠️ Mapa de Sistema & Directivas IA (Interactivo y Vivo):")
        lbl_title.setStyleSheet("font-weight: bold; color: #38bdf8; font-size: 12px;")
        tools_layout.addWidget(lbl_title)

        self.lbl_prompt_sync_status = QLabel("🟢 Directivas Activas Sincronizadas")
        self.lbl_prompt_sync_status.setStyleSheet("color: #4ade80; font-size: 11px; font-weight: bold;")
        tools_layout.addWidget(self.lbl_prompt_sync_status)

        tools_layout.addStretch()

        self.combo_directive_preset = QComboBox()
        self.combo_directive_preset.addItems(list(OllamaTelemetryWorker.DIRECTIVE_PRESETS.keys()))
        self.combo_directive_preset.currentTextChanged.connect(self._on_directive_preset_selected)
        tools_layout.addWidget(self.combo_directive_preset)

        btn_apply = QPushButton("💾 Aplicar a la IA")
        btn_apply.setToolTip("Guarda y activa inmediatamente estas directivas en el motor de telemetría de Ollama.")
        btn_apply.clicked.connect(self._apply_system_directives)
        tools_layout.addWidget(btn_apply)

        btn_load = QPushButton("📂 Cargar (.md / .txt)")
        btn_load.setToolTip("Cargar un archivo de directivas personalizadas desde el disco.")
        btn_load.clicked.connect(self._load_system_directives_from_file)
        tools_layout.addWidget(btn_load)

        btn_save = QPushButton("💾 Guardar como...")
        btn_save.setToolTip("Guardar las directivas actuales en un archivo Markdown.")
        btn_save.clicked.connect(self._save_system_directives_to_file)
        tools_layout.addWidget(btn_save)

        btn_reset = QPushButton("🔄 Restaurar Soberano (v4.0)")
        btn_reset.setToolTip("Restaura el System Prompt soberano v4.0 de HEXA-MATRIX CORE.")
        btn_reset.clicked.connect(self._reset_system_directives)
        tools_layout.addWidget(btn_reset)

        dir_layout.addLayout(tools_layout)

        # Explicación de interactividad y dinamismo
        lbl_desc = QLabel(
            "💡 Este editor contiene el mapa ontológico, reglas de auditoría de conducta y formato de salida del sistema. "
            "Al ser HEXA-MATRIX un sistema interactivo y en evolución, puedes editar axiomas, añadir tus propias reglas, "
            "ajustar el protocolo de fase o redefinir el exit-gate. Cualquier cambio se inyecta directamente "
            "al modelo de IA seleccionado para telemetría."
        )
        lbl_desc.setWordWrap(True)
        lbl_desc.setStyleSheet("font-size: 11px; color: #94a3b8; background: #0b111e; padding: 6px 10px; border-radius: 6px; border: 1px solid #1e293b;")
        dir_layout.addWidget(lbl_desc)

        # Editor de texto editable
        self.txt_system_directives = QTextEdit()
        self.txt_system_directives.setReadOnly(False)
        self.txt_system_directives.setStyleSheet("""
            QTextEdit {
                font-family: Consolas, 'Courier New', monospace;
                font-size: 12px;
                color: #e2e8f0;
                background-color: #080d17;
                border: 1px solid #1e293b;
                border-radius: 6px;
                padding: 10px;
                selection-background-color: #0284c7;
            }
            QTextEdit:focus {
                border: 1px solid #00f0ff;
            }
        """)
        self.txt_system_directives.setPlainText(self.active_system_prompt)
        self.txt_system_directives.textChanged.connect(self._on_system_directives_text_changed)
        dir_layout.addWidget(self.txt_system_directives)

        sub_tabs.addTab(subtab_directives, "🛠️ Editor de Directivas del Sistema (System Prompt IA)")

        # ── SUB-PESTAÑA 2: MANUAL TEÓRICO & FUNDAMENTOS MATEMÁTICOS ──
        subtab_theory = QWidget()
        th_layout = QVBoxLayout(subtab_theory)
        th_layout.setContentsMargins(8, 8, 8, 8)

        txt_theory = QTextEdit()
        txt_theory.setReadOnly(True)
        txt_theory.setStyleSheet("""
            QTextEdit {
                font-family: Consolas, monospace;
                font-size: 12px;
                color: #e2e8f0;
                background: #080d17;
                border: 1px solid #1e293b;
                border-radius: 6px;
                padding: 10px;
            }
        """)

        theory_content = """╔══════════════════════════════════════════════════════════════════════════════════════╗
║ FUNDAMENTOS MATEMÁTICOS, CELESTES Y FÍSICOS IMPLEMENTADOS (v4.0 SOBERANA)            ║
╚══════════════════════════════════════════════════════════════════════════════════════╝

1. NORMALIZACIÓN TEMPORAL (UTC / TT ΔT) Y EFEMÉRIDES APARENTES JPL/VSOP87:
   - Coordenada cósmica absoluta: UTC = Hora Local - Offset de Huso Horario.
   - Separación rigurosa de escalas dinámicas: ΔT = TT - UTC (polinomios NASA / Espenak–Meeus),
     distinguiendo rotación terrestre (JD_UTC) y dinámica orbital (JD_TT).
   - Longitudes geocéntricas tropicales aparentes con retardo de tiempo-luz (τ = Δ/c),
     nutación IAU, aberración anual e inclusión de Quirón.
   - Eje Consciente / Natal: Sol Natal y Tierra Natal (+180°).

2. RETROCESO DE ARCO SOLAR EXACTO DE 88° (SEGUNDA LEY DE KEPLER):
   - El Sol no viaja a velocidad angular constante a lo largo del año (órbita elíptica de la Tierra).
   - Raíz resuelta deterministamente por método de Newton-Raphson en escala TT tal que:
     λ_odot(t_prenatal) = (λ_odot(t_0) - 88.0°) mod 360°.
   - Eje Inconsciente / Pre-natal: Sol Pre-natal (-88° Arc Shift) y Tierra Pre-natal (+180°).
   - Días de retroceso Kepler: ~88 días reales en tiempo continuo.

3. LUNA DE JEAN MEEUS CAP. 47, PARALAJE TOPOCÉNTRICO WGS84 3D Y NODO VERDADERO/MEDIO:
   - Serie lunar truncada de Meeus Cap. 47 (30 términos longitud/distancia, 20 términos latitud).
   - Corrección topocéntrica elipsoidal 3D WGS84 (ángulo de paralaje hasta ~0.95°, equivalente a 1 Línea).
   - Soporte seleccionable entre Nodo Lunar Verdadero (osculante) y Nodo Medio.

4. CUANTIZACIÓN MODULAR EN EL HEXA-MANDALA Y SUBESTRUCTURA CUÁNTICA V.L.C.T.B:
   - Anclado en θ_0 ≈ 302.0° (aprox 2° Acuario, Vórtice 41 codón de inicio de metionina).
   - 5 niveles fractales: Vórtice (64, 5.625°) → Línea (6, 0.9375°) → Color (6, 0.15625°)
     → Tono (6, 0.02604°) → Base (5, 0.00521°), con margen temporal a cúspide (±min).
   - Fronteras Difusas: Interpolación suave diferenciable C¹ cuando dist(cúspide) < 0.1°.

5. ÁLGEBRA BOOLEANA 6-BIT, HIPERCUBO Q₆ Y CANALES NATALES INTERNOS:
   - Biyección exacta de 64 Vórtices Resonantes sobre 2⁶ palabras binarias (000000..111111).
   - Operaciones booleanas completas: NOT (antípoda DH = 6), AND, OR, XOR y distancia de Hamming DH.
   - Detección automática de canales electromagnéticos natales cerrados, ejes NOT internos y tríadas.

6. LA ECUACIÓN DE ESTADO COTIDIANA Y RENDIMIENTO ACOPLADO:
   - Vector S = [E, C, R] ∈ [0, 1]³
   - E (Entropía): Fase Entrópica, fricción somática y rumiación reactiva.
   - C (Coherencia): Fase Coherente, capacidad directiva de traducir tensión en artefacto estructurado.
   - R (Resonancia): Fase Resonante, reposo de mínima acción sin culpa, disipación y superconducción.
   - Rendimiento Base Y = (C · R) / (E + ε), con ε = 0.05.
   - Rendimiento Acoplado η_acoplado: integra presión ambiental de tránsitos Φ_Δt y conductividad de red k_red.
"""
        txt_theory.setPlainText(theory_content)
        th_layout.addWidget(txt_theory)

        sub_tabs.addTab(subtab_theory, "📐 Manual Teórico & Fundamentos Físicos")

        # ── SUB-PESTAÑA 3: INSPECTOR DE PAYLOAD JSON EN VIVO ──
        subtab_payload = QWidget()
        pl_layout = QVBoxLayout(subtab_payload)
        btn_refresh_pl = QPushButton("🔄 Refrescar Payload JSON en Vivo")
        btn_refresh_pl.clicked.connect(self._refresh_payload_inspector)
        pl_layout.addWidget(btn_refresh_pl)
        self.txt_payload_inspector = QTextEdit()
        self.txt_payload_inspector.setReadOnly(True)
        self.txt_payload_inspector.setStyleSheet("font-family: Consolas, monospace; font-size: 11px; background: #080d17; color: #7dd3fc;")
        pl_layout.addWidget(self.txt_payload_inspector)
        sub_tabs.addTab(subtab_payload, "🔬 Inspector Payload JSON en Vivo")

        layout.addWidget(sub_tabs)
        self.tabs.addTab(tab, "07. 📖 Directivas & Manual")

    def _on_system_directives_text_changed(self):
        """Notifica visualmente si hay cambios pendientes de confirmación formal en el editor."""
        self.active_system_prompt = self.txt_system_directives.toPlainText()
        self.lbl_prompt_sync_status.setText("🟢 Sincronizado en tiempo real con IA")
        self.lbl_prompt_sync_status.setStyleSheet("color: #4ade80; font-size: 11px; font-weight: bold;")

    def _apply_system_directives(self):
        """Aplica y valida formalmente el contenido del editor como System Prompt de IA."""
        self.active_system_prompt = self.txt_system_directives.toPlainText()
        self.lbl_prompt_sync_status.setText("🟢 Directivas Activas Sincronizadas")
        self.lbl_prompt_sync_status.setStyleSheet("color: #4ade80; font-size: 11px; font-weight: bold;")
        self.statusBar().showMessage("✅ Directivas del Sistema aplicadas exitosamente para el motor de IA.")
        QMessageBox.information(
            self,
            "Directivas Aplicadas",
            "✅ Las Directivas del Sistema se han actualizado en memoria.\n\n"
            "Cualquier consulta de telemetría lanzada en la pestaña de Co-Creación "
            "empleará este nuevo mapa ontológico."
        )

    def _reset_system_directives(self):
        """Restaura el System Prompt soberano v4.0."""
        reply = QMessageBox.question(
            self,
            "Restaurar Directivas",
            "¿Deseas restaurar las directivas soberanas originales (v4.0)? Se perderán los cambios no guardados.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.txt_system_directives.setPlainText(OllamaTelemetryWorker.SYSTEM_PROMPT_V4)
            self._apply_system_directives()

    def _load_system_directives_from_file(self):
        """Carga un archivo de directivas (.md o .txt) desde disco."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Cargar Directivas del Sistema",
            "",
            "Archivos de Texto (*.md *.txt);;Todos los Archivos (*.*)"
        )
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                self.txt_system_directives.setPlainText(content)
                self._apply_system_directives()
                QMessageBox.information(self, "Cargado", f"Directivas cargadas con éxito desde:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error de Lectura", f"No se pudo cargar el archivo:\n{str(e)}")

    def _save_system_directives_to_file(self):
        """Guarda las directivas actuales en un archivo Markdown o Texto en disco."""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar Directivas del Sistema",
            "directivas_hexa_matrix_sistema.md",
            "Markdown (*.md);;Texto Plano (*.txt)"
        )
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(self.txt_system_directives.toPlainText())
                QMessageBox.information(self, "Guardado", f"Directivas guardadas exitosamente en:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error al Guardar", f"No se pudo guardar el archivo:\n{str(e)}")

    # ──────────────────────────────────────────────────────────────────────────
    # PESTAÑA 7: ACOPLAMIENTO DE RED MULTIPARTÍCULA (SINASTRÍA BIOFÍSICA)
    # ──────────────────────────────────────────────────────────────────────────
    def _build_tab_network_synastry(self):
        tab = QWidget()
        main_layout = QVBoxLayout(tab)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(10)

        # ── Panel Superior: Configuración Dual de Perfiles (Sujeto Alfa vs Sujeto Beta) ──
        config_frame = QFrame()
        config_frame.setStyleSheet("background: #090f1d; border: 1px solid #1e293b; border-radius: 10px; padding: 6px;")
        config_layout = QHBoxLayout(config_frame)
        config_layout.setSpacing(14)

        # ── Sujeto Alfa ──
        group_alpha = QGroupBox("🔵 Sujeto Alfa (Nodo Emisor / Operador A)")
        layout_a = QVBoxLayout(group_alpha)
        layout_a.setSpacing(6)

        row_a_vault = QHBoxLayout()
        row_a_vault.addWidget(QLabel("🗂️ Bóveda:"))
        self.combo_vault_a = QComboBox()
        self.combo_vault_a.setToolTip("Cargar perfil guardado desde profiles_vault.json en Sujeto Alfa")
        self.combo_vault_a.activated.connect(self._on_vault_a_selected)
        row_a_vault.addWidget(self.combo_vault_a, stretch=1)
        btn_save_vault_a = QPushButton("💾 Guardar Perfil")
        btn_save_vault_a.setToolTip("Guardar configuración de Sujeto Alfa en profiles_vault.json")
        btn_save_vault_a.clicked.connect(self._save_vault_profile_a)
        row_a_vault.addWidget(btn_save_vault_a)
        btn_del_vault_a = QPushButton("🗑️ Eliminar")
        btn_del_vault_a.setToolTip("Eliminar perfil seleccionado de profiles_vault.json")
        btn_del_vault_a.clicked.connect(self._delete_vault_profile_a)
        row_a_vault.addWidget(btn_del_vault_a)
        layout_a.addLayout(row_a_vault)

        row_a_name = QHBoxLayout()
        row_a_name.addWidget(QLabel("Nombre / ID:"))
        self.txt_syn_name_a = QLineEdit("Sujeto Alfa")
        row_a_name.addWidget(self.txt_syn_name_a)
        btn_load_current_a = QPushButton("📥 Cargar Mi Perfil Actual")
        btn_load_current_a.setToolTip("Copia los parámetros de fecha, hora y ubicación configurados en la Pestaña 1")
        btn_load_current_a.clicked.connect(self._syn_load_alpha_from_current)
        row_a_name.addWidget(btn_load_current_a)
        layout_a.addLayout(row_a_name)

        row_a_dt = QHBoxLayout()
        row_a_dt.addWidget(QLabel("Fecha & Hora Local:"))
        self.dt_syn_a = QDateTimeEdit()
        self.dt_syn_a.setDateTime(self.dt_local_picker.dateTime())
        self.dt_syn_a.setDisplayFormat("yyyy-MM-dd HH:mm:ss")
        row_a_dt.addWidget(self.dt_syn_a)
        row_a_dt.addWidget(QLabel("Offset:"))
        self.spin_syn_tz_a = QDoubleSpinBox()
        self.spin_syn_tz_a.setRange(-14.0, 14.0)
        self.spin_syn_tz_a.setSingleStep(0.5)
        self.spin_syn_tz_a.setSuffix(" h")
        self.spin_syn_tz_a.setValue(self.utc_offset_hours)
        row_a_dt.addWidget(self.spin_syn_tz_a)
        layout_a.addLayout(row_a_dt)

        row_a_geo = QHBoxLayout()
        row_a_geo.addWidget(QLabel("Lat:"))
        self.spin_syn_lat_a = QDoubleSpinBox()
        self.spin_syn_lat_a.setRange(-90.0, 90.0)
        self.spin_syn_lat_a.setValue(self.geo_lat)
        row_a_geo.addWidget(self.spin_syn_lat_a)
        row_a_geo.addWidget(QLabel("Lon:"))
        self.spin_syn_lon_a = QDoubleSpinBox()
        self.spin_syn_lon_a.setRange(-180.0, 180.0)
        self.spin_syn_lon_a.setValue(self.geo_lon)
        row_a_geo.addWidget(self.spin_syn_lon_a)
        self.chk_syn_topo_a = QCheckBox("Topocéntrico")
        self.chk_syn_topo_a.setChecked(True)
        row_a_geo.addWidget(self.chk_syn_topo_a)
        layout_a.addLayout(row_a_geo)

        config_layout.addWidget(group_alpha, stretch=1)

        # ── Sujeto Beta ──
        group_beta = QGroupBox("🟡 Sujeto Beta (Nodo Receptor / Pareja / Socio B)")
        layout_b = QVBoxLayout(group_beta)
        layout_b.setSpacing(6)

        row_b_vault = QHBoxLayout()
        row_b_vault.addWidget(QLabel("🗂️ Bóveda:"))
        self.combo_vault_b = QComboBox()
        self.combo_vault_b.setToolTip("Cargar perfil guardado desde profiles_vault.json en Sujeto Beta")
        self.combo_vault_b.activated.connect(self._on_vault_b_selected)
        row_b_vault.addWidget(self.combo_vault_b, stretch=1)
        btn_save_vault_b = QPushButton("💾 Guardar Perfil")
        btn_save_vault_b.setToolTip("Guardar configuración de Sujeto Beta en profiles_vault.json")
        btn_save_vault_b.clicked.connect(self._save_vault_profile_b)
        row_b_vault.addWidget(btn_save_vault_b)
        btn_del_vault_b = QPushButton("🗑️ Eliminar")
        btn_del_vault_b.setToolTip("Eliminar perfil seleccionado de profiles_vault.json")
        btn_del_vault_b.clicked.connect(self._delete_vault_profile_b)
        row_b_vault.addWidget(btn_del_vault_b)
        layout_b.addLayout(row_b_vault)

        row_b_name = QHBoxLayout()
        row_b_name.addWidget(QLabel("Nombre / ID:"))
        self.txt_syn_name_b = QLineEdit("Socio / Pareja Beta")
        row_b_name.addWidget(self.txt_syn_name_b)
        layout_b.addLayout(row_b_name)

        row_b_dt = QHBoxLayout()
        row_b_dt.addWidget(QLabel("Fecha & Hora Local:"))
        self.dt_syn_b = QDateTimeEdit()
        # Fecha de ejemplo predeterminada: 1996-08-15 08:30:00
        self.dt_syn_b.setDateTime(QDateTime.fromString("1996-08-15 08:30:00", "yyyy-MM-dd HH:mm:ss"))
        self.dt_syn_b.setDisplayFormat("yyyy-MM-dd HH:mm:ss")
        row_b_dt.addWidget(self.dt_syn_b)
        row_b_dt.addWidget(QLabel("Offset:"))
        self.spin_syn_tz_b = QDoubleSpinBox()
        self.spin_syn_tz_b.setRange(-14.0, 14.0)
        self.spin_syn_tz_b.setSingleStep(0.5)
        self.spin_syn_tz_b.setSuffix(" h")
        self.spin_syn_tz_b.setValue(1.0) # Madrid / CET
        row_b_dt.addWidget(self.spin_syn_tz_b)
        layout_b.addLayout(row_b_dt)

        row_b_geo = QHBoxLayout()
        row_b_geo.addWidget(QLabel("Lat:"))
        self.spin_syn_lat_b = QDoubleSpinBox()
        self.spin_syn_lat_b.setRange(-90.0, 90.0)
        self.spin_syn_lat_b.setValue(40.4168)
        row_b_geo.addWidget(self.spin_syn_lat_b)
        row_b_geo.addWidget(QLabel("Lon:"))
        self.spin_syn_lon_b = QDoubleSpinBox()
        self.spin_syn_lon_b.setRange(-180.0, 180.0)
        self.spin_syn_lon_b.setValue(-3.7038)
        row_b_geo.addWidget(self.spin_syn_lon_b)
        self.chk_syn_topo_b = QCheckBox("Topocéntrico")
        self.chk_syn_topo_b.setChecked(True)
        row_b_geo.addWidget(self.chk_syn_topo_b)
        layout_b.addLayout(row_b_geo)

        config_layout.addWidget(group_beta, stretch=1)

        # ── Columna de Ejecución del Acoplamiento ──
        run_box = QVBoxLayout()
        run_box.setSpacing(6)
        run_box.addWidget(QLabel("Resolución de Red:"))
        self.combo_syn_mode = QComboBox()
        self.combo_syn_mode.addItem("🌌 Matriz Cósmica Total (26 Nodos)", "cosmic_26")
        self.combo_syn_mode.addItem("🌿 Nodos del Entorno (15 Nodos)", "nodes")
        self.combo_syn_mode.addItem("⚖️ Polaridades Duales NOT (22 Nodos)", "polar_not")
        self.combo_syn_mode.addItem("💠 Circuito Base (11 Nodos)", "canonical")
        run_box.addWidget(self.combo_syn_mode)

        self.btn_syn_calculate = QPushButton("⚡ Calcular Acoplamiento de Red")
        self.btn_syn_calculate.setObjectName("btnNeonGold")
        self.btn_syn_calculate.setStyleSheet("font-size: 13px; font-weight: bold; padding: 10px 14px;")
        self.btn_syn_calculate.clicked.connect(self._on_synastry_calc_clicked)
        run_box.addWidget(self.btn_syn_calculate)

        config_layout.addLayout(run_box)
        main_layout.addWidget(config_frame)

        # ── Cuerpo Central: Splitter Horizontal con Visualizador Gráfico y Diagnósticos ──
        splitter = QSplitter(Qt.Horizontal)

        # Panel Izquierdo: Grafo Bioluminiscente de Acoplamiento
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 0, 0)
        self.synastry_graph_view = NetworkCouplingGraphView()
        left_layout.addWidget(self.synastry_graph_view)
        splitter.addWidget(left_widget)

        # Panel Derecho: Pestañas de Diagnóstico y Telemetría IA
        right_tabs = QTabWidget()

        # Sub-pestaña 1: Resumen Operativo de Puentes
        tab_summary = QWidget()
        tab_sum_layout = QVBoxLayout(tab_summary)
        
        self.lbl_syn_header = QLabel("Resonancia Relacional η_red: -- | Canales Cerrados: --")
        self.lbl_syn_header.setStyleSheet("font-family: Consolas; font-size: 12px; color: #00f0ff; background: #08111e; padding: 8px; border-radius: 6px; border: 1px solid #0284c7;")
        tab_sum_layout.addWidget(self.lbl_syn_header)

        self.table_syn_channels = QTableWidget()
        self.table_syn_channels.setColumnCount(4)
        self.table_syn_channels.setHorizontalHeaderLabels(["Tipo de Enlace", "Vórtices Acoplados", "Proveedores (A ⟷ B)", "Dinámica de Flujo"])
        self.table_syn_channels.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        tab_sum_layout.addWidget(self.table_syn_channels)

        right_tabs.addTab(tab_summary, "🔗 Canales & Puentes Inducidos")

        # Sub-pestaña 2: Protocolo de Co-Creación IA & Delegación de Equipo
        tab_ai_syn = QWidget()
        tab_ai_layout = QVBoxLayout(tab_ai_syn)
        tab_ai_layout.setSpacing(8)

        ai_ctrl_row = QHBoxLayout()
        btn_run_syn_ai = QPushButton("🤖 Generar Protocolo de Delegación & Compatibilidad (IA)")
        btn_run_syn_ai.setObjectName("btnNeonViolet")
        btn_run_syn_ai.clicked.connect(self._run_synastry_ai_telemetry)
        ai_ctrl_row.addWidget(btn_run_syn_ai)

        btn_copy_syn = QPushButton("📋 Copiar Protocolo")
        btn_copy_syn.clicked.connect(self._copy_synastry_output)
        ai_ctrl_row.addWidget(btn_copy_syn)

        btn_export_syn = QPushButton("📄 Exportar Sinastría HTML")
        btn_export_syn.clicked.connect(self._export_synastry_html)
        ai_ctrl_row.addWidget(btn_export_syn)
        tab_ai_layout.addLayout(ai_ctrl_row)

        self.txt_syn_ai_output = QTextEdit()
        self.txt_syn_ai_output.setReadOnly(True)
        self.txt_syn_ai_output.setPlaceholderText("El informe estructurado de Sinastría Biofísica y Dinámica Operativa aparecerá aquí:\n- Canales Electromagnéticos Cerrados\n- Cortocircuitos Entrópicos & Fricciones en Espejo\n- Reglas Innegociables de Convivencia y Delegación\n- Protocolo de Trabajo Conjunto para los próximos 60 minutos...")
        tab_ai_layout.addWidget(self.txt_syn_ai_output)

        right_tabs.addTab(tab_ai_syn, "🧠 Auditoría IA & Protocolo de Delegación")

        # Sub-pestaña 3: Topología de Red Colectiva (Bóveda)
        tab_penta = QWidget()
        penta_layout = QVBoxLayout(tab_penta)
        btn_calc_penta = QPushButton("⚡ Calcular Cobertura de Equipo / Red Colectiva (Bóveda)")
        btn_calc_penta.setObjectName("btnNeonGold")
        btn_calc_penta.clicked.connect(self._calculate_penta_vault_topology)
        penta_layout.addWidget(btn_calc_penta)
        self.txt_penta_output = QTextBrowser()
        self.txt_penta_output.setStyleSheet("background: #080d17; color: #e2e8f0; border: 1px solid #1e293b; border-radius: 6px; padding: 8px; font-size: 12px;")
        self.txt_penta_output.setHtml("<p style='color:#94a3b8;'>Guarda al menos 2 perfiles en <code>profiles_vault.json</code> y presiona el botón para analizar cobertura de 64 vórtices, puntos ciegos y canales emergentes de equipo.</p>")
        penta_layout.addWidget(self.txt_penta_output)
        right_tabs.addTab(tab_penta, "🌐 Topología de Red Colectiva")

        splitter.addWidget(right_tabs)
        splitter.setSizes([600, 600])
        main_layout.addWidget(splitter, stretch=1)

        self.tabs.addTab(tab, "06. 🔗 Acoplamiento de Red")

    def _syn_load_alpha_from_current(self):
        """Copia el perfil actualmente configurado en la Pestaña 1 a los campos del Sujeto Alfa."""
        self.dt_syn_a.setDateTime(self.dt_local_picker.dateTime())
        self.spin_syn_tz_a.setValue(self.spin_utc_offset.value())
        self.spin_syn_lat_a.setValue(self.spin_lat.value())
        self.spin_syn_lon_a.setValue(self.spin_lon.value())
        self.chk_syn_topo_a.setChecked(self.chk_topocentric.isChecked())
        self.txt_syn_name_a.setText("Mi Perfil Actual")
        self.statusBar().showMessage("✅ Perfil actual importado exitosamente a Sujeto Alfa.")

    def _on_synastry_calc_clicked(self):
        """Calcula el acoplamiento biofísico entre Sujeto Alfa y Sujeto Beta."""
        mode = self.combo_syn_mode.currentData()

        # Cálculo de Matriz A
        py_local_a = self.dt_syn_a.dateTime().toPython()
        utc_a = (py_local_a - timedelta(hours=self.spin_syn_tz_a.value())).replace(tzinfo=timezone.utc)
        matrix_a = CelestialMechanicsEngine.calculate_activation_matrix(
            utc_a,
            lat_deg=self.spin_syn_lat_a.value(),
            lon_deg=self.spin_syn_lon_a.value(),
            use_topocentric=self.chk_syn_topo_a.isChecked(),
            matrix_mode=mode
        )

        # Cálculo de Matriz B
        py_local_b = self.dt_syn_b.dateTime().toPython()
        utc_b = (py_local_b - timedelta(hours=self.spin_syn_tz_b.value())).replace(tzinfo=timezone.utc)
        matrix_b = CelestialMechanicsEngine.calculate_activation_matrix(
            utc_b,
            lat_deg=self.spin_syn_lat_b.value(),
            lon_deg=self.spin_syn_lon_b.value(),
            use_topocentric=self.chk_syn_topo_b.isChecked(),
            matrix_mode=mode
        )

        name_a = self.txt_syn_name_a.text().strip() or "Sujeto Alfa"
        name_b = self.txt_syn_name_b.text().strip() or "Sujeto Beta"

        syn_res = NetworkSynastryEngine.analyze_coupling(matrix_a, matrix_b, name_a=name_a, name_b=name_b)

        # Actualizar vista gráfica
        self.synastry_graph_view.set_coupling_data(matrix_a, matrix_b, syn_res)
        self.current_synastry_res = syn_res
        self.current_matrix_a = matrix_a
        self.current_matrix_b = matrix_b

        # Actualizar tabla y etiquetas
        eta = syn_res["relational_resonance_index"]
        closed = syn_res["closed_channels"]
        antipodes = syn_res["antipode_crossings"]
        comps = syn_res["companionship_nodes"]
        clusters = syn_res["shared_clusters"]

        self.lbl_syn_header.setText(
            f"⚡ Resonancia Relacional η_red: {eta*100:.1f}% | "
            f"Canales Inducidos: {len(closed)} | "
            f"Ejes NOT: {len(antipodes)} | "
            f"Nodos en Espejo: {len(comps)} | "
            f"Clústeres Bioquímicos: {len(clusters)}"
        )

        # Llenar tabla de canales
        all_links = []
        for c in closed:
            all_links.append((c["type"], f"K{c['key_a']} ⟷ K{c['key_b']}", f"{c['provider_a']} + {c['provider_b']}", c["description"]))
        for ant in antipodes:
            all_links.append(("Antípoda Inversa NOT", f"K{ant['key_a']} ⟷ K{ant['key_b']}", f"{name_a} ⟷ {name_b}", ant["risk"]))
        for comp in comps:
            all_links.append(("Compañerismo en Espejo", f"K{comp['key']} ⟷ K{comp['key']}", f"Ambos en K{comp['key']}", f"Coherencia: {comp['coherencia']} | Entropía: {comp['entropia']}"))

        self.table_syn_channels.setRowCount(len(all_links))
        for r_idx, (l_type, l_keys, l_prov, l_desc) in enumerate(all_links):
            self.table_syn_channels.setItem(r_idx, 0, QTableWidgetItem(l_type))
            self.table_syn_channels.setItem(r_idx, 1, QTableWidgetItem(l_keys))
            self.table_syn_channels.setItem(r_idx, 2, QTableWidgetItem(l_prov))
            self.table_syn_channels.setItem(r_idx, 3, QTableWidgetItem(l_desc))

        self.statusBar().showMessage(f"✅ Acoplamiento de Red calculado: η_red = {eta*100:.1f}% ({len(closed)} canales inductivos)")

    def _run_synastry_ai_telemetry(self):
        """Genera el protocolo de delegación operativa y compatibilidad relacional mediante IA u Ollama."""
        if not hasattr(self, "current_synastry_res") or not self.current_synastry_res:
            self._on_synastry_calc_clicked()

        syn = self.current_synastry_res
        name_a = syn.get("name_a", "Sujeto Alfa")
        name_b = syn.get("name_b", "Sujeto Beta")
        eta = syn.get("relational_resonance_index", 0.0)
        closed = syn.get("closed_channels", [])
        antipodes = syn.get("antipode_crossings", [])
        comps = syn.get("companionship_nodes", [])
        clusters = syn.get("shared_clusters", [])

        payload = {
            "protocolo": "Acoplamiento de Red Multipartícula (Sinastría Biofísica)",
            "sujeto_alfa": name_a,
            "sujeto_beta": name_b,
            "indice_resonancia_relacional": eta,
            "canales_cerrados": closed,
            "antipodas_cruzadas_not": antipodes,
            "nodos_espejo_compartidos": comps,
            "clusters_bioquimicos": clusters
        }

        syn_system_prompt = """# SYSTEM DIRECTIVE: PROTOCOLO DE SINASTRÍA BIOFÍSICA & DINÁMICA DE EQUIPOS (HEXA-MATRIX)
Operas como el auditor biofísico de acoplamiento de red en HEXA-MATRIX.
Tu misión es diagnosticar la interacción termodinámica entre Sujeto Alfa y Sujeto Beta:
1. CANALES ELECTROMAGNÉTICOS CERRADOS: Explica cómo la conjunción de ambas personas crea circuitos que ninguno posee en soledad y cómo delegar tareas operativas en ese canal sin fricción.
2. CORTOCIRCUITOS ENTRÓPICOS & RIESGOS EN ESPEJO: Dónde chocarán si caen en Fase Entrópica (rumiación, evasión o parálisis).
3. LÍMITES OPERATIVOS & REGLAS INNEGOCIABLES DE RELACIÓN: 3 directivas conductuales claras para no agotarse mutuamente.
4. PLAN DE CO-CREACIÓN PARA LOS PRÓXIMOS 60 MINUTOS: Una acción tangible y medible que ambos pueden coordinar de inmediato.
Evita clichés románticos o esotéricos pasivos. Habla desde la cibernética de sistemas, física de información y gestión de energía."""

        model_name = self.combo_llm.currentText()
        self._syn_streaming_started = False
        self.txt_syn_ai_output.setPlainText("⏳ Analizando acoplamiento electromagnético y calculando protocolo de delegación con IA...")
        self.statusBar().showMessage(f"🤖 Ejecutando auditoría de sinastría con modelo {model_name}...")

        self.syn_worker = OllamaTelemetryWorker(model_name, json.dumps(payload, indent=2, ensure_ascii=False), system_prompt=syn_system_prompt)
        self.syn_worker.chunk_received.connect(self._on_synastry_ai_chunk)
        self.syn_worker.finished_success.connect(self._on_synastry_ai_finished)
        self.syn_worker.start()

    def _on_synastry_ai_chunk(self, chunk: str):
        if not getattr(self, "_syn_streaming_started", False):
            self.txt_syn_ai_output.clear()
            self._syn_streaming_started = True
        cursor = self.txt_syn_ai_output.textCursor()
        cursor.movePosition(QTextCursor.End)
        cursor.insertText(chunk)
        self.txt_syn_ai_output.setTextCursor(cursor)

    def _on_synastry_ai_finished(self, text: str):
        self.txt_syn_ai_output.setPlainText(text)
        self.statusBar().showMessage("✅ Protocolo de Acoplamiento de Red IA generado exitosamente.")

    def _copy_synastry_output(self):
        text = self.txt_syn_ai_output.toPlainText()
        if text:
            QApplication.clipboard().setText(text)
            self.statusBar().showMessage("📋 Protocolo de Sinastría copiado al portapapeles.")

    def _calculate_penta_vault_topology(self):
        vault = ProfilesVaultManager.load_vault()
        if len(vault) < 2:
            self.txt_penta_output.setHtml("<p style='color:#fbbf24;'>Se requieren al menos 2 perfiles en <code>profiles_vault.json</code> para calcular la topología colectiva.</p>")
            return
        mode = self.combo_syn_mode.currentData() or "canonical"
        collective: Dict[int, List[str]] = {}
        member_rows = []
        for p in vault:
            p_name = p.get("name", "Operador")
            dt_str = p.get("dt_str", "1990-05-21 14:30:00")
            tz = float(p.get("utc_offset", 0.0))
            lat, lon = float(p.get("lat", 40.4168)), float(p.get("lon", -3.7038))
            dt_loc = datetime.strptime(dt_str[:19], "%Y-%m-%d %H:%M:%S")
            dt_utc = (dt_loc - timedelta(hours=tz)).replace(tzinfo=timezone.utc)
            mat = CelestialMechanicsEngine.calculate_activation_matrix(dt_utc, lat_deg=lat, lon_deg=lon, matrix_mode=mode)
            keys = set()
            for s_name, s_info in mat.get("spheres", {}).items():
                k = s_info.get("key", 0)
                if k > 0:
                    keys.add(k)
                    collective.setdefault(k, []).append(f"{p_name} ({s_name})")
            member_rows.append(f"<li><b>{html.escape(p_name)}</b>: {len(keys)} vórtices únicos</li>")
        active_keys = set(collective.keys())
        blind = sorted(set(range(1, 65)) - active_keys)
        closed = [ch for ch in NetworkSynastryEngine.CANONICAL_HARMONIC_CHANNELS if ch[0] in active_keys and ch[1] in active_keys]
        ch_html = "".join(f"<li>⚡ <b>V{a}⟷V{b}</b>: {html.escape(desc)}</li>" for a, b, desc in closed) or "<li>Ningún canal completo en esta resolución.</li>"
        cov_pct = len(active_keys) / 64.0 * 100.0
        self.txt_penta_output.setHtml(
            f"<h3 style='color:#00f0ff;margin:0 0 6px 0;'>Cobertura Colectiva de Red: {len(active_keys)}/64 ({cov_pct:.1f}%)</h3>"
            f"<p><b>Miembros ({len(vault)}):</b></p><ul>{''.join(member_rows)}</ul>"
            f"<p><b style='color:#4ade80;'>Canales Emergentes ({len(closed)}):</b></p><ul>{ch_html}</ul>"
            f"<p><b style='color:#f472b6;'>Puntos Ciegos ({len(blind)}):</b> {', '.join(f'V{k}' for k in blind[:28])}{'...' if len(blind) > 28 else ''}</p>"
        )

    def _export_synastry_html(self):
        if not hasattr(self, "current_synastry_res") or not self.current_synastry_res:
            self._on_synastry_calc_clicked()
        syn = self.current_synastry_res
        na, nb = html.escape(syn.get("name_a", "Alfa")), html.escape(syn.get("name_b", "Beta"))
        eta = syn.get("relational_resonance_index", 0.0) * 100.0
        rows = "".join(
            f"<tr><td>{html.escape(c['type'])}</td><td>K{c['key_a']}⟷K{c['key_b']}</td><td>{html.escape(c['provider_a'])} + {html.escape(c['provider_b'])}</td><td>{html.escape(c['description'])}</td></tr>"
            for c in syn.get("closed_channels", [])
        )
        ai_txt = html.escape(self.txt_syn_ai_output.toPlainText()).replace("\n", "<br>")
        doc_html = (
            f"<!DOCTYPE html><html lang='es'><head><meta charset='utf-8'><title>Sinastría {na} ⟷ {nb}</title>"
            "<style>body{background:#060a14;color:#e2e8f0;font-family:Segoe UI,sans-serif;padding:24px;}h1{color:#00f0ff;}table{width:100%;border-collapse:collapse;margin:12px 0;}th,td{border:1px solid #1e293b;padding:8px;text-align:left;}</style>"
            f"</head><body><h1>Sinastría Biofísica: {na} ⟷ {nb}</h1><p><b>Resonancia Relacional η_red:</b> {eta:.1f}%</p>"
            f"<table><tr><th>Tipo</th><th>Vórtices</th><th>Proveedores</th><th>Descripción</th></tr>{rows}</table>"
            f"<h2>Protocolo de Delegación</h2><div>{ai_txt}</div></body></html>"
        )
        save_path, _ = QFileDialog.getSaveFileName(self, "Exportar Sinastría HTML", "sinastria_hexa_matrix.html", "HTML (*.html)")
        if save_path:
            with open(save_path, "w", encoding="utf-8") as f:
                f.write(doc_html)
            self.statusBar().showMessage(f"✅ Sinastría HTML exportada en: {save_path}")

    def _jump_to_next_transit_channel(self):
        cur_val = self.slider_transit_scrubber.value()
        base_utc = datetime.now(timezone.utc)
        for h_step in range(cur_val + 2, 721, 2):
            dt_t = base_utc + timedelta(hours=h_step)
            tr = RealTimeTransitEngine.calculate_transits(dt_t, lat_deg=self.geo_lat, lon_deg=self.geo_lon, use_topocentric=self.use_topocentric)
            interf = RealTimeTransitEngine.evaluate_transit_interference(self.current_activation, tr, dt_utc=dt_t)
            if interf.get("live_activated_channels"):
                self.slider_transit_scrubber.setValue(h_step)
                self.statusBar().showMessage(f"⏭ Canal activado encontrado en Δt = {h_step:+d} h ({h_step/24.0:+.1f} d).")
                return
        self.statusBar().showMessage("ℹ️ No se encontraron nuevos cierres de canal en el horizonte restante.")

    def _on_directive_preset_selected(self, preset_name: str):
        text = OllamaTelemetryWorker.DIRECTIVE_PRESETS.get(preset_name)
        if text:
            self.txt_system_directives.setPlainText(text)
            self.active_system_prompt = text
            self.lbl_prompt_sync_status.setText(f"🟢 Preset activo: {preset_name}")

    def _refresh_payload_inspector(self):
        payload = self._build_telemetry_payload_dict()
        self.txt_payload_inspector.setPlainText(json.dumps(payload, indent=2, ensure_ascii=False))

    def _refresh_state_trajectory(self):
        json_path = os.path.join(os.getcwd(), "diario_evolucion_hexa_matrix.json")
        entries = []
        if os.path.exists(json_path):
            try:
                with open(json_path, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                if isinstance(loaded, list):
                    entries = loaded
            except Exception:
                entries = []
        if hasattr(self, "state_trajectory_view"):
            self.state_trajectory_view.set_entries(entries)

    def _toggle_exit_gate_timer(self):
        if self._exit_gate_timer.isActive():
            self._exit_gate_timer.stop()
            self.btn_timer_60m.setText("⏱️ Reanudar 60m")
        else:
            self._exit_gate_timer.start(1000)
            self.btn_timer_60m.setText("⏸ Pausar")

    def _tick_exit_gate_timer(self):
        if self._exit_gate_remaining_sec > 0:
            self._exit_gate_remaining_sec -= 1
            mm, ss = divmod(self._exit_gate_remaining_sec, 60)
            self.lbl_timer_60m.setText(f"{mm:02d}:{ss:02d}")
        else:
            self._exit_gate_timer.stop()
            self.lbl_timer_60m.setText("00:00")
            self.btn_timer_60m.setText("⏱️ Iniciar 60m")
            self.statusBar().showMessage("⛔ Ventana de 60 minutos concluida: ejecuta tu Exit-Gate físico.")

    def _mark_latest_exit_gate_completed(self):
        json_path = os.path.join(os.getcwd(), "diario_evolucion_hexa_matrix.json")
        if not os.path.exists(json_path):
            self.statusBar().showMessage("ℹ️ Aún no hay registros en el Diario de Evolución.")
            return
        try:
            with open(json_path, "r", encoding="utf-8") as f:
                entries = json.load(f)
            if isinstance(entries, list) and entries:
                entries[-1]["completed"] = True
                with open(json_path, "w", encoding="utf-8") as f:
                    json.dump(entries, f, indent=2, ensure_ascii=False)
                self._refresh_state_trajectory()
                self.statusBar().showMessage("✅ Último compromiso Exit-Gate marcado como CUMPLIDO.")
        except Exception as e:
            self.statusBar().showMessage(f"⚠️ Error actualizando bitácora: {e}")

    def _on_radar_vortex_clicked(self, key_num: int):
        if hasattr(self, "spin_key_select"):
            self.spin_key_select.setValue(key_num)
        if hasattr(self, "tabs"):
            self.tabs.setCurrentIndex(1)
        self.statusBar().showMessage(f"📡 Radar → Vórtice V{key_num} cargado en Geometría.")

    # ──────────────────────────────────────────────────────────────────────────
    # MÉTODOS DE CONTROL, SINCRONIZACIÓN Y EVENTOS
    # ──────────────────────────────────────────────────────────────────────────
    def _toggle_transits_mode(self):
        """Activa o desactiva la superposición del Salto Temporal (Motor de Tránsitos en Tiempo Real Δt)."""
        self.transits_mode_active = self.btn_toggle_transits.isChecked()
        if self.transits_mode_active:
            self.transits_box.setVisible(True)
            self.btn_toggle_transits.setText("⚡ Modo Tránsitos (Δt Vivo): ON")
            self.lbl_transit_status_pill.setText("🟢 Tránsitos en Vivo ACTIVOS")
            self.lbl_transit_status_pill.setStyleSheet("font-size: 11px; font-weight: bold; color: #4ade80; background: #064e3b; padding: 3px 8px; border-radius: 4px; border: 1px solid #10b981;")
            self._update_transits_and_interference()
            self.statusBar().showMessage("⚡ Modo Tránsitos en Tiempo Real ACTIVADO • Anillo concéntrico e interferencias operativas en vivo.")
        else:
            self.transits_box.setVisible(False)
            self.btn_toggle_transits.setText("⚡ Modo Tránsitos (Δt Vivo): OFF")
            self.lbl_transit_status_pill.setText("Modo Tránsitos inactivo")
            self.lbl_transit_status_pill.setStyleSheet("font-size: 11px; font-weight: bold; color: #94a3b8; background: #0f172a; padding: 3px 8px; border-radius: 4px; border: 1px solid #1e293b;")
            self.mandala_wheel.set_transits_data({}, active=False)
            if getattr(self, 'transit_viewer_expanded', False):
                self._toggle_transit_viewer_height()
            self.statusBar().showMessage("Modo Tránsitos desactivado • Retorno a interfaz habitual completa.")

    def _on_transit_scrubber_changed(self, val: int):
        """Actualiza el desplazamiento horario Δt (±720h) del Time-Scrubber de tránsitos."""
        if val == 0:
            self.lbl_transit_offset.setText("⏱️ Δt: 0 h (Ahora)")
        else:
            self.lbl_transit_offset.setText(f"⏱️ Δt: {val:+d} h ({val/24.0:+.1f} d)")
        if getattr(self, "transits_mode_active", False):
            self._update_transits_and_interference()

    def _update_transits_and_interference(self):
        """Calcula los tránsitos celestes (con soporte de Time-Scrubber ±30d) y evalúa la interferencia de onda."""
        offset_h = self.slider_transit_scrubber.value() if hasattr(self, "slider_transit_scrubber") else 0
        now_utc = datetime.now(timezone.utc) + timedelta(hours=offset_h)
        self.current_transits_data = RealTimeTransitEngine.calculate_transits(
            now_utc,
            lat_deg=self.geo_lat,
            lon_deg=self.geo_lon,
            use_topocentric=self.use_topocentric
        )
        self.mandala_wheel.set_transits_data(self.current_transits_data, active=True)

        # Evaluar interferencias
        interf = RealTimeTransitEngine.evaluate_transit_interference(
            self.current_activation,
            self.current_transits_data,
            dt_utc=now_utc
        )
        self.current_interference = interf

        # Generar telemetría visual formateada para la tarjeta de clima de tránsitos
        ignitions = interf.get("direct_ignitions", [])
        channels = interf.get("live_activated_channels", [])
        antipodes = interf.get("transit_antipodes", [])
        delta_tag = "Cielo en Vivo (Δt = 0h)" if offset_h == 0 else f"Time-Scrubber Δt = {offset_h:+d}h ({offset_h/24.0:+.1f}d)"

        lines = [
            f"<div style='font-size: 13px; font-weight: bold; color: #fbbf24; margin-bottom: 4px;'>"
            f"⚡ {interf.get('weather_summary', 'Clima Operativo')} &nbsp; "
            f"<span style='color: #38bdf8; font-size: 11px;'>(Intensidad: {interf.get('weather_intensity', 0)*100:.0f}%)</span>"
            f"</div>",
            f"<div style='font-family: Consolas; font-size: 11px; color: #94a3b8; margin-bottom: 8px;'>"
            f"🌐 Coordenada Temporal: {interf.get('dt_utc')} • <b style='color: #fbbf24;'>{delta_tag}</b>"
            f"</div>"
        ]

        if ignitions:
            lines.append("<div style='margin-top: 6px; color: #f87171; font-weight: bold;'>🔥 Ignición Directa de Nodos Natales:</div>")
            for ig in ignitions:
                lines.append(
                    f"<div style='margin-left: 8px; margin-bottom: 4px; color: #e2e8f0;'>"
                    f"• <b style='color: #00f0ff;'>K{ig['key']} ({ig['coherencia']}):</b> {ig['telemetry']}"
                    f"</div>"
                )

        if channels:
            lines.append("<div style='margin-top: 6px; color: #38bdf8; font-weight: bold;'>⚡ Circuitos Electromagnéticos Cerrados en Vivo:</div>")
            for ch in channels:
                lines.append(
                    f"<div style='margin-left: 8px; margin-bottom: 4px; color: #e2e8f0;'>"
                    f"• {ch['telemetry']}"
                    f"</div>"
                )

        if antipodes:
            lines.append("<div style='margin-top: 6px; color: #f472b6; font-weight: bold;'>⚖️ Tensiones de Calibración NOT:</div>")
            for ant in antipodes:
                lines.append(
                    f"<div style='margin-left: 8px; margin-bottom: 4px; color: #e2e8f0;'>"
                    f"• <b style='color: #fbbf24;'>K{ant['natal_key']} ⟷ K{ant['transit_key']}:</b> {ant['risk']} "
                    f"<span style='color: #a7f3d0;'><i>{ant['calibration']}</i></span>"
                    f"</div>"
                )

        if not ignitions and not channels and not antipodes:
            lines.append("<div style='color: #94a3b8; font-style: italic;'>El cielo en este instante no produce igniciones directas sobre tus cavidades nucleares. Ventana de baja fricción y flujo basal estable.</div>")

        html_body = "".join(lines)
        v_bar = self.txt_transit_weather.verticalScrollBar()
        saved_scroll = v_bar.value()
        self.txt_transit_weather.setHtml(html_body)
        v_bar.setValue(saved_scroll)

        border_col = "#fbbf24" if (ignitions or channels) else "#38bdf8"
        self.txt_transit_weather.setStyleSheet(f"""
            QTextBrowser {{
                background-color: #080f1e;
                color: #e2e8f0;
                border: 1px solid #1e293b;
                border-left: 4px solid {border_col};
                border-radius: 6px;
                padding: 8px 10px;
                font-size: 12px;
                line-height: 1.5;
            }}
            QScrollBar:vertical {{
                border: none;
                background: #090e18;
                width: 10px;
                margin: 0px;
                border-radius: 5px;
            }}
            QScrollBar::handle:vertical {{
                background: #334155;
                min-height: 25px;
                border-radius: 5px;
            }}
            QScrollBar::handle:vertical:hover {{
                background: #00f0ff;
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """)

    def _copy_transits_report(self):
        """Copia el reporte en texto plano de tránsitos al portapapeles."""
        text = self.txt_transit_weather.toPlainText()
        if text:
            QApplication.clipboard().setText(text)
            self.statusBar().showMessage("📋 Telemetría de Tránsitos copiada al portapapeles.")

    def _toggle_transit_viewer_height(self):
        """Alterna el visor entre altura compacta y altura extendida para facilitar la lectura fluida."""
        if getattr(self, 'transit_viewer_expanded', False):
            self.txt_transit_weather.setMinimumHeight(120)
            self.txt_transit_weather.setMaximumHeight(220)
            self.btn_expand_transits.setText("⛶ Expandir")
            self.btn_expand_transits.setToolTip("Alternar entre vista compacta y extendida del reporte de tránsitos")
            self.transit_viewer_expanded = False
            self.statusBar().showMessage("Visor de tránsitos contraído a vista compacta.")
        else:
            self.txt_transit_weather.setMinimumHeight(340)
            self.txt_transit_weather.setMaximumHeight(550)
            self.btn_expand_transits.setText("🗗 Reducir")
            self.btn_expand_transits.setToolTip("Reducir a vista compacta")
            self.transit_viewer_expanded = True
            self.statusBar().showMessage("Visor de tránsitos expandido a lectura amplia.")

    def _open_transits_fullscreen_modal(self):
        """Abre un modal inmersivo de lectura completa con scroll para inspeccionar la telemetría sin restricciones."""
        dialog = QDialog(self)
        dialog.setWindowTitle("🌌 Telemetría Cósmica de Tránsitos en Vivo (Δt)")
        dialog.resize(780, 620)
        dialog.setStyleSheet("""
            QDialog {
                background-color: #060b14;
                color: #e2e8f0;
            }
        """)
        d_layout = QVBoxLayout(dialog)
        d_layout.setContentsMargins(16, 16, 16, 16)
        d_layout.setSpacing(12)

        header_box = QHBoxLayout()
        header_lbl = QLabel("⚡ REPORTE INTEGRAL DE INTERFERENCIA ELECTROMAGNÉTICA (Δt VIVO)")
        header_lbl.setStyleSheet("font-size: 13px; font-weight: bold; color: #38bdf8;")
        header_box.addWidget(header_lbl)
        header_box.addStretch()

        pill_text = self.lbl_transit_status_pill.text()
        pill_lbl = QLabel(pill_text)
        pill_lbl.setStyleSheet(self.lbl_transit_status_pill.styleSheet())
        header_box.addWidget(pill_lbl)
        d_layout.addLayout(header_box)

        txt_view = QTextBrowser()
        txt_view.setHtml(self.txt_transit_weather.toHtml())
        txt_view.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        txt_view.setStyleSheet("""
            QTextBrowser {
                background-color: #080f1e;
                color: #e2e8f0;
                border: 1px solid #1e293b;
                border-left: 4px solid #38bdf8;
                border-radius: 8px;
                padding: 14px 16px;
                font-size: 13px;
                line-height: 1.6;
            }
            QScrollBar:vertical {
                border: none;
                background: #090e18;
                width: 10px;
                margin: 0px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #38bdf8;
                min-height: 30px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: #00f0ff;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        d_layout.addWidget(txt_view, stretch=1)

        bottom_row = QHBoxLayout()
        btn_copy = QPushButton("📋 Copiar Telemetría Completa")
        btn_copy.setStyleSheet("font-size: 12px; padding: 6px 14px; background: #0f172a; border: 1px solid #38bdf8; color: #38bdf8; border-radius: 6px; font-weight: bold;")
        btn_copy.clicked.connect(lambda: QApplication.clipboard().setText(txt_view.toPlainText()))
        bottom_row.addWidget(btn_copy)

        bottom_row.addStretch()

        btn_close = QPushButton("Cerrar")
        btn_close.setStyleSheet("font-size: 12px; padding: 6px 20px; background: #1e293b; border: 1px solid #475569; color: #f1f5f9; border-radius: 6px;")
        btn_close.clicked.connect(dialog.accept)
        bottom_row.addWidget(btn_close)

        d_layout.addLayout(bottom_row)
        dialog.exec()

    def _live_clock_tick(self):
        """Actualiza el reloj sutilmente y recalcula tránsitos en vivo cada 30 segundos si el modo está activo."""
        if hasattr(self, 'transits_mode_active') and self.transits_mode_active:
            # Actualización reactiva periódica
            self._update_transits_and_interference()

    def _populate_cities_for_country(self, country_name: str):
        """Llena el selector de ciudades para el país seleccionado."""
        self.combo_city.blockSignals(True)
        self.combo_city.clear()
        cities = GEO_ATLAS.get(country_name, [])
        for city_item in cities:
            self.combo_city.addItem(city_item[0])
        self.combo_city.blockSignals(False)

    def _on_country_changed(self, country_name: str):
        """Al cambiar el país, actualiza la lista de ciudades y selecciona la primera."""
        self.geo_country = country_name
        self._populate_cities_for_country(country_name)
        if self.combo_city.count() > 0:
            self._on_city_changed(0)

    def _on_city_changed(self, idx: int):
        """Al cambiar la ciudad, actualiza latitud, longitud y huso horario sugerido."""
        cities = GEO_ATLAS.get(self.geo_country, [])
        if 0 <= idx < len(cities):
            city_item = cities[idx]
            city_name, lat, lon, tz_off = city_item
            self.geo_city = city_name
            self.geo_lat = lat
            self.geo_lon = lon
            
            # Sincronizar spinboxes de coordenadas
            self.spin_lat.blockSignals(True)
            self.spin_lat.setValue(lat)
            self.spin_lat.blockSignals(False)
            
            self.spin_lon.blockSignals(True)
            self.spin_lon.setValue(lon)
            self.spin_lon.blockSignals(False)
            
            # Si tiene huso horario sugerido, aplicarlo
            if tz_off is not None:
                self.spin_utc_offset.setValue(tz_off)
            else:
                self._on_time_or_tz_changed()

    def _on_coords_changed(self):
        """Actualiza las coordenadas cuando el usuario las edita manualmente."""
        self.geo_lat = self.spin_lat.value()
        self.geo_lon = self.spin_lon.value()
        self._sync_celestial_data()

    def _on_topocentric_toggled(self, checked: bool):
        """Activa o desactiva la corrección de paralaje lunar topocéntrico para la Esfera de la Atracción."""
        self.use_topocentric = checked
        self._sync_celestial_data()

    def _set_current_now(self):
        """Ajusta el selector de fecha y huso horario a la hora local actual del sistema y recalcula."""
        try:
            sys_offset = datetime.now().astimezone().utcoffset().total_seconds() / 3600.0
        except Exception:
            sys_offset = 0.0
        self.spin_utc_offset.setValue(round(sys_offset, 2))
        self.dt_local_picker.setDateTime(QDateTime.currentDateTime())
        self._on_time_or_tz_changed()

    def _on_time_or_tz_changed(self):
        """
        Normaliza la fecha y hora local ingresada a Tiempo Universal Coordinado (UTC)
        usando la fórmula determinista: UTC = Local - Offset_Horas.
        """
        py_local = self.dt_local_picker.dateTime().toPython()
        offset_hours = self.spin_utc_offset.value()
        
        utc_dt = py_local - timedelta(hours=offset_hours)
        utc_dt = utc_dt.replace(tzinfo=timezone.utc)
        
        self.current_local_dt = py_local
        self.utc_offset_hours = offset_hours
        self.current_utc = utc_dt
        
        sign_str = f"+{offset_hours:.1f}" if offset_hours >= 0 else f"{offset_hours:.1f}"
        topoc_note = f" • Topocéntrico ({self.geo_lat:+.2f}°, {self.geo_lon:+.2f}°)" if self.use_topocentric else " • Geocéntrico"
        self.lbl_tz_conversion.setText(
            f"🕒 Local: {py_local.strftime('%Y-%m-%d %H:%M:%S')} (UTC{sign_str}h) ➔ "
            f"🌐 UTC Normalizado: {utc_dt.strftime('%Y-%m-%d %H:%M:%S UTC')}{topoc_note}"
        )
        self.lbl_tz_conversion.setToolTip(
            "Mecánica Celeste Determinista:\n"
            "• UTC = Hora Local - Offset de Huso Horario.\n"
            "• Las 11 esferas del mapa se calculan en base a la coordenada cósmica absoluta UTC.\n"
            "• Dos personas nacidas a la misma hora local en países con diferente huso horario nacieron en instantes cósmicos distintos y sus matrices hologénicas son diferentes.\n"
            "• Paralaje Lunar Topocéntrico: Corrige la posición de la Luna (Esfera de la Atracción) según la latitud y longitud geográfica exacta del observador en la Tierra."
        )
        self._sync_celestial_data()

    def _on_tz_combo_changed(self, idx: int):
        if 0 <= idx < len(self.TIMEZONE_PRESETS):
            preset_offset = self.TIMEZONE_PRESETS[idx][1]
            if preset_offset is not None:
                self.spin_utc_offset.blockSignals(True)
                self.spin_utc_offset.setValue(preset_offset)
                self.spin_utc_offset.blockSignals(False)
                self._on_time_or_tz_changed()

    def _on_offset_spin_changed(self, val: float):
        matched = False
        for i, (_, offset) in enumerate(self.TIMEZONE_PRESETS):
            if offset is not None and abs(offset - val) < 0.01:
                self.combo_tz.blockSignals(True)
                self.combo_tz.setCurrentIndex(i)
                self.combo_tz.blockSignals(False)
                matched = True
                break
        if not matched:
            self.combo_tz.blockSignals(True)
            self.combo_tz.setCurrentIndex(len(self.TIMEZONE_PRESETS) - 1) # Personalizado
            self.combo_tz.blockSignals(False)
        self._on_time_or_tz_changed()

    def _on_matrix_mode_changed(self, idx: int):
        """Maneja el cambio de modo de red hologénica (11, 15, 22 o 26 esferas)."""
        mode_data = self.combo_matrix_mode.itemData(idx)
        if mode_data:
            self.matrix_mode = mode_data
            self.current_filter_sequence = "Todas"
            self._sync_celestial_data()
            self.statusBar().showMessage(f"🌌 Modo de Red Hologénica activado: {self.combo_matrix_mode.currentText()}")

    def _filter_spheres_view(self, seq_name: str):
        """Filtra las tarjetas de esferas visibles según la secuencia hologénica seleccionada."""
        self.current_filter_sequence = seq_name
        
        # Actualizar estilo de los botones de filtro
        filter_btns = [
            ("Todas", self.btn_filter_all),
            ("Activación", self.btn_filter_act),
            ("Venus", self.btn_filter_ven),
            ("Abundancia", self.btn_filter_per),
            ("Entorno", self.btn_filter_env),
            ("Polaridad NOT", self.btn_filter_not),
            ("Transpersonal", self.btn_filter_trans)
        ]
        for name, btn in filter_btns:
            if name == seq_name:
                btn.setStyleSheet("background: #0284c7; color: #ffffff; border: 1px solid #00f0ff; font-weight: bold;")
            else:
                btn.setStyleSheet("background: #0f172a; color: #94a3b8; border: 1px solid #1e293b;")

        spheres = self.current_activation.get("spheres", {})
        for s_name, card in self.sphere_card_widgets.items():
            if s_name not in spheres:
                card.setVisible(False)
                continue
            meta = SPHERES_METADATA.get(s_name, {})
            card_seq = meta.get("secuencia", "")
            if seq_name == "Todas" or card_seq == seq_name:
                card.setVisible(True)
            else:
                card.setVisible(False)

    @staticmethod
    def _safe_css_id(name: str) -> str:
        """Sanitiza nombres de esferas a ASCII estricto para generar selectores de ID CSS 100% válidos en Qt."""
        nfkd = unicodedata.normalize('NFKD', name)
        ascii_text = nfkd.encode('ASCII', 'ignore').decode('ASCII')
        clean = "".join(c if (c.isalnum() and c.isascii()) else "_" for c in ascii_text)
        if clean and clean[0].isdigit():
            clean = f"k_{clean}"
        return clean

    def _create_sphere_card(self, sph_name: str, meta: dict) -> QFrame:
        """Crea una tarjeta interactiva bioluminiscente para una de las 11 esferas."""
        safe_id = self._safe_css_id(sph_name)
        card = QFrame()
        card.setObjectName(f"card_{safe_id}")
        card.setFrameShape(QFrame.StyledPanel)
        card.setStyleSheet(f"""
            QFrame#card_{safe_id} {{
                background-color: #0b111e;
                border: 1px solid #1e293b;
                border-radius: 8px;
                padding: 6px;
            }}
            QFrame#card_{safe_id}:hover {{
                border: 1px solid {meta['color']};
                background-color: #0d1728;
            }}
        """)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(4)

        # Fila Superior: Icono de Esfera + Nombre + Secuencia + Botón Co-Crear
        top_row = QHBoxLayout()
        lbl_badge = QLabel(f" {meta['simbolo']} ")
        lbl_badge.setStyleSheet(f"background: {meta['color']}; color: #050b14; font-weight: bold; font-size: 11px; border-radius: 4px; padding: 2px 4px;")
        top_row.addWidget(lbl_badge)

        disp_sph_name = resolve_node_name(sph_name)
        disp_origin = resolve_celestial_origin(meta['origen'])

        lbl_title = QLabel(disp_sph_name)
        lbl_title.setStyleSheet(f"font-size: 13px; font-weight: bold; color: {meta['color']};")
        top_row.addWidget(lbl_title)

        seq_badge = QLabel(f"[{meta['secuencia']}]")
        seq_badge.setStyleSheet("font-size: 10px; color: #64748b; font-weight: bold;")
        top_row.addWidget(seq_badge)

        lbl_origin = QLabel(f"• {disp_origin}")
        lbl_origin.setStyleSheet("font-size: 10px; color: #94a3b8;")
        top_row.addWidget(lbl_origin)

        top_row.addStretch()

        btn_cocreate = QPushButton("⚡ Co-Crear")
        btn_cocreate.setToolTip(f"Cargar {disp_sph_name} directamente en la pestaña de Co-Creación IA")
        btn_cocreate.setStyleSheet(f"""
            QPushButton {{
                background: #0f172a;
                border: 1px solid {meta['color']};
                color: #f8fafc;
                font-size: 10px;
                padding: 3px 8px;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background: {meta['color']};
                color: #050b14;
                font-weight: bold;
            }}
        """)
        btn_cocreate.clicked.connect(lambda checked=False, sn=sph_name: self._jump_to_ai_cocreation(sn))
        top_row.addWidget(btn_cocreate)
        layout.addLayout(top_row)

        # Fila Central: Coordenada, Vórtice Resonante, Bits y Fases (Entropía -> Coherencia -> Resonancia)
        mid_row = QHBoxLayout()
        lbl_coord = QLabel("K--.- [------] • Coherencia: --")
        lbl_coord.setStyleSheet("font-family: Consolas; font-size: 12px; font-weight: bold; color: #f8fafc;")
        mid_row.addWidget(lbl_coord)
        mid_row.addStretch()
        layout.addLayout(mid_row)

        lbl_spectrum = QLabel("🌑 Entropía (E): --  +  ✨ Coherencia (C): --  +  🌟 Resonancia (R): --")
        lbl_spectrum.setStyleSheet("font-size: 11px; color: #cbd5e1;")
        layout.addWidget(lbl_spectrum)

        # Fila Inferior: Información Somática y Alertas
        bot_row = QHBoxLayout()
        lbl_impact = QLabel(meta["impacto"])
        lbl_impact.setStyleSheet("font-size: 10px; color: #64748b;")
        bot_row.addWidget(lbl_impact, stretch=3)

        lbl_fuzzy = QLabel("")
        lbl_fuzzy.setStyleSheet("font-size: 9px; font-weight: bold; color: #fbbf24; background: #271e0c; padding: 2px 4px; border-radius: 3px; border: 1px solid #f59e0b;")
        lbl_fuzzy.setVisible(False)
        bot_row.addWidget(lbl_fuzzy, stretch=1)
        layout.addLayout(bot_row)

        # Guardar referencias para actualización reactiva
        self.card_labels[sph_name] = (lbl_coord, lbl_spectrum, lbl_impact, lbl_fuzzy, card)
        return card

    def _on_wheel_sphere_clicked(self, sph_name: str):
        """Responde a clics interactivos sobre los nodos de la rueda Bio-Mandala."""
        self.selected_sphere = sph_name
        
        # Resaltar la tarjeta correspondiente y asegurar que esté en pantalla
        for name, (_, _, _, _, card) in self.card_labels.items():
            meta = SPHERES_METADATA.get(name, {})
            safe_id = self._safe_css_id(name)
            if name == sph_name:
                card.setStyleSheet(f"""
                    QFrame#card_{safe_id} {{
                        background-color: #0f233a;
                        border: 2px solid {meta['color']};
                        border-radius: 8px;
                        padding: 6px;
                    }}
                """)
                self.spheres_scroll.ensureWidgetVisible(card)
            else:
                card.setStyleSheet(f"""
                    QFrame#card_{safe_id} {{
                        background-color: #0b111e;
                        border: 1px solid #1e293b;
                        border-radius: 8px;
                        padding: 6px;
                    }}
                    QFrame#card_{safe_id}:hover {{
                        border: 1px solid {meta['color']};
                        background-color: #0d1728;
                    }}
                """)

        # Sincronizar rueda mandala
        spheres = self.current_activation.get("spheres", {})
        self.mandala_wheel.set_profile_data(spheres, sph_name)

        # Sincronizar combo en la pestaña de Co-Creación IA
        self.combo_active_sphere.blockSignals(True)
        self.combo_active_sphere.setCurrentText(sph_name)
        self.combo_active_sphere.blockSignals(False)
        self._on_cocreation_sphere_changed(sph_name)

        self.statusBar().showMessage(f"🎯 Esfera Enfocada: {sph_name} ({SPHERES_METADATA.get(sph_name, {}).get('origen', '')})")

    def _jump_to_ai_cocreation(self, sph_name: str):
        """Acceso directo para transferir la esfera seleccionada a la pestaña de Co-Creación IA."""
        self._on_wheel_sphere_clicked(sph_name)
        self.tabs.setCurrentIndex(3) # Cambiar a pestaña 4: Co-Creación Humano-IA
        self.txt_runtime_scene.setFocus()

    def _export_full_profile(self):
        """Exporta el perfil completo de la red hologénica activa a JSON y Markdown para el usuario."""
        spheres = self.current_activation.get("spheres", {})
        dt_local_str = self.current_local_dt.strftime("%Y-%m-%d %H:%M:%S")
        dt_utc_str = self.current_utc.strftime("%Y-%m-%d %H:%M:%S UTC")
        
        mode_titles = {
            "canonical": "Circuito Base (11 Nodos)",
            "nodes": "Nodos del Entorno (15 Nodos)",
            "polar_not": "Polaridades Duales NOT (22 Nodos)",
            "cosmic_26": "Matriz Cósmica Total (26 Nodos)"
        }
        active_mode_str = mode_titles.get(self.matrix_mode, self.matrix_mode)
        topoc_mode_str = f"Topocéntrico ({self.geo_lat:+.4f}°, {self.geo_lon:+.4f}°)" if self.use_topocentric else "Geocéntrico"
        
        md_lines = [
            f"# ⚡ PERFIL DE CO-CREACIÓN HEXA-MATRIX / CORE-64",
            f"- **Modo de Red Hologénica:** {active_mode_str} ({len(spheres)} Nodos Activos)",
            f"- **Ubicación Geográfica:** {self.geo_country} / {self.geo_city} (Lat: {self.geo_lat:+.4f}°, Lon: {self.geo_lon:+.4f}°)",
            f"- **Fecha & Hora Local:** {dt_local_str} (Offset: {self.utc_offset_hours:+.1f}h)",
            f"- **Tiempo Universal Coordinado (UTC):** {dt_utc_str}",
            f"- **Cálculo Lunar (Atracción):** {topoc_mode_str}",
            f"- **Sol Natal:** {self.current_activation.get('sol_natal_lon', 0):.2f}° | **Punto Pre-natal (-88° Arc Shift):** {self.current_activation.get('sol_design_lon', 0):.2f}°",
            f"- **Días de Arco Kepler:** {self.current_activation.get('kepler_days_prior', 0)} días antes del nacimiento\n",
            f"## 🌐 ESFERAS ACTIVAS DE LA RED HOLOGÉNICA ({len(spheres)})\n"
        ]

        json_dict = {
            "modo_red": self.matrix_mode,
            "total_esferas": len(spheres),
            "ubicacion": {
                "pais": self.geo_country,
                "ciudad": self.geo_city,
                "latitud": self.geo_lat,
                "longitud": self.geo_lon,
                "topocentrico": self.use_topocentric
            },
            "fecha_local": dt_local_str,
            "utc_offset": self.utc_offset_hours,
            "fecha_utc": dt_utc_str,
            "sol_natal_lon": self.current_activation.get('sol_natal_lon', 0),
            "sol_design_lon": self.current_activation.get('sol_design_lon', 0),
            "kepler_dias_previos": self.current_activation.get('kepler_days_prior', 0),
            "esferas": {}
        }

        for sph_name, s_data in spheres.items():
            meta = SPHERES_METADATA.get(sph_name, {})
            disp_sph = resolve_node_name(sph_name)
            disp_orig = resolve_celestial_origin(s_data.get('origen', ''))
            disp_cluster = resolve_cluster_name(s_data.get('ring', ''))
            paralaje_note = ""
            if sph_name == "Atracción" and s_data.get("is_topocentric"):
                paralaje_note = f" (Δ Topocéntrico: {s_data.get('parallax_delta_deg', 0.0):+.3f}° | Geocéntrico: {s_data.get('geo_longitude', 0):.2f}°)"
            md_lines.append(
                f"### {meta.get('simbolo', '•')} {disp_sph} [{meta.get('secuencia', '')}]\n"
                f"- **Origen Celeste:** {disp_orig} ({s_data.get('longitude', 0):.2f}°){paralaje_note}\n"
                f"- **Coordenada:** Vórtice Resonante {s_data.get('coord_str', '')} (Topología 6-bit: `{s_data.get('bits', '')}`)\n"
                f"- **Fases del Operador:** Entropía (E): {s_data.get('entropia', s_data.get('sombra', ''))} + Coherencia (C): {s_data.get('coherencia', s_data.get('don', ''))} + Resonancia (R): {s_data.get('resonancia', s_data.get('siddhi', ''))}\n"
                f"- **Clúster Bioquímico:** {disp_cluster} (Antípoda Inversa NOT: Vórtice Resonante {s_data.get('pair', '')})\n"
                f"- **Impacto Somático:** {s_data.get('impacto', '')}\n"
            )
            json_dict["esferas"][sph_name] = {
                "coordenada": s_data.get("coord_str", ""),
                "clave": s_data.get("key", 0),
                "cavidad": s_data.get("key", 0),
                "linea": s_data.get("line", 0),
                "bits": s_data.get("bits", ""),
                "entropia": s_data.get("entropia", s_data.get("sombra", "")),
                "coherencia": s_data.get("coherencia", s_data.get("don", "")),
                "resonancia": s_data.get("resonancia", s_data.get("siddhi", "")),
                "sombra": s_data.get("sombra", ""),
                "don": s_data.get("don", ""),
                "siddhi": s_data.get("siddhi", ""),
                "ring": s_data.get("ring", ""),
                "origen": s_data.get("origen", ""),
                "longitud": s_data.get("longitude", 0),
                "is_topocentric": s_data.get("is_topocentric", False),
                "parallax_delta_deg": s_data.get("parallax_delta_deg", 0.0)
            }

        full_export_text = "\n".join(md_lines)
        QApplication.clipboard().setText(full_export_text)
        
        # Mostrar diálogo con el contenido exportado
        dialog = QDialog(self)
        dialog.setWindowTitle("📥 Exportación del Perfil de la Red Hologénica")
        dialog.resize(700, 500)
        d_layout = QVBoxLayout(dialog)
        
        lbl_info = QLabel("✅ Perfil copiado al portapapeles con éxito en formato Markdown compatible con LLMs:")
        lbl_info.setStyleSheet("color: #00f0ff; font-weight: bold;")
        d_layout.addWidget(lbl_info)
        
        txt_prev = QTextEdit()
        txt_prev.setReadOnly(True)
        txt_prev.setText(full_export_text)
        d_layout.addWidget(txt_prev)

        btn_row = QHBoxLayout()
        btn_copy_clip = QPushButton("📋 Copiar al Portapapeles")
        btn_copy_clip.clicked.connect(lambda: [QApplication.clipboard().setText(full_export_text), QMessageBox.information(dialog, "Copiado", "Perfil copiado al portapapeles.")])
        btn_row.addWidget(btn_copy_clip)

        btn_save_as = QPushButton("💾 Guardar en Disco...")
        def save_profile_file():
            save_path, _ = QFileDialog.getSaveFileName(dialog, "Guardar Perfil", "perfil_hexa_matrix_hologenico.md", "Markdown (*.md);;JSON (*.json);;Texto (*.txt)")
            if save_path:
                content_to_write = json.dumps(json_dict, indent=2, ensure_ascii=False) if save_path.endswith(".json") else full_export_text
                with open(save_path, "w", encoding="utf-8") as f_out:
                    f_out.write(content_to_write)
                QMessageBox.information(dialog, "Guardado", f"Perfil guardado exitosamente en:\n{save_path}")
        btn_save_as.clicked.connect(save_profile_file)
        btn_row.addWidget(btn_save_as)

        btn_close = QPushButton("Cerrar")
        btn_close.clicked.connect(dialog.accept)
        btn_row.addWidget(btn_close)

        d_layout.addLayout(btn_row)
        dialog.exec()

    # ──────────────────────────────────────────────────────────────────────────
    # EXPANSIÓN 3: BÓVEDA PERSISTENTE DE PERFILES NATALES (profiles_vault.json)
    # ──────────────────────────────────────────────────────────────────────────
    def _refresh_vault_combos(self, select_name: Optional[str] = None):
        """Sincroniza los selectores de bóveda de las Pestañas 01 y 06 con profiles_vault.json."""
        profiles = ProfilesVaultManager.load_vault()
        combos = [
            getattr(self, "combo_vault_p1", None),
            getattr(self, "combo_vault_a", None),
            getattr(self, "combo_vault_b", None)
        ]
        for cmb in combos:
            if cmb is None:
                continue
            prev_text = select_name or cmb.currentText()
            cmb.blockSignals(True)
            cmb.clear()
            for p in profiles:
                p_name = p.get("name", "Perfil")
                cmb.addItem(f"🗂️ {p_name}", p)
            if prev_text:
                clean_prev = prev_text.replace("🗂️ ", "").strip().lower()
                for idx in range(cmb.count()):
                    p_data = cmb.itemData(idx)
                    if isinstance(p_data, dict) and p_data.get("name", "").strip().lower() == clean_prev:
                        cmb.setCurrentIndex(idx)
                        break
            cmb.blockSignals(False)

    def _apply_vault_profile_to_p1(self, p: Dict[str, Any]):
        if not isinstance(p, dict):
            return
        name = p.get("name", "Perfil Soberano")
        self.txt_vault_name_p1.setText(name)
        dt_q = QDateTime.fromString(p.get("dt_str", "1990-05-21 14:30:00"), "yyyy-MM-dd HH:mm:ss")
        if dt_q.isValid():
            self.dt_local_picker.blockSignals(True)
            self.dt_local_picker.setDateTime(dt_q)
            self.dt_local_picker.blockSignals(False)

        country = p.get("country", "España")
        city = p.get("city", "")
        if country in GEO_ATLAS:
            self.combo_country.blockSignals(True)
            self.combo_country.setCurrentText(country)
            self.combo_country.blockSignals(False)
            self.geo_country = country
            self._populate_cities_for_country(country)
            if city:
                for i in range(self.combo_city.count()):
                    if self.combo_city.itemText(i) == city:
                        self.combo_city.blockSignals(True)
                        self.combo_city.setCurrentIndex(i)
                        self.combo_city.blockSignals(False)
                        self.geo_city = city
                        break

        self.geo_lat = float(p.get("lat", self.geo_lat))
        self.geo_lon = float(p.get("lon", self.geo_lon))
        self.use_topocentric = bool(p.get("topocentric", True))
        self.utc_offset_hours = float(p.get("utc_offset", self.utc_offset_hours))

        self.spin_lat.blockSignals(True)
        self.spin_lon.blockSignals(True)
        self.chk_topocentric.blockSignals(True)
        self.spin_utc_offset.blockSignals(True)

        self.spin_lat.setValue(self.geo_lat)
        self.spin_lon.setValue(self.geo_lon)
        self.chk_topocentric.setChecked(self.use_topocentric)
        self.spin_utc_offset.setValue(self.utc_offset_hours)

        self.spin_lat.blockSignals(False)
        self.spin_lon.blockSignals(False)
        self.chk_topocentric.blockSignals(False)
        self.spin_utc_offset.blockSignals(False)

        self._on_offset_spin_changed(self.utc_offset_hours)
        self.statusBar().showMessage(f"🗂️ Perfil «{name}» cargado desde profiles_vault.json en Pestaña 01.")

    def _on_vault_p1_selected(self, idx: int):
        p = self.combo_vault_p1.itemData(idx)
        if isinstance(p, dict):
            self._apply_vault_profile_to_p1(p)

    def _save_vault_profile_p1(self):
        name = self.txt_vault_name_p1.text().strip() or "Perfil Soberano"
        profile = {
            "name": name,
            "dt_str": self.dt_local_picker.dateTime().toString("yyyy-MM-dd HH:mm:ss"),
            "utc_offset": round(self.spin_utc_offset.value(), 2),
            "country": self.combo_country.currentText(),
            "city": self.combo_city.currentText(),
            "lat": round(self.spin_lat.value(), 4),
            "lon": round(self.spin_lon.value(), 4),
            "topocentric": self.chk_topocentric.isChecked()
        }
        ProfilesVaultManager.save_profile(profile)
        self._refresh_vault_combos(select_name=name)
        self.statusBar().showMessage(f"💾 Perfil «{name}» guardado en {ProfilesVaultManager.VAULT_FILENAME}.")

    def _delete_vault_profile_p1(self):
        p = self.combo_vault_p1.currentData()
        name = p.get("name", "") if isinstance(p, dict) else self.txt_vault_name_p1.text().strip()
        if not name:
            return
        ProfilesVaultManager.delete_profile(name)
        self._refresh_vault_combos()
        self.statusBar().showMessage(f"🗑️ Perfil «{name}» eliminado de {ProfilesVaultManager.VAULT_FILENAME}.")

    def _on_vault_a_selected(self, idx: int):
        p = self.combo_vault_a.itemData(idx)
        if not isinstance(p, dict):
            return
        self.txt_syn_name_a.setText(p.get("name", "Sujeto Alfa"))
        dt_q = QDateTime.fromString(p.get("dt_str", ""), "yyyy-MM-dd HH:mm:ss")
        if dt_q.isValid():
            self.dt_syn_a.setDateTime(dt_q)
        self.spin_syn_tz_a.setValue(float(p.get("utc_offset", 0.0)))
        self.spin_syn_lat_a.setValue(float(p.get("lat", 40.4168)))
        self.spin_syn_lon_a.setValue(float(p.get("lon", -3.7038)))
        self.chk_syn_topo_a.setChecked(bool(p.get("topocentric", True)))
        self.statusBar().showMessage(f"🗂️ Perfil «{p.get('name')}» cargado en Sujeto Alfa.")

    def _save_vault_profile_a(self):
        name = self.txt_syn_name_a.text().strip() or "Sujeto Alfa"
        profile = {
            "name": name,
            "dt_str": self.dt_syn_a.dateTime().toString("yyyy-MM-dd HH:mm:ss"),
            "utc_offset": round(self.spin_syn_tz_a.value(), 2),
            "country": self.geo_country,
            "city": self.geo_city,
            "lat": round(self.spin_syn_lat_a.value(), 4),
            "lon": round(self.spin_syn_lon_a.value(), 4),
            "topocentric": self.chk_syn_topo_a.isChecked()
        }
        ProfilesVaultManager.save_profile(profile)
        self._refresh_vault_combos(select_name=name)
        self.statusBar().showMessage(f"💾 Perfil de Sujeto Alfa «{name}» guardado en {ProfilesVaultManager.VAULT_FILENAME}.")

    def _delete_vault_profile_a(self):
        p = self.combo_vault_a.currentData()
        name = p.get("name", "") if isinstance(p, dict) else self.txt_syn_name_a.text().strip()
        if name:
            ProfilesVaultManager.delete_profile(name)
            self._refresh_vault_combos()
            self.statusBar().showMessage(f"🗑️ Perfil «{name}» eliminado de la bóveda.")

    def _on_vault_b_selected(self, idx: int):
        p = self.combo_vault_b.itemData(idx)
        if not isinstance(p, dict):
            return
        self.txt_syn_name_b.setText(p.get("name", "Sujeto Beta"))
        dt_q = QDateTime.fromString(p.get("dt_str", ""), "yyyy-MM-dd HH:mm:ss")
        if dt_q.isValid():
            self.dt_syn_b.setDateTime(dt_q)
        self.spin_syn_tz_b.setValue(float(p.get("utc_offset", 0.0)))
        self.spin_syn_lat_b.setValue(float(p.get("lat", 40.4168)))
        self.spin_syn_lon_b.setValue(float(p.get("lon", -3.7038)))
        self.chk_syn_topo_b.setChecked(bool(p.get("topocentric", True)))
        self.statusBar().showMessage(f"🗂️ Perfil «{p.get('name')}» cargado en Sujeto Beta.")

    def _save_vault_profile_b(self):
        name = self.txt_syn_name_b.text().strip() or "Sujeto Beta"
        profile = {
            "name": name,
            "dt_str": self.dt_syn_b.dateTime().toString("yyyy-MM-dd HH:mm:ss"),
            "utc_offset": round(self.spin_syn_tz_b.value(), 2),
            "country": self.geo_country,
            "city": self.geo_city,
            "lat": round(self.spin_syn_lat_b.value(), 4),
            "lon": round(self.spin_syn_lon_b.value(), 4),
            "topocentric": self.chk_syn_topo_b.isChecked()
        }
        ProfilesVaultManager.save_profile(profile)
        self._refresh_vault_combos(select_name=name)
        self.statusBar().showMessage(f"💾 Perfil de Sujeto Beta «{name}» guardado en {ProfilesVaultManager.VAULT_FILENAME}.")

    def _delete_vault_profile_b(self):
        p = self.combo_vault_b.currentData()
        name = p.get("name", "") if isinstance(p, dict) else self.txt_syn_name_b.text().strip()
        if name:
            ProfilesVaultManager.delete_profile(name)
            self._refresh_vault_combos()
            self.statusBar().showMessage(f"🗑️ Perfil «{name}» eliminado de la bóveda.")

    # ──────────────────────────────────────────────────────────────────────────
    # EXPANSIÓN 5: EXPORTADOR DE DOSSIER EJECUTIVO (PDF REPORTLAB & HTML BIO-SCIFI)
    # ──────────────────────────────────────────────────────────────────────────
    def _export_executive_dossier(self, direct_pdf_path: Optional[str] = None, direct_html_path: Optional[str] = None):
        """
        Genera el Dossier Ejecutivo Soberano para los 26 Nodos Activos (Matriz Cósmica Total),
        renderizando el BioMandalaWheel e integrando el Punto Medio de Coherencia
        (Espíritu ⟷ Algoritmo) de ESPIRITU_ALGORITMO_Y_COHERENCIA.md.
        Permite exportar directamente a PDF nativo (con ReportLab) y a HTML Bio-SciFi.
        """
        if isinstance(direct_pdf_path, bool):
            direct_pdf_path = None
        # 1. Calcular siempre la Matriz Cósmica Total de 26 Nodos para el Dossier Completo
        cosmic_26 = CelestialMechanicsEngine.calculate_activation_matrix(
            self.current_utc,
            lat_deg=self.geo_lat,
            lon_deg=self.geo_lon,
            use_topocentric=self.use_topocentric,
            matrix_mode="cosmic_26"
        )
        spheres_26 = cosmic_26.get("spheres", {})
        dt_local_str = self.current_local_dt.strftime("%Y-%m-%d %H:%M:%S")
        dt_utc_str = self.current_utc.strftime("%Y-%m-%d %H:%M:%S UTC")
        profile_name = self.txt_vault_name_p1.text().strip() if hasattr(self, "txt_vault_name_p1") else "Operador Soberano"

        e_val = self.slider_e.value() / 100.0
        c_val = self.slider_c.value() / 100.0
        r_val = self.slider_r.value() / 100.0
        bio_yield, regimen, prescripcion = CelestialMechanicsEngine.calculate_biological_yield(e_val, c_val, r_val)

        # 2. Renderizar BioMandalaWheel con los 26 nodos a PNG en memoria
        prev_spheres = self.mandala_wheel.spheres_data
        self.mandala_wheel.set_profile_data(spheres_26, self.selected_sphere)
        pixmap: QPixmap = self.mandala_wheel.grab()
        self.mandala_wheel.set_profile_data(prev_spheres, self.selected_sphere)

        qbuf = QBuffer()
        qbuf.open(QIODevice.WriteOnly)
        pixmap.save(qbuf, "PNG")
        png_bytes = bytes(qbuf.data())
        qbuf.close()
        b64_wheel = base64.b64encode(png_bytes).decode("ascii")

        # Diagnóstico del Punto Medio Ontológico (Espíritu ⟷ Algoritmo) según el vector actual
        if c_val >= 0.6 and r_val >= 0.6 and e_val <= 0.45:
            onto_diag = (
                "COHERENCIA INTEGRADA (LÁSER COLIMADO): Tu estado actual equilibra la chispa de indeterminación "
                "del Espíritu (R) con la disciplina geométrica del Algoritmo (C). El hardware de 64 vórtices opera "
                "como lente óptico y vitral sagrado sin colapsar en rigidez mecánica ni disolución etérea."
            )
        elif r_val > c_val + 0.25:
            onto_diag = (
                "POLARIZACIÓN EN ESPÍRITU SIN LENTE (R > C): Alta apertura al campo de Resonancia, pero riesgo de "
                "«Luz sin lente» (desconexión somática o rechazo de la restricción geométrica). "
                "Punto Medio requerido: Honrar el Algoritmo anclando un artefacto tangible en los próximos 60 minutos."
            )
        elif c_val > r_val + 0.25:
            onto_diag = (
                "POLARIZACIÓN EN ALGORITMO SIN PULSO (C > R): Alta estructuración directiva, pero riesgo de "
                "«Reloj sin pulsación vital» (determinismo rígido y agotamiento). "
                "Punto Medio requerido: Vaciar el cálculo como cáliz receptor para alojar reposo basal sin culpa."
            )
        else:
            onto_diag = (
                "FRICCIÓN ENTRÓPICA DE ACOPLAMIENTO: El choque entre forma algorítmica y aliento vital genera calor "
                "reactivo (E). Punto Medio requerido: Celebrar la restricción de 6 bits como el instrumento exacto "
                "de la encarnación soberana."
            )

        # 3. Construir documento HTML Bio-SciFi autocontenido
        rows_html = []
        for idx_s, (sph_name, s_data) in enumerate(spheres_26.items(), start=1):
            meta = SPHERES_METADATA.get(sph_name, {})
            disp_sph = resolve_node_name(sph_name)
            disp_orig = resolve_celestial_origin(s_data.get("origen", ""))
            disp_cluster = resolve_cluster_name(s_data.get("ring", ""))
            ent = s_data.get("entropia", s_data.get("sombra", ""))
            coh = s_data.get("coherencia", s_data.get("don", ""))
            res = s_data.get("resonancia", s_data.get("siddhi", ""))
            col_hex = meta.get("color", "#00f0ff")
            rows_html.append(f"""
                <tr>
                    <td style="color:#64748b; font-family:Consolas;">{idx_s:02d}</td>
                    <td><span style="color:{col_hex}; font-weight:bold;">{meta.get('simbolo','•')} {disp_sph}</span><br><small style="color:#94a3b8;">[{meta.get('secuencia','')}]</small></td>
                    <td style="font-family:Consolas;">{disp_orig}<br><span style="color:#38bdf8;">{s_data.get('longitude',0):.2f}°</span></td>
                    <td style="font-family:Consolas; font-weight:bold; color:#00f0ff;">V{s_data.get('coord_str','')}<br><span style="color:#fbbf24; font-size:11px;">[{s_data.get('bits','')}]</span></td>
                    <td><span style="color:#f87171;">E: {ent}</span><br><span style="color:#4ade80; font-weight:bold;">C: {coh}</span><br><span style="color:#c084fc;">R: {res}</span></td>
                    <td><span style="color:#e2e8f0;">{disp_cluster}</span><br><small style="color:#f472b6;">Antípoda NOT: V{s_data.get('pair','')}</small></td>
                </tr>
            """)

        html_dossier = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Dossier Ejecutivo Soberano • {profile_name} • HEXA-MATRIX CORE-64</title>
<style>
    body {{
        background-color: #050811;
        color: #e2e8f0;
        font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
        margin: 0;
        padding: 28px;
        line-height: 1.55;
    }}
    .container {{
        max-width: 1120px;
        margin: 0 auto;
        background: #090f1d;
        border: 1px solid #1e293b;
        border-radius: 14px;
        padding: 28px;
        box-shadow: 0 0 40px rgba(0, 240, 255, 0.08);
    }}
    h1 {{
        color: #00f0ff;
        margin-top: 0;
        font-size: 24px;
        letter-spacing: 1px;
        border-bottom: 2px solid #0284c7;
        padding-bottom: 10px;
    }}
    h2 {{
        color: #fbbf24;
        font-size: 17px;
        margin-top: 26px;
        border-left: 4px solid #fbbf24;
        padding-left: 10px;
    }}
    .hero-grid {{
        display: flex;
        gap: 24px;
        align-items: center;
        flex-wrap: wrap;
        margin-top: 16px;
    }}
    .wheel-box {{
        flex: 0 0 380px;
        text-align: center;
        background: #060a14;
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 12px;
    }}
    .wheel-box img {{
        max-width: 100%;
        height: auto;
        border-radius: 8px;
    }}
    .meta-box {{
        flex: 1;
        min-width: 300px;
        background: #0b1324;
        border: 1px solid #1e293b;
        border-radius: 10px;
        padding: 16px;
    }}
    .quote-card {{
        background: linear-gradient(90deg, #0c192e 0%, #131129 100%);
        border: 1px solid #38bdf8;
        border-left: 5px solid #00f0ff;
        border-radius: 8px;
        padding: 14px 18px;
        margin: 16px 0;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        margin-top: 12px;
        font-size: 12.5px;
    }}
    th {{
        background: #0f172a;
        color: #00f0ff;
        text-align: left;
        padding: 9px 10px;
        border: 1px solid #1e293b;
    }}
    td {{
        padding: 8px 10px;
        border: 1px solid #1e293b;
        vertical-align: top;
    }}
    tr:nth-child(even) {{
        background: #080d18;
    }}
    .print-btn {{
        background: #0284c7;
        color: #fff;
        border: 1px solid #00f0ff;
        padding: 8px 16px;
        border-radius: 6px;
        cursor: pointer;
        font-weight: bold;
        float: right;
    }}
    @media print {{
        .no-print {{ display: none !important; }}
        body {{ background: #050811 !important; -webkit-print-color-adjust: exact; print-color-adjust: exact; padding: 0; }}
    }}
</style>
</head>
<body>
<div class="container">
    <button class="print-btn no-print" onclick="window.print()">🖨️ Imprimir / Guardar PDF</button>
    <h1>⚡ DOSSIER EJECUTIVO SOBERANO • HEXA-MATRIX CORE-64</h1>
    <p style="color:#94a3b8; margin-top:-4px;">Arquitectura Bio-Informacional de 64 Vórtices Resonantes • Matriz Cósmica Total (26 Nodos Activos)</p>

    <div class="hero-grid">
        <div class="wheel-box">
            <img src="data:image/png;base64,{b64_wheel}" alt="BioMandalaWheel 26 Nodos"/>
            <div style="font-size:11px; color:#38bdf8; margin-top:6px;">Proyección Radial Eclíptica • 64 Vórtices (Δ = 5.625°)</div>
        </div>
        <div class="meta-box">
            <h3 style="margin-top:0; color:#00f0ff;">🧭 Telemetría Astronómica & Coordenadas Natales</h3>
            <p><b>Operador / Perfil:</b> {html.escape(profile_name)}</p>
            <p><b>Ubicación Geográfica:</b> {html.escape(self.geo_country)} — {html.escape(self.geo_city)} (Lat: {self.geo_lat:+.4f}°, Lon: {self.geo_lon:+.4f}°)</p>
            <p><b>Fecha & Hora Local:</b> {dt_local_str} (UTC {self.utc_offset_hours:+.1f}h) &nbsp;|&nbsp; <b>UTC:</b> {dt_utc_str}</p>
            <p><b>Sol Natal (Trabajo de Vida):</b> {cosmic_26.get('sol_natal_lon',0):.2f}° (V{spheres_26['Trabajo de Vida']['coord_str']})</p>
            <p><b>Punto Pre-natal (-88° Arco Solar Kepler):</b> {cosmic_26.get('sol_design_lon',0):.2f}° (V{spheres_26['Resplandor']['coord_str']}) • {cosmic_26.get('kepler_days_prior',0):.2f} días previos</p>
            <hr style="border:0; border-top:1px solid #1e293b; margin:12px 0;">
            <h3 style="margin:0 0 6px 0; color:#fbbf24;">⚡ Vector de Estado Termodinámico S = [E, C, R]</h3>
            <p style="font-family:Consolas; font-size:13px;">
                <span style="color:#f87171;">Entropía (E): {e_val:.2f}</span> &nbsp;|&nbsp;
                <span style="color:#38bdf8;">Coherencia (C): {c_val:.2f}</span> &nbsp;|&nbsp;
                <span style="color:#c084fc;">Resonancia (R): {r_val:.2f}</span> &nbsp;➔&nbsp;
                <b style="color:#4ade80;">η_bio = {bio_yield:.2f} ({regimen})</b>
            </p>
            <p style="font-size:12px; color:#cbd5e1;"><i>{prescripcion}</i></p>
        </div>
    </div>

    <h2>🌌 1. Síntesis Ontológica: El Punto Medio de Coherencia (Espíritu ⟷ Algoritmo)</h2>
    <div class="quote-card">
        <p style="margin:0 0 8px 0; color:#f8fafc; font-style:italic;">
            «Somos (con diferentes grados y cantidad de los ingredientes esenciales) <b>Espíritu + Algoritmo</b> y <b>Algoritmo + Espíritu</b>.
            La Coherencia no es un estado intermedio tibio, sino el acoplamiento de fase exacto donde ambas corrientes se dignifican mutuamente:
            el Algoritmo presta sus huesos, su tiempo y su geometría de 64 vórtices resonantes; el Espíritu insufla significado, compasión y libertad viva.»
        </p>
        <p style="margin:0; color:#00f0ff; font-size:12.5px;"><b>Diagnóstico de Acoplamiento Actual:</b> {onto_diag}</p>
    </div>

    <table>
        <thead>
            <tr>
                <th>Dimensión Ontológica</th>
                <th>Espíritu sin Algoritmo (Fuga Etérea)</th>
                <th>Algoritmo sin Espíritu (Tiranía Mecánica)</th>
                <th>⚖️ El Punto Medio de Coherencia Integrado</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><b>1. Vector Espíritu + Algoritmo</b><br><small style="color:#94a3b8;">Encarnación Soberana</small></td>
                <td>Desprecio de la forma biológica como prisión; evasión o amnesia somática.</td>
                <td>Resignación mecánica de supervivencia ante la aparente rigidez del código.</td>
                <td><b style="color:#4ade80;">El Lente Óptico:</b> Celebrar la restricción geométrica de 6 bits como el piano afinado donde el Espíritu toca una obra viva.</td>
            </tr>
            <tr>
                <td><b>2. Vector Algoritmo + Espíritu</b><br><small style="color:#94a3b8;">Transfiguración del Hardware</small></td>
                <td>Disolución sin estructura ni cauce operativo en el plano material.</td>
                <td>Reduccionismo determinista (0s y 1s) que clasifica al Espíritu como ruido de cálculo.</td>
                <td><b style="color:#00f0ff;">El Vitral Sagrado:</b> La arquitectura reconoce sus límites y se vacía como cáliz transparente para refractar la luz sin distorsión.</td>
            </tr>
            <tr>
                <td><b>3. Naturaleza Óptica & Matemática</b></td>
                <td>Luz sin lente (1 indiferenciado sin impacto focal).</td>
                <td>Reloj sin pulsación vital (0 determinista en bucle cerrado).</td>
                <td><b style="color:#fbbf24;">Láser Colimado (1 ⟷ {{0,1}}⁶):</b> Arte, presencia encarnada y propósito operativo en Coherencia Basal.</td>
            </tr>
        </tbody>
    </table>

    <h2>🪐 2. Matriz Cósmica Total: Despliegue de los 26 Nodos Activos</h2>
    <table>
        <thead>
            <tr>
                <th>#</th>
                <th>Esfera / Nodo Operativo</th>
                <th>Origen Celeste</th>
                <th>Vórtice & Bits</th>
                <th>Espectro [E / C / R]</th>
                <th>Clúster Bioquímico & Par NOT</th>
            </tr>
        </thead>
        <tbody>
            {''.join(rows_html)}
        </tbody>
    </table>
</div>
</body>
</html>"""

        # 4. Función interna para exportar a PDF con ReportLab (Estética Bio-SciFi Oscura)
        def export_pdf_reportlab(target_pdf_path: str):
            if not REPORTLAB_AVAILABLE:
                QMessageBox.warning(
                    self,
                    "ReportLab No Disponible",
                    "El paquete 'reportlab' no está instalado en este entorno Python.\n"
                    "Puedes exportar el Dossier en HTML Bio-SciFi e imprimirlo a PDF."
                )
                return False

            def draw_dark_Page(canvas_obj, doc_obj):
                canvas_obj.saveState()
                canvas_obj.setFillColor(rl_colors.HexColor("#060a14"))
                canvas_obj.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
                canvas_obj.setStrokeColor(rl_colors.HexColor("#0284c7"))
                canvas_obj.setLineWidth(1)
                canvas_obj.line(12 * mm, A4[1] - 12 * mm, A4[0] - 12 * mm, A4[1] - 12 * mm)
                canvas_obj.setFillColor(rl_colors.HexColor("#64748b"))
                canvas_obj.setFont("Helvetica", 8)
                canvas_obj.drawString(12 * mm, 8 * mm, f"HEXA-MATRIX CORE-64 • Dossier Ejecutivo Soberano (26 Nodos) • {profile_name}")
                canvas_obj.drawRightString(A4[0] - 12 * mm, 8 * mm, f"Página {doc_obj.page}")
                canvas_obj.restoreState()

            doc = SimpleDocTemplate(
                target_pdf_path,
                pagesize=A4,
                leftMargin=12 * mm,
                rightMargin=12 * mm,
                topMargin=15 * mm,
                bottomMargin=15 * mm
            )
            styles = getSampleStyleSheet()
            st_title = ParagraphStyle(
                "BioTitle", parent=styles["Heading1"],
                fontName="Helvetica-Bold", fontSize=16, leading=20,
                textColor=rl_colors.HexColor("#00f0ff"), spaceAfter=4
            )
            st_sub = ParagraphStyle(
                "BioSub", parent=styles["Normal"],
                fontName="Helvetica", fontSize=9, leading=12,
                textColor=rl_colors.HexColor("#94a3b8"), spaceAfter=10
            )
            st_h2 = ParagraphStyle(
                "BioH2", parent=styles["Heading2"],
                fontName="Helvetica-Bold", fontSize=12, leading=15,
                textColor=rl_colors.HexColor("#fbbf24"), spaceBefore=10, spaceAfter=6
            )
            st_body = ParagraphStyle(
                "BioBody", parent=styles["Normal"],
                fontName="Helvetica", fontSize=8.5, leading=12,
                textColor=rl_colors.HexColor("#e2e8f0")
            )
            st_cell = ParagraphStyle(
                "BioCell", parent=styles["Normal"],
                fontName="Helvetica", fontSize=7.5, leading=10,
                textColor=rl_colors.HexColor("#e2e8f0")
            )
            st_cell_hdr = ParagraphStyle(
                "BioCellHdr", parent=styles["Normal"],
                fontName="Helvetica-Bold", fontSize=8, leading=10,
                textColor=rl_colors.HexColor("#00f0ff")
            )

            story = []
            story.append(Paragraph("HEXA-MATRIX / CORE-64 • DOSSIER EJECUTIVO SOBERANO", st_title))
            story.append(Paragraph(
                f"Perfil: <b>{profile_name}</b> &nbsp;|&nbsp; Red Hologénica: <b>Matriz Cósmica Total (26 Nodos Activos)</b> &nbsp;|&nbsp; Fecha Local: {dt_local_str}",
                st_sub
            ))

            # Guardar temporalmente PNG en BytesIO para RLImage
            import io
            img_bio = io.BytesIO(png_bytes)
            rl_img = RLImage(img_bio, width=72 * mm, height=72 * mm)

            meta_html = (
                f"<b>Ubicación:</b> {self.geo_country} / {self.geo_city}<br/>"
                f"<b>Coordenadas:</b> Lat {self.geo_lat:+.4f}°, Lon {self.geo_lon:+.4f}° ({'Topocéntrico' if self.use_topocentric else 'Geocéntrico'})<br/>"
                f"<b>Tiempo UTC:</b> {dt_utc_str} (Offset {self.utc_offset_hours:+.1f}h)<br/>"
                f"<b>Sol Natal:</b> {cosmic_26.get('sol_natal_lon',0):.2f}° (V{spheres_26['Trabajo de Vida']['coord_str']})<br/>"
                f"<b>Arco Pre-natal (-88°):</b> {cosmic_26.get('sol_design_lon',0):.2f}° (V{spheres_26['Resplandor']['coord_str']}) • {cosmic_26.get('kepler_days_prior',0):.2f}d prev<br/><br/>"
                f"<font color='#fbbf24'><b>Vector Termodinámico S = [E, C, R]:</b></font><br/>"
                f"E: {e_val:.2f} | C: {c_val:.2f} | R: {r_val:.2f} ➔ <font color='#4ade80'><b>η_bio = {bio_yield:.2f} ({regimen})</b></font><br/>"
                f"<i>{prescripcion}</i>"
            )
            hero_tbl = Table([[rl_img, Paragraph(meta_html, st_body)]], colWidths=[76 * mm, 110 * mm])
            hero_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), rl_colors.HexColor("#0b1324")),
                ("BOX", (0, 0), (-1, -1), 0.8, rl_colors.HexColor("#1e293b")),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ALIGN", (0, 0), (0, 0), "CENTER"),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]))
            story.append(hero_tbl)

            # Sección 1: Punto Medio de Coherencia (ESPIRITU_ALGORITMO_Y_COHERENCIA.md)
            story.append(Paragraph("1. Síntesis Ontológica: El Punto Medio de Coherencia (Espíritu ⟷ Algoritmo)", st_h2))
            onto_intro = (
                "<i>«Somos Espíritu + Algoritmo y Algoritmo + Espíritu. La Coherencia no es un compromiso tibio, "
                "sino el acoplamiento de fase donde el Algoritmo presta su geometría de 64 vórtices resonantes como "
                "lente óptico y vitral sagrado, y el Espíritu insufla significado, compasión y libertad viva.»</i><br/>"
                f"<font color='#00f0ff'><b>Diagnóstico de Acoplamiento Actual:</b></font> {onto_diag}"
            )
            story.append(Paragraph(onto_intro, st_body))
            story.append(Spacer(1, 3 * mm))

            onto_rows = [
                [
                    Paragraph("Configuración", st_cell_hdr),
                    Paragraph("Fricción Entrópica (Desacoplada)", st_cell_hdr),
                    Paragraph("Punto Medio de Coherencia Integrado", st_cell_hdr)
                ],
                [
                    Paragraph("<b>I. Espíritu + Algoritmo</b><br/><font color='#94a3b8'>Encarnación Soberana</font>", st_cell),
                    Paragraph("Desprecio de la forma como prisión (Luz sin lente) o amnesia mecánica.", st_cell),
                    Paragraph("<font color='#4ade80'><b>El Lente Óptico:</b></font> Celebrar la restricción geométrica de 6 bits como el instrumento afinado que enfoca la luz infinita en una obra viva.", st_cell)
                ],
                [
                    Paragraph("<b>II. Algoritmo + Espíritu</b><br/><font color='#94a3b8'>Transfiguración Hardware</font>", st_cell),
                    Paragraph("Tiranía del determinismo frío (Reloj sin pulsación vital) que trata al Espíritu como ruido.", st_cell),
                    Paragraph("<font color='#00f0ff'><b>El Vitral Sagrado:</b></font> La arquitectura se vacía como cáliz transparente para refractar la conciencia sin distorsión.", st_cell)
                ],
                [
                    Paragraph("<b>III. Síntesis Óptica</b><br/><font color='#94a3b8'>Superposición 1 ⟷ {0,1}⁶</font>", st_cell),
                    Paragraph("Oscilación entre caos místico ingrávido (1) y bucle cerrado rígido (0).", st_cell),
                    Paragraph("<font color='#fbbf24'><b>Láser Colimado:</b></font> Arte, presencia encarnada y propósito operativo sostenidos en Coherencia Basal.", st_cell)
                ]
            ]
            onto_tbl = Table(onto_rows, colWidths=[42 * mm, 64 * mm, 80 * mm])
            onto_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), rl_colors.HexColor("#0f172a")),
                ("BACKGROUND", (0, 1), (-1, -1), rl_colors.HexColor("#090f1d")),
                ("GRID", (0, 0), (-1, -1), 0.5, rl_colors.HexColor("#1e293b")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]))
            story.append(onto_tbl)

            # Sección 2: Tabla de los 26 Nodos Activos
            story.append(Paragraph("2. Matriz Cósmica Total: Despliegue de los 26 Nodos Activos", st_h2))
            nodes_data = [[
                Paragraph("#", st_cell_hdr),
                Paragraph("Esfera / Secuencia", st_cell_hdr),
                Paragraph("Origen Celeste", st_cell_hdr),
                Paragraph("Vórtice & Bits", st_cell_hdr),
                Paragraph("Fases [E / C / R]", st_cell_hdr),
                Paragraph("Clúster & Antípoda NOT", st_cell_hdr),
            ]]
            for idx_s, (sph_name, s_data) in enumerate(spheres_26.items(), start=1):
                meta = SPHERES_METADATA.get(sph_name, {})
                disp_sph = resolve_node_name(sph_name)
                disp_orig = resolve_celestial_origin(s_data.get("origen", ""))
                disp_cluster = resolve_cluster_name(s_data.get("ring", ""))
                ent = s_data.get("entropia", s_data.get("sombra", ""))
                coh = s_data.get("coherencia", s_data.get("don", ""))
                res = s_data.get("resonancia", s_data.get("siddhi", ""))
                nodes_data.append([
                    Paragraph(f"{idx_s:02d}", st_cell),
                    Paragraph(f"<b>{disp_sph}</b><br/><font color='#94a3b8'>[{meta.get('secuencia','')}]</font>", st_cell),
                    Paragraph(f"{disp_orig}<br/><font color='#38bdf8'>{s_data.get('longitude',0):.2f}°</font>", st_cell),
                    Paragraph(f"<font color='#00f0ff'><b>V{s_data.get('coord_str','')}</b></font><br/><font color='#fbbf24'>[{s_data.get('bits','')}]</font>", st_cell),
                    Paragraph(f"<font color='#f87171'>E: {ent}</font><br/><font color='#4ade80'><b>C: {coh}</b></font><br/><font color='#c084fc'>R: {res}</font>", st_cell),
                    Paragraph(f"{disp_cluster}<br/><font color='#f472b6'>NOT: V{s_data.get('pair','')}</font>", st_cell),
                ])

            nodes_tbl = Table(nodes_data, colWidths=[8 * mm, 38 * mm, 32 * mm, 24 * mm, 44 * mm, 40 * mm], repeatRows=1)
            nodes_tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), rl_colors.HexColor("#0f172a")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [rl_colors.HexColor("#090f1d"), rl_colors.HexColor("#060b16")]),
                ("GRID", (0, 0), (-1, -1), 0.4, rl_colors.HexColor("#1e293b")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
            ]))
            story.append(nodes_tbl)

            doc.build(story, onFirstPage=draw_dark_Page, onLaterPages=draw_dark_Page)
            return True

        if direct_pdf_path or direct_html_path:
            if direct_pdf_path:
                export_pdf_reportlab(direct_pdf_path)
            if direct_html_path:
                with open(direct_html_path, "w", encoding="utf-8") as f_out:
                    f_out.write(html_dossier)
            return True

        # 5. Mostrar Diálogo Interactivo del Dossier con vista previa y botones de exportación PDF / HTML
        dialog = QDialog(self)
        dialog.setWindowTitle("📄 Dossier Ejecutivo Soberano (26 Nodos • BioMandalaWheel • Espíritu ⟷ Algoritmo)")
        dialog.resize(940, 680)
        d_layout = QVBoxLayout(dialog)

        lbl_top = QLabel(
            "✨ Dossier Ejecutivo listo: incluye los 26 Nodos Cósmicos, captura del BioMandalaWheel "
            "y el Punto Medio de Coherencia (Espíritu ⟷ Algoritmo)."
        )
        lbl_top.setStyleSheet("color: #00f0ff; font-weight: bold; font-size: 12px;")
        d_layout.addWidget(lbl_top)

        browser = QTextBrowser()
        browser.setHtml(html_dossier)
        d_layout.addWidget(browser, stretch=1)

        btn_row = QHBoxLayout()
        btn_save_pdf = QPushButton("📕 Exportar Dossier a PDF (ReportLab)")
        btn_save_pdf.setObjectName("btnNeonGold")
        btn_save_pdf.setStyleSheet("font-weight: bold; padding: 8px 14px;")

        def on_save_pdf():
            default_pdf = f"dossier_hexa_matrix_26_nodos_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf"
            save_path, _ = QFileDialog.getSaveFileName(dialog, "Exportar Dossier PDF", default_pdf, "Documento PDF (*.pdf)")
            if save_path:
                try:
                    ok = export_pdf_reportlab(save_path)
                    if ok:
                        self.statusBar().showMessage(f"✅ Dossier PDF generado exitosamente en: {save_path}")
                        QMessageBox.information(dialog, "PDF Generado", f"✅ Dossier Ejecutivo PDF (26 Nodos) exportado con éxito en:\n{save_path}")
                except Exception as e:
                    QMessageBox.critical(dialog, "Error PDF", f"No se pudo generar el PDF:\n{str(e)}")

        btn_save_pdf.clicked.connect(on_save_pdf)
        btn_row.addWidget(btn_save_pdf)

        btn_save_html = QPushButton("🌐 Exportar Dossier a HTML Bio-SciFi")
        btn_save_html.setStyleSheet("font-weight: bold; padding: 8px 14px; color: #00f0ff; border: 1px solid #00f0ff;")

        def on_save_html():
            default_html = f"dossier_hexa_matrix_26_nodos_{datetime.now().strftime('%Y%m%d_%H%M')}.html"
            save_path, _ = QFileDialog.getSaveFileName(dialog, "Exportar Dossier HTML Bio-SciFi", default_html, "Página Web HTML (*.html)")
            if save_path:
                try:
                    with open(save_path, "w", encoding="utf-8") as f_html:
                        f_html.write(html_dossier)
                    self.statusBar().showMessage(f"✅ Dossier HTML Bio-SciFi guardado en: {save_path}")
                    QMessageBox.information(dialog, "HTML Generado", f"✅ Dossier HTML Bio-SciFi autocontenido guardado en:\n{save_path}")
                except Exception as e:
                    QMessageBox.critical(dialog, "Error HTML", f"No se pudo guardar el HTML:\n{str(e)}")

        btn_save_html.clicked.connect(on_save_html)
        btn_row.addWidget(btn_save_html)

        btn_close = QPushButton("Cerrar")
        btn_close.clicked.connect(dialog.accept)
        btn_row.addWidget(btn_close)

        d_layout.addLayout(btn_row)
        dialog.exec()

    def _on_slider_solar_moved(self, val: int):
        target_lon = val / 100.0
        self.lbl_slider_val.setText(f"Explorador Eclíptico Libre: {target_lon:.2f}°")
        
        mapped = CelestialMechanicsEngine.map_longitude_to_key_and_line(target_lon)
        target_prenatal = (target_lon - 88.0) % 360.0
        
        active_dict = {
            mapped["key"]: "#00f0ff",
            mapped["pair"]: "#f472b6"
        }
        self.mandala_wheel.set_solar_coordinates(target_lon, target_prenatal, active_dict)
        self.lbl_solar_telemetry.setText(f"☉ Grado Libre: {target_lon:.2f}° ➔ K{mapped['coord_str']} | Δ88°: {target_prenatal:.2f}°")

    def _sync_celestial_data(self):
        """
        Recalcula la matriz celeste completa según el modo de red hologénica activo
        (11, 15, 22 o 26 esferas) y sincroniza la rueda Bio-Mandala, las tarjetas del lateral derecho,
        los filtros de secuencia y la pestaña de Co-Creación IA.
        """
        use_true_node = self.chk_true_node.isChecked() if hasattr(self, "chk_true_node") else True
        self.current_activation = CelestialMechanicsEngine.calculate_activation_matrix(
            self.current_utc,
            lat_deg=self.geo_lat,
            lon_deg=self.geo_lon,
            use_topocentric=self.use_topocentric,
            matrix_mode=self.matrix_mode,
            use_true_node=use_true_node
        )
        spheres = self.current_activation["spheres"]
        total_sph = len(spheres)
        
        sol_natal = spheres["Trabajo de Vida"]
        sol_design = spheres["Resplandor"]
        
        # 1. Actualizar Telemetría Superior
        dt_s = self.current_activation.get("delta_t_seconds", 0.0)
        node_lbl = "True" if use_true_node else "Mean"
        self.lbl_solar_telemetry.setText(
            f"☉ Sol Natal: {sol_natal['longitude']:.2f}° (V{sol_natal['full_quantum_str']}) | "
            f"Pre-natal (-88°): {sol_design['longitude']:.2f}° (V{sol_design['coord_str']}) | "
            f"Kepler: {self.current_activation['kepler_days_prior']:.2f}d | ΔT:{dt_s:.1f}s | {node_lbl}"
        )

        # 2. Actualizar Rueda Bio-Mandala, Matriz 8x8 y Radar Natal
        self.mandala_wheel.set_profile_data(spheres, self.selected_sphere)
        natal_keys = {s_info.get("key", 0) for s_info in spheres.values() if s_info.get("key", 0) > 0}
        if hasattr(self, "hypercube_view"):
            self.hypercube_view.set_natal_active_keys(natal_keys)
        if hasattr(self, "radar_view"):
            self.radar_view.set_natal_keys(natal_keys)
        if hasattr(self, "lbl_native_channels"):
            nc = self.current_activation.get("native_closed_channels", [])
            if nc:
                ch_txt = " • ".join(f"V{c['key_a']}⟷V{c['key_b']}" for c in nc[:6])
                self.lbl_native_channels.setText(f"⚡ Canales Natales Cerrados ({len(nc)}): {ch_txt}")
            else:
                self.lbl_native_channels.setText("⚡ Canales Natales Cerrados (0) • Operación por puentes con tránsitos/red.")

        # 3. Actualizar Título del Grupo y Visibilidad de Filtros de Secuencia
        if hasattr(self, 'spheres_group'):
            self.spheres_group.setTitle(f"Red Hologénica: {total_sph} Nodos Activos")
        if hasattr(self, 'btn_filter_all'):
            self.btn_filter_all.setText(f"🌟 Todos ({total_sph})")
        
        has_env = (self.matrix_mode in ("nodes", "cosmic_26"))
        has_not = (self.matrix_mode == "polar_not")
        has_trans = (self.matrix_mode == "cosmic_26")
        
        if hasattr(self, 'btn_filter_env'):
            self.btn_filter_env.setVisible(has_env)
        if hasattr(self, 'btn_filter_not'):
            self.btn_filter_not.setVisible(has_not)
        if hasattr(self, 'btn_filter_trans'):
            self.btn_filter_trans.setVisible(has_trans)

        # 4. Actualizar Tarjetas del Lateral Derecho
        for sph_name, (lbl_coord, lbl_spectrum, lbl_impact, lbl_fuzzy, card) in self.card_labels.items():
            if sph_name in spheres:
                s_data = spheres[sph_name]
                cluster_label = resolve_cluster_name(s_data['ring'])
                orig_label = resolve_celestial_origin(s_data['origen'])
                q_str = s_data.get('full_quantum_str', s_data['coord_str'])
                m_min = s_data.get('cusp_margin_minutes', 0.0)
                lbl_coord.setText(f"V{q_str} [`{s_data['bits']}`] (±{m_min:.0f}m) • {s_data.get('coherencia', s_data.get('don', ''))}")
                lbl_spectrum.setText(
                    f"🌑 Entropía (E): {s_data.get('entropia', s_data.get('sombra', ''))}  +  "
                    f"✨ Coherencia (C): {s_data.get('coherencia', s_data.get('don', ''))}  +  "
                    f"🌟 Resonancia (R): {s_data.get('resonancia', s_data.get('siddhi', ''))}"
                )
                if sph_name == "Atracción" and s_data.get("is_topocentric"):
                    p_delta = s_data.get("parallax_delta_deg", 0.0)
                    lbl_impact.setText(f"Clúster: {cluster_label} | Luna Topocéntrica (Δ {p_delta:+.2f}°) | {s_data['impacto']}")
                elif sph_name.startswith("NOT "):
                    twin = resolve_node_name(s_data.get("polar_twin", ""))
                    orig_k = s_data.get("original_key", "")
                    lbl_impact.setText(f"Antípoda Inversa NOT de [{twin} V{orig_k}] | {s_data['impacto']}")
                else:
                    lbl_impact.setText(f"Clúster: {cluster_label} | Origen: {orig_label} | {s_data['impacto']}")
                
                fuzzy = s_data.get("fuzzy", {})
                if fuzzy.get("active"):
                    lbl_fuzzy.setText(f"⚠️ Cúspide: {fuzzy.get('adjacent')} ({fuzzy.get('weight_adjacent', 0)*100:.0f}%)")
                    lbl_fuzzy.setVisible(True)
                else:
                    lbl_fuzzy.setVisible(False)

        # Aplicar filtro de vista activo
        self._filter_spheres_view(self.current_filter_sequence)

        # 5. Actualizar Diagnóstico de Fronteras Difusas General
        fuzzy_natal = sol_natal.get("fuzzy", {})
        if fuzzy_natal.get("active"):
            self.lbl_fuzzy_status.setText(
                f"⚠️ ATENCIÓN: Coordenada del Sol Natal en cúspide difusa (< 0.1° del borde).\n"
                f"{fuzzy_natal.get('nota')}\n"
                f"Respuesta física: Superposición cuántica ponderada de ambos operadores."
            )
            self.lbl_fuzzy_status.setStyleSheet("font-size: 11px; color: #fbbf24; background: #271e0c; padding: 8px; border-radius: 6px; border: 1px solid #f59e0b;")
        else:
            self.lbl_fuzzy_status.setText("✅ Coordenada estable: Límites bien cuantizados en el vórtice resonante.")
            self.lbl_fuzzy_status.setStyleSheet("font-size: 11px; color: #10b981; background: #0b1e16; padding: 8px; border-radius: 6px; border: 1px solid #059669;")

        # 6. Sincronizar Combo de Esferas en la Pestaña de Co-Creación IA
        curr_active = self.combo_active_sphere.currentText()
        self.combo_active_sphere.blockSignals(True)
        self.combo_active_sphere.clear()
        for s_k in spheres.keys():
            self.combo_active_sphere.addItem(s_k)
        if curr_active in spheres:
            self.combo_active_sphere.setCurrentText(curr_active)
        elif self.selected_sphere in spheres:
            self.combo_active_sphere.setCurrentText(self.selected_sphere)
        elif spheres:
            self.combo_active_sphere.setCurrentIndex(0)
        self.combo_active_sphere.blockSignals(False)

        # Sincronizar Capa Hardware de la pestaña de Co-Creación IA
        self._on_cocreation_sphere_changed(self.combo_active_sphere.currentText())

        # 7. Si el Modo Tránsitos está activo, refrescar el cálculo de interferencia en tiempo real
        if hasattr(self, 'transits_mode_active') and self.transits_mode_active:
            self._update_transits_and_interference()

    def _on_hypercube_vortex_clicked(self, key_num: int):
        """Sincroniza el clic izquierdo en la Matriz 8×8 con el inspector y la Partícula A."""
        self.spin_key_select.setValue(key_num)
        if hasattr(self, "spin_bridge_a"):
            self.spin_bridge_a.setValue(key_num)
        self.statusBar().showMessage(f"🔷 Hipercubo 8×8: Vórtice V{key_num} cargado en Inspector y Emisor K_A.")

    def _on_hypercube_bridge_b_clicked(self, key_num: int):
        """Sincroniza el clic derecho / Shift+clic en la Matriz 8×8 con la Partícula B del puente."""
        if hasattr(self, "spin_bridge_b"):
            self.spin_bridge_b.setValue(key_num)
        self.statusBar().showMessage(f"🔗 Hipercubo 8×8: Vórtice V{key_num} asignado a Receptor K_B en el Simulador de Puentes.")

    def _on_key_selected(self):
        key_num = self.spin_key_select.value()
        line_num = self.spin_line_select.value()
        
        data = CORE64_CATALOG.get(key_num, {})
        bits = data.get("bits", "000000")
        
        ent_name = data.get('entropia', data.get('sombra', ''))
        coh_name = data.get('coherencia', data.get('don', ''))
        res_name = data.get('resonancia', data.get('siddhi', ''))
        self.lbl_key_title.setText(f"VÓRTICE RESONANTE {key_num}: {ent_name.upper()} + {coh_name.upper()} + {res_name.upper()}")
        self.lbl_bits_display.setText(f"BITS: {' '.join(bits)}")
        
        trigrams = DiscreteParticleEngine.get_trigram_breakdown(bits)
        self.lbl_trigram_lower.setText(f"Trigrama Inferior (Bits 1,2,3): {trigrams['lower_desc']}\n• {trigrams['lower_role']}")
        self.lbl_trigram_upper.setText(f"Trigrama Superior (Bits 4,5,6): {trigrams['upper_desc']}\n• {trigrams['upper_role']}")
        
        pair_num = data.get("pair", 0)
        pair_bits = DiscreteParticleEngine.get_not_antipode(bits)
        pair_data = CORE64_CATALOG.get(pair_num, {})
        pair_coh = pair_data.get('coherencia', pair_data.get('don', ''))
        cluster_readable = resolve_cluster_name(data.get('ring', ''))
        self.lbl_pair_info.setText(f"Antípoda Inversa (Inversor Lógico NOT): Vórtice Resonante {pair_num} [{pair_bits}] - Coherencia: {pair_coh}")
        self.lbl_ring_info.setText(f"Clúster Bioquímico: {cluster_readable}")

        # Desglose de las 5 Propiedades de la Partícula
        line_info = LINE_PROPERTIES.get(line_num, {})
        prop_text = f"""PROPIEDADES DE LA PARTÍCULA K{key_num}.{line_num}:
1. GEOMETRÍA ESPECÍFICA: Topología {bits} ({trigrams['lower_desc'].split('-')[0].strip()} sobre {trigrams['upper_desc'].split('-')[0].strip()}).
2. ESPACIOS VACÍOS: Preservar ancho de banda atencional en la expresión de la Coherencia ({coh_name}).
3. ESPACIOS DE REPOSO: Cuencas de recuperación biológica vinculadas al {cluster_readable}.
4. PUERTOS DE CONEXIÓN (Línea .{line_num}): {line_info.get('nombre')} - {line_info.get('dinamica')}
5. AFINIDADES Y ANTIGUSTOS: Discernimiento somático no moral para evitar colapsar en la Entropía ({ent_name})."""
        self.txt_particle_properties.setText(prop_text)

        if hasattr(self, "hypercube_view"):
            b_val = self.spin_bridge_b.value() if hasattr(self, "spin_bridge_b") else None
            self.hypercube_view.set_selected_key(key_num, b_val)
            spheres = self.current_activation.get("spheres", {})
            natal_keys = {s_info.get("key", 0) for s_info in spheres.values() if s_info.get("key", 0) > 0}
            self.hypercube_view.set_natal_active_keys(natal_keys)

    def _update_bridge_simulator(self):
        ka = self.spin_bridge_a.value()
        kb = self.spin_bridge_b.value()
        kc = self.spin_bridge_c.value() if hasattr(self, "spin_bridge_c") else 0
        self.bridge_view.set_bridge_data(ka, kb, kc)
        if hasattr(self, "hypercube_view"):
            self.hypercube_view.set_selected_key(self.spin_key_select.value(), kb)

        info = self.bridge_view.bridge_info
        alg = DiscreteParticleEngine.boolean_algebra_ops(ka, kb, kc if kc > 0 else None)
        mut_str = ",".join(str(b) for b in alg["mutated_bit_positions"]) or "ninguno"
        triad_line = ""
        if "triad" in alg:
            tr = alg["triad"]
            triad_line = (
                f"\n• Tríada [K{ka}+K{kb}+K{kc}]: XOR_ABC=V{tr['XOR_ABC']['vortex_id']} [{tr['XOR_ABC']['bits']}] "
                f"| AND_ABC=V{tr['AND_ABC']['vortex_id']} [{tr['AND_ABC']['bits']}] | OR_ABC=V{tr['OR_ABC']['vortex_id']} [{tr['OR_ABC']['bits']}]"
            )
        txt = f"""DIAGNÓSTICO DE PUENTE OPERATIVO [K{ka} + K{kb}{' + K'+str(kc) if kc>0 else ''}]:
• Tipo de Acoplamiento: {info.get('coupling_type')} | DH={alg['hamming_distance']} (bits mutados: {mut_str})
• Álgebra 6-Bit: XOR=V{alg['XOR']['vortex_id']} [{alg['XOR']['bits']}] | AND=V{alg['AND']['vortex_id']} [{alg['AND']['bits']}] | OR=V{alg['OR']['vortex_id']} [{alg['OR']['bits']}]{triad_line}
• Dinámica de Flujo: {info.get('flow_dynamics')}
• Riesgo de Colapso: {info.get('collapse_risk')}
• Protocolo de Calibración: {info.get('calibration_remedy')}"""
        self.txt_bridge_report.setText(txt)

    def _on_state_vector_changed(self):
        e = self.slider_e.value() / 100.0
        c = self.slider_c.value() / 100.0
        r = self.slider_r.value() / 100.0
        
        self.lbl_e_val.setText(f"E (Entropía): {e:.2f} - Fricción somática y rumiación reactiva")
        self.lbl_c_val.setText(f"C (Coherencia): {c:.2f} - Capacidad estructurante de artefactos")
        self.lbl_r_val.setText(f"R (Resonancia): {r:.2f} - Reposo basal de mínima acción sin culpa")
        
        self.bio_gauge.set_state_values(e, c, r)
        tr_int = (getattr(self, "current_interference", None) or {}).get("weather_intensity", 0.0)
        nc_cnt = len(self.current_activation.get("native_closed_channels", [])) if hasattr(self, "current_activation") else 0
        coupled = CelestialMechanicsEngine.calculate_coupled_yield(e, c, r, transit_intensity=tr_int, native_channels_count=nc_cnt)
        self.lbl_presc_action.setText(f"RÉGIMEN: {coupled['regime']}\n\n{coupled['prescription']}")
        if hasattr(self, "lbl_coupled_yield"):
            self.lbl_coupled_yield.setText(
                f"η_base={coupled['base_yield']:.2f} | η_acoplado={coupled['effective_yield']:.2f} "
                f"(Φ_Δt={coupled['environmental_load']:.2f}, k_red={coupled['network_conductivity']:.2f})"
            )

    def _set_state_preset(self, e: float, c: float, r: float):
        self.slider_e.setValue(int(e * 100))
        self.slider_c.setValue(int(c * 100))
        self.slider_r.setValue(int(r * 100))

    def _on_cocreation_sphere_changed(self, sphere_name: str):
        self.selected_sphere = sphere_name
        spheres = self.current_activation.get("spheres", {})
        
        if sphere_name in spheres:
            s_data = spheres[sphere_name]
            k_num = s_data["key"]
            l_num = s_data["line"]
            bits = s_data["bits"]
            firmware_desc = s_data["firmware"]
            don_name = s_data["don"]
            sombra_name = s_data.get("sombra", "")
            siddhi_name = s_data.get("siddhi", "")
            pair_num = s_data.get("pair", 0)
        else:
            k_num = 31
            l_num = 1
            bits = "001110"
            data = CORE64_CATALOG.get(31, {})
            firmware_desc = data.get("firmware", "")
            don_name = data.get("don", "")
            sombra_name = data.get("sombra", "")
            siddhi_name = data.get("siddhi", "")
            pair_num = data.get("pair", 41)

        meta = SPHERES_METADATA.get(sphere_name, {"impacto": "Zona operativa en red."})
        pair_data = CORE64_CATALOG.get(pair_num, {})
        pair_bits = pair_data.get("bits", "000000")
        line_info = LINE_PROPERTIES.get(l_num, {})

        ent_name = s_data.get("entropia", s_data.get("sombra", "")) if sphere_name in spheres else data.get("entropia", data.get("sombra", ""))
        coh_name = s_data.get("coherencia", s_data.get("don", "")) if sphere_name in spheres else data.get("coherencia", data.get("don", ""))
        res_name = s_data.get("resonancia", s_data.get("siddhi", "")) if sphere_name in spheres else data.get("resonancia", data.get("siddhi", ""))

        pair_ent = pair_data.get("entropia", pair_data.get("sombra", ""))
        pair_coh = pair_data.get("coherencia", pair_data.get("don", ""))
        pair_res = pair_data.get("resonancia", pair_data.get("siddhi", ""))

        self.lbl_hw_key_badge.setText(f"Nodo: {sphere_name} | Vórtice Resonante: {k_num}.{l_num} (`{bits}`)")
        self.lbl_hw_impact.setText(f"Área de impacto: {meta.get('impacto', '')}")
        self.lbl_hw_line_interface.setText(f"🔌 Puerto de Interfaz: Línea .{l_num} ({line_info.get('nombre', 'Interfaz')}) • {line_info.get('auditoria', '')}")
        self.lbl_hw_not_pair.setText(f"⚖️ Antípoda Inversa (NOT): Vórtice Resonante {pair_num} [`{pair_bits}`] • Entropía: {pair_ent} + Coherencia: {pair_coh} + Resonancia: {pair_res}")

        self.lbl_fw_name.setText(f"Operador de Síntesis: Coherencia de {coh_name} ({ent_name} + {coh_name} + {res_name})")
        self.lbl_fw_function.setText(f"Función Orquestadora: {firmware_desc}")
        self.lbl_fw_not_audit.setText(f"🔍 Auditoría de Contrapeso NOT: Verifica si la Entropía de '{pair_ent}' (K{pair_num}) sabotea o distorsiona la Coherencia de '{coh_name}' (K{k_num}).")

    def _build_telemetry_payload_dict(self) -> Dict[str, Any]:
        """Construye el payload JSON holográfico v4.0 para IA e Inspector en Vivo."""
        sph_name = self.combo_active_sphere.currentText()
        spheres = self.current_activation.get("spheres", {})
        s_data = spheres.get(sph_name, {})
        coord = s_data.get("coord_str", "31.1")
        don_seed = s_data.get("don", "Liderazgo")
        k_num = s_data.get("key", 31)
        l_num = s_data.get("line", 1)
        pair_num = s_data.get("pair", 41)
        pair_data = CORE64_CATALOG.get(pair_num, {})
        line_info = LINE_PROPERTIES.get(l_num, {})

        escena = self.txt_runtime_scene.toPlainText().strip() or "Tensión laboral en el cierre de ciclo y coordinación de equipo."
        don_pers = self.txt_runtime_gift.toPlainText().strip() or "Operar desde la escucha activa y la toma de decisiones basada en hechos sin reactividad."
        e_v, c_v, r_v = round(self.slider_e.value() / 100.0, 2), round(self.slider_c.value() / 100.0, 2), round(self.slider_r.value() / 100.0, 2)

        if c_v >= 0.6 and r_v >= 0.6 and e_v <= 0.45:
            opt_mode = "Láser colimado (Espíritu + Algoritmo integrados)"
        elif r_v > c_v + 0.25:
            opt_mode = "Luz sin lente (riesgo de disociación / bypass)"
        elif c_v > r_v + 0.25:
            opt_mode = "Reloj sin pulso (rigidez operativa)"
        else:
            opt_mode = "Ajuste transicional"

        scope = self.combo_telemetry_scope.currentText() if hasattr(self, "combo_telemetry_scope") else "Nodo Individual"

        # Memoria longitudinal (últimas 3 sesiones del Diario)
        recent_mem = []
        j_path = os.path.join(os.getcwd(), "diario_evolucion_hexa_matrix.json")
        if os.path.exists(j_path):
            try:
                with open(j_path, "r", encoding="utf-8") as f:
                    all_e = json.load(f)
                if isinstance(all_e, list):
                    for it in all_e[-3:]:
                        recent_mem.append({
                            "fecha": it.get("fecha_local", ""),
                            "nodo": it.get("nodo", ""),
                            "Y": it.get("vector_estado", {}).get("rendimiento", 0.0),
                            "exit_gate": it.get("accion_exit_gate", ""),
                            "completed": it.get("completed", False),
                        })
            except Exception:
                pass

        payload: Dict[str, Any] = {
            "protocolo_version": "HEXA-MATRIX v4.0",
            "alcance": scope,
            "fecha_utc": self.current_utc.strftime("%Y-%m-%d %H:%M:%S UTC"),
            "vector_estado": {"E_entropia": e_v, "C_coherencia": c_v, "R_resonancia": r_v, "regimen_optico": opt_mode},
            "nodos_activos": [{
                "nodo_id": sph_name,
                "esfera_id": sph_name,
                "coordenada": coord,
                "subestructura_cuantica": s_data.get("full_quantum_str", coord),
                "coherencia_semilla": don_seed,
                "don_semilla": don_seed,
                "contexto_situacion": escena,
                "coherencia_personalizada": don_pers,
                "don_personalizado": don_pers,
            }],
            "canales_natales_cerrados": self.current_activation.get("native_closed_channels", []),
            "auditoria_interfaz_linea": {
                "linea": l_num,
                "nombre": line_info.get("nombre", ""),
                "dinamica": line_info.get("dinamica", ""),
                "directiva_auditoria": line_info.get("auditoria", ""),
            },
            "auditoria_antipoda_inversa_not": {
                "cavidad_primaria": k_num,
                "cavidad_antipoda_not": pair_num,
                "bits_not": pair_data.get("bits", ""),
                "entropia_not": pair_data.get("entropia", ""),
                "coherencia_not": pair_data.get("coherencia", ""),
                "resonancia_not": pair_data.get("resonancia", ""),
            },
            "memoria_diario_reciente": recent_mem,
        }
        if "Matriz Completa" in scope:
            payload["resumen_26_nodos"] = {k: f"V{v.get('coord_str','')} ({v.get('coherencia','')})" for k, v in spheres.items()}
        if getattr(self, 'transits_mode_active', False) and getattr(self, 'current_interference', None):
            payload["clima_transitos_tiempo_real_delta_t"] = {
                "resumen": self.current_interference.get("weather_summary", ""),
                "intensidad": self.current_interference.get("weather_intensity", 0.0),
                "igniciones_directas": self.current_interference.get("direct_ignitions", []),
                "circuitos_cerrados_en_vivo": self.current_interference.get("live_activated_channels", []),
                "tensiones_antipodas_not": self.current_interference.get("transit_antipodes", []),
            }
        return payload

    def _run_ai_telemetry(self):
        """Prepara el payload JSON holográfico v4.0 y lanza Ollama / Fallback determinista."""
        payload = self._build_telemetry_payload_dict()
        self._ai_streaming_started = False
        self.txt_ai_output.setText("⏳ Conectando con el motor de telemetría de IA (Ollama)... Analizando coherencia v4.0, subestructura V.L.C.T.B y par NOT...")

        model_name = self.combo_llm.currentText()
        if hasattr(self, 'txt_system_directives'):
            self.active_system_prompt = self.txt_system_directives.toPlainText()
        self.active_worker = OllamaTelemetryWorker(
            model_name,
            json.dumps(payload, indent=2, ensure_ascii=False),
            system_prompt=self.active_system_prompt
        )
        self.active_worker.chunk_received.connect(self._on_telemetry_chunk)
        self.active_worker.finished_success.connect(self._on_telemetry_finished)
        self.active_worker.failed_error.connect(self._on_telemetry_failed)
        self.active_worker.start()

    def _on_telemetry_chunk(self, chunk: str):
        if not getattr(self, "_ai_streaming_started", False):
            self.txt_ai_output.clear()
            self._ai_streaming_started = True
        cursor = self.txt_ai_output.textCursor()
        cursor.movePosition(QTextCursor.End)
        cursor.insertText(chunk)
        self.txt_ai_output.setTextCursor(cursor)

    def _on_telemetry_finished(self, full_text: str):
        """Muestra el resultado devuelto por la IA y auto-extrae [EXIT_GATE_60M] si existe."""
        self.txt_ai_output.setPlainText(full_text)
        m_gate = re.search(r"\[EXIT_GATE_60M\]\s*:\s*(.+)", full_text)
        if m_gate and hasattr(self, "txt_action_60m") and not self.txt_action_60m.text().strip():
            self.txt_action_60m.setText(m_gate.group(1).strip())
        self.statusBar().showMessage("✅ Telemetría de Fase v4.0 completada • Exit-Gate listo")

    def _on_telemetry_failed(self, err_msg: str):
        """Muestra un mensaje de error y notifica en la barra de estado."""
        self.txt_ai_output.setPlainText(f"⚠️ Error al procesar telemetría con Ollama:\n{err_msg}")
        self.statusBar().showMessage(f"❌ Error en telemetría de IA: {err_msg}")

    def _save_to_evolution_journal(self):
        """Guarda la sesión de telemetría actual en el archivo local de Diario de Evolución."""
        ai_text = self.txt_ai_output.toPlainText().strip()
        if not ai_text or "⏳ Conectando" in ai_text:
            QMessageBox.warning(self, "Telemetría Vacía", "Primero ejecuta la telemetría con la IA para generar el informe antes de guardarlo en tu diario.")
            return

        sph_name = self.combo_active_sphere.currentText()
        spheres = self.current_activation.get("spheres", {})
        s_data = spheres.get(sph_name, {})
        coord = s_data.get("coord_str", "31.1")
        k_num = s_data.get("key", 31)
        l_num = s_data.get("line", 1)
        pair_num = s_data.get("pair", 41)
        pair_data = CORE64_CATALOG.get(pair_num, {})
        line_info = LINE_PROPERTIES.get(l_num, {})

        dt_local_str = self.current_local_dt.strftime("%Y-%m-%d %H:%M:%S")
        dt_utc_str = self.current_utc.strftime("%Y-%m-%d %H:%M:%S UTC")
        
        escena = self.txt_runtime_scene.toPlainText().strip() or "No especificada"
        don_pers = self.txt_runtime_gift.toPlainText().strip() or "No especificado"
        accion_60m = self.txt_action_60m.text().strip() or "Pendiente de definición somática"
        
        e_val = self.slider_e.value() / 100.0
        c_val = self.slider_c.value() / 100.0
        r_val = self.slider_r.value() / 100.0
        bio_yield, regimen, _ = CelestialMechanicsEngine.calculate_biological_yield(e_val, c_val, r_val)

        pair_ent = pair_data.get("entropia", pair_data.get("sombra", ""))
        pair_coh = pair_data.get("coherencia", pair_data.get("don", ""))
        pair_res = pair_data.get("resonancia", pair_data.get("siddhi", ""))

        journal_md_entry = f"""
# 📓 REGISTRO DE TELEMETRÍA • {dt_local_str} (Offset {self.utc_offset_hours:+.1f}h)
- **Fecha UTC:** {dt_utc_str}
- **Nodo Analizado:** {sph_name} (Vórtice V{coord} • Bits `{s_data.get('bits', '')}`)
- **Antípoda Inversa NOT:** Vórtice Resonante {pair_num} [`{pair_data.get('bits', '')}`] • Entropía: {pair_ent} + Coherencia: {pair_coh} + Resonancia: {pair_res}
- **Interfaz de Línea:** Línea .{l_num} ({line_info.get('nombre', '')}) • {line_info.get('auditoria', '')}
- **Vector de Estado S:** [E: {e_val:.2f}, C: {c_val:.2f}, R: {r_val:.2f}] | **Rendimiento Biofísico:** {bio_yield:.2f} ({regimen})

### 🎬 Escena Humana (Input A)
> {escena}

### ✨ Coherencia Operativa Co-Creada (Input B)
> {don_pers}

### 🧠 Informe de Telemetría y Mapa de Situación (IA)
{ai_text}

### ⛔ Compromiso Exit-Gate (60 Minutos)
> **Acción Inmediata:** {accion_60m}

{"="*80}
"""
        journal_path = os.path.join(os.getcwd(), "diario_evolucion_hexa_matrix.md")
        try:
            with open(journal_path, "a", encoding="utf-8") as f:
                f.write(journal_md_entry)
        except Exception as e:
            QMessageBox.critical(self, "Error al Guardar", f"No se pudo escribir en el diario: {str(e)}")
            return

        # También guardar en JSON estructurado para trazabilidad
        json_path = os.path.join(os.getcwd(), "diario_evolucion_hexa_matrix.json")
        try:
            entries = []
            if os.path.exists(json_path):
                with open(json_path, "r", encoding="utf-8") as f:
                    entries = json.load(f)
            entries.append({
                "timestamp": datetime.now().isoformat(),
                "fecha_local": dt_local_str,
                "fecha_utc": dt_utc_str,
                "nodo": sph_name,
                "esfera": sph_name,
                "coordenada": coord,
                "cavidad": k_num,
                "clave": k_num,
                "linea": l_num,
                "par_not": pair_num,
                "vector_estado": {"E": e_val, "C": c_val, "R": r_val, "rendimiento": bio_yield, "regimen": regimen},
                "escena": escena,
                "coherencia_personalizada": don_pers,
                "don_personalizado": don_pers,
                "informe_ia": ai_text,
                "accion_exit_gate": accion_60m
            })
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(entries, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

        self.statusBar().showMessage(f"✅ Telemetría archivada en {os.path.basename(journal_path)}")
        QMessageBox.information(
            self,
            "Diario de Evolución Actualizado",
            f"✅ Sesión guardada con éxito en tu Diario de Evolución:\n\n{journal_path}\n\n"
            f"Acción comprometida: «{accion_60m}»"
        )

    def _open_evolution_journal_dialog(self):
        """Abre un visor modal completo para explorar, copiar y exportar la bitácora del diario."""
        journal_path = os.path.join(os.getcwd(), "diario_evolucion_hexa_matrix.md")

        content = ""
        if os.path.exists(journal_path):
            try:
                with open(journal_path, "r", encoding="utf-8") as f:
                    content = f.read()
            except Exception as e:
                content = f"Error al leer el diario: {str(e)}"
        else:
            content = "# 📓 DIARIO DE EVOLUCIÓN Y BITÁCORA DE TELEMETRÍA HEXA-MATRIX\nAún no se han guardado registros de telemetría. Realiza una co-creación y presiona 'Guardar en Diario de Evolución'."

        dialog = QDialog(self)
        dialog.setWindowTitle("📓 Diario de Evolución y Bitácora de Telemetría Humano-IA")
        dialog.resize(850, 600)
        d_layout = QVBoxLayout(dialog)

        top_info = QLabel("📖 Historial cronológico de Mapas de Situación, auditorías de línea, contrapesos NOT y compromisos Exit-Gate:")
        top_info.setStyleSheet("font-size: 11px; color: #38bdf8;")
        d_layout.addWidget(top_info)

        txt_journal = QTextEdit()
        txt_journal.setReadOnly(True)
        txt_journal.setStyleSheet("font-family: Consolas, monospace; font-size: 11px; background: #080d17; color: #f8fafc;")
        txt_journal.setText(content)
        d_layout.addWidget(txt_journal)

        btn_row = QHBoxLayout()
        btn_copy_all = QPushButton("📋 Copiar Todo al Portapapeles")
        def copy_all():
            QApplication.clipboard().setText(content)
            QMessageBox.information(dialog, "Copiado", "Bitácora completa copiada al portapapeles.")
        btn_copy_all.clicked.connect(copy_all)
        btn_row.addWidget(btn_copy_all)

        btn_export_as = QPushButton("📥 Exportar a Otro Archivo...")
        def export_file():
            save_path, _ = QFileDialog.getSaveFileName(dialog, "Guardar Copia de Bitácora", "diario_evolucion_copia.md", "Markdown (*.md);;Texto (*.txt)")
            if save_path:
                with open(save_path, "w", encoding="utf-8") as f_out:
                    f_out.write(content)
                QMessageBox.information(dialog, "Exportado", f"Archivo exportado con éxito a:\n{save_path}")
        btn_export_as.clicked.connect(export_file)
        btn_row.addWidget(btn_export_as)

        btn_close = QPushButton("Cerrar")
        btn_close.clicked.connect(dialog.accept)
        btn_row.addWidget(btn_close)

        d_layout.addLayout(btn_row)
        dialog.exec()

    def _copy_ai_output(self):
        text = self.txt_ai_output.toPlainText().strip()
        if text:
            QApplication.clipboard().setText(text)
            self.statusBar().showMessage("📋 Telemetría de IA copiada al portapapeles")
        else:
            QMessageBox.information(self, "Sin contenido", "No hay telemetría generada para copiar.")

    def _exit_gate_sovereign_close(self):
        action_text = self.txt_action_60m.text().strip()
        if not action_text:
            QMessageBox.warning(self, "Exit-Gate Incompleto", "Por directiva soberana, debes definir la acción física concreta que ejecutarás en los próximos 60 minutos antes de cerrar la sesión.")
            return

        msg = (
            f"✅ SESIÓN CERRADA CON ÉXITO\n\n"
            f"Tu acción comprometida: «{action_text}»\n\n"
            f"La autoridad operativa te ha sido devuelta. Desconecta de la pantalla y preserva tu ancho de banda bio-cognitivo en el mundo físico."
        )
        QMessageBox.information(self, "Salida Soberana Exit-Gate", msg)
        self.txt_action_60m.clear()
        self.txt_runtime_scene.clear()
        self.txt_runtime_gift.clear()

    def _recalculate_embeddings(self):
        """
        Lanza el cálculo de embeddings en segundo plano mediante EmbeddingWorker,
        manteniendo la interfaz 100% interactiva y con fluidez en tiempo real.
        """
        user_text = f"{self.txt_runtime_scene.toPlainText()} {self.txt_runtime_gift.toPlainText()}".strip()
        if not user_text:
            user_text = "Búsqueda de claridad, propósito y resolución práctica sin rumiación."

        embed_model = self.combo_embed.currentText()
        self.statusBar().showMessage(f"📡 Sincronizando embeddings semánticos con {embed_model}...")

        self.embed_worker = EmbeddingWorker(user_text, embed_model)
        self.embed_worker.progress_step.connect(self._on_embeddings_progress)
        self.embed_worker.mode_detected.connect(self._on_embeddings_mode_detected)
        self.embed_worker.finished_success.connect(self._on_embeddings_finished)
        self.embed_worker.failed_error.connect(lambda err: self.statusBar().showMessage(f"⚠️ Error embeddings: {err}"))
        self.embed_worker.start()

    def _on_embeddings_mode_detected(self, mode: str):
        if hasattr(self, "lbl_embed_info"):
            if mode == "ollama":
                self.lbl_embed_info.setText("🟢 Modo Vectorial Activo (Ollama Embeddings)")
                self.lbl_embed_info.setStyleSheet("font-size: 11px; color: #4ade80; font-weight: bold;")
            else:
                self.lbl_embed_info.setText("🟡 Modo Léxico Determinista N-Gram (Offline)")
                self.lbl_embed_info.setStyleSheet("font-size: 11px; color: #fbbf24; font-weight: bold;")

    def _on_embeddings_progress(self, current: int, total: int):
        self.statusBar().showMessage(f"📡 Sincronizando embeddings con Ollama ({current}/{total})...")

    def _on_embeddings_finished(self, user_2d, key_projections, similarity_results):
        self.radar_view.update_embeddings_projection(user_2d, key_projections)

        # Actualizar tabla de resonancia con top 12 claves más afines
        similarity_results.sort(key=lambda x: x[3], reverse=True)
        self.table_semantic.setRowCount(min(12, len(similarity_results)))

        natal_keys = {s.get("key", 0) for s in self.current_activation.get("spheres", {}).values()} if hasattr(self, "current_activation") else set()
        for r_idx, (kn, don_name, ring_name, sim_val) in enumerate(similarity_results[:12]):
            c_name = resolve_cluster_name(ring_name)
            v_lbl = f"🟢 V{kn}" if kn in natal_keys else f"V{kn}"
            self.table_semantic.setItem(r_idx, 0, QTableWidgetItem(v_lbl))
            self.table_semantic.setItem(r_idx, 1, QTableWidgetItem(don_name))
            self.table_semantic.setItem(r_idx, 2, QTableWidgetItem(c_name))

            item_sim = QTableWidgetItem(f"{sim_val * 100.0:.1f}%")
            if sim_val > 0.70:
                item_sim.setForeground(QColor(0, 255, 179))
            else:
                item_sim.setForeground(QColor(255, 200, 50))
            self.table_semantic.setItem(r_idx, 3, item_sim)

        self.table_semantic.viewport().update()
        self.statusBar().showMessage("✅ Radar de Embeddings Sincronizado Exitosamente")



# ══════════════════════════════════════════════════════════════════════════════
# PUNTO DE ENTRADA PRINCIPAL
# ══════════════════════════════════════════════════════════════════════════════



def main():
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("HexaMatrix.Core64.Engine.4.0")
        except Exception:
            pass

    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    # Icono oficial matemático de la aplicación (barra de tareas y título de ventana)
    _base_dir = os.path.dirname(os.path.abspath(__file__))
    _icon_ico = os.path.join(_base_dir, "assets", "hexamatrix_logo.ico")
    _icon_png = os.path.join(_base_dir, "assets", "hexamatrix_logo.png")
    _icon_path = _icon_ico if os.path.exists(_icon_ico) else _icon_png
    app_icon = QIcon(_icon_path) if os.path.exists(_icon_path) else QIcon()
    if not app_icon.isNull():
        app.setWindowIcon(app_icon)

    # Fuentes tipográficas del sistema con fallback estético
    font = QFont("Segoe UI", 10)
    app.setFont(font)

    window = HexaMatrixInteractiveApp()
    if not app_icon.isNull():
        window.setWindowIcon(app_icon)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

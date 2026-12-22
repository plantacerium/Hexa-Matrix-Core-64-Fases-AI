#!/usr/bin/env python3
"""
Generador del Emblema Matemático Oficial de HEXA-MATRIX Core-64.

Elementos geométricos derivados directamente de la física del motor:
  • Anillo cuantizado de 64 sectores eclípticos (Δ = 360° / 64 = 5.625°)
    con marca dorada del ancla eclíptica θ₀ = 302.0° (Vórtice 41).
  • Arco Solar Pre-natal de Kepler (88°) entre el Sol Natal (cian)
    y el Sol Pre-natal (-88°, dorado).
  • Proyección Petrie del Hipercubo Booleano 6D (Q₆, 2⁶ = 64 vértices):
    dodecágono concéntrico, hexágono interior y 3 cuerdas diametrales
    antípodas NOT (distancia de Hamming D_H = 6).
  • Núcleo de Fase [E, C, R]: 3 arcos concéntricos (Entropía #f43f5e,
    Coherencia #00f0ff, Resonancia #4ade80) con monograma central "64".

Salidas:
  • assets/hexamatrix_logo.svg  (vectorial escalable)
  • assets/hexamatrix_logo.png  (512×512 RGBA anti-aliased)
  • assets/hexamatrix_logo.ico  (multi-resolución: 16..256 px)
"""

from __future__ import annotations

import math
import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PIL import Image
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import (
    QColor,
    QFont,
    QGuiApplication,
    QImage,
    QLinearGradient,
    QPainter,
    QPainterPath,
    QPen,
    QPolygonF,
    QRadialGradient,
)

ROOT = Path(__file__).resolve().parent
ASSETS_DIR = ROOT / "assets"

# Parámetros matemáticos del emblema (espacio de coordenadas 0..1024, centro 512,512)
SIZE = 1024
CX = 512.0
CY = 512.0
R_BG = 492.0
R_RING_OUT = 456.0
R_RING_IN = 408.0
R_KEPLER = 368.0
R_PETRIE = 312.0
R_HEX = 196.0
R_PHASE_E = 152.0
R_PHASE_C = 128.0
R_PHASE_R = 104.0
THETA_0_DEG = 302.0  # Ancla eclíptica Vórtice 41
KEPLER_ARC_DEG = 88.0


def _polar(r: float, angle_deg: float) -> tuple[float, float]:
    """Convierte coordenadas polares (0° arriba, sentido horario) a cartesianas."""
    rad = math.radians(angle_deg - 90.0)
    return CX + r * math.cos(rad), CY + r * math.sin(rad)


def _svg_arc_path(r: float, start_deg: float, span_deg: float) -> str:
    """Construye un path SVG de arco circular en sentido horario desde start_deg."""
    x1, y1 = _polar(r, start_deg)
    x2, y2 = _polar(r, start_deg + span_deg)
    large = 1 if abs(span_deg) > 180.0 else 0
    sweep = 1 if span_deg >= 0 else 0
    return f"M {x1:.2f} {y1:.2f} A {r:.2f} {r:.2f} 0 {large} {sweep} {x2:.2f} {y2:.2f}"


def generate_svg(out_path: Path) -> None:
    """Emite assets/hexamatrix_logo.svg como SVG vectorial limpio y autónomo."""
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" width="512" height="512">',
        "  <defs>",
        '    <radialGradient id="bgGrad" cx="50%" cy="46%" r="54%">',
        '      <stop offset="0%" stop-color="#0f2547"/>',
        '      <stop offset="62%" stop-color="#081225"/>',
        '      <stop offset="100%" stop-color="#050a14"/>',
        "    </radialGradient>",
        '    <radialGradient id="coreGlow" cx="50%" cy="50%" r="50%">',
        '      <stop offset="0%" stop-color="#00f0ff" stop-opacity="0.28"/>',
        '      <stop offset="55%" stop-color="#00f0ff" stop-opacity="0.06"/>',
        '      <stop offset="100%" stop-color="#00f0ff" stop-opacity="0"/>',
        "    </radialGradient>",
        '    <linearGradient id="keplerGrad" x1="0%" y1="0%" x2="100%" y2="100%">',
        '      <stop offset="0%" stop-color="#00f0ff"/>',
        '      <stop offset="45%" stop-color="#fbbf24"/>',
        '      <stop offset="100%" stop-color="#f59e0b"/>',
        "    </linearGradient>",
        '    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">',
        '      <stop offset="0%" stop-color="#00f0ff"/>',
        '      <stop offset="50%" stop-color="#38bdf8"/>',
        '      <stop offset="100%" stop-color="#a855f7"/>',
        "    </linearGradient>",
        "  </defs>",
        # Fondo circular
        f'  <circle cx="{CX:.0f}" cy="{CY:.0f}" r="{R_BG:.0f}" fill="url(#bgGrad)" stroke="url(#borderGrad)" stroke-width="10"/>',
        f'  <circle cx="{CX:.0f}" cy="{CY:.0f}" r="{R_BG - 16:.0f}" fill="none" stroke="#1e3a5f" stroke-width="2" stroke-opacity="0.8"/>',
        f'  <circle cx="{CX:.0f}" cy="{CY:.0f}" r="{R_PETRIE:.0f}" fill="url(#coreGlow)"/>',
        # Anillos límite del sector cuantizado de 64 fases
        f'  <circle cx="{CX:.0f}" cy="{CY:.0f}" r="{R_RING_OUT:.0f}" fill="none" stroke="#00f0ff" stroke-width="2.5" stroke-opacity="0.45"/>',
        f'  <circle cx="{CX:.0f}" cy="{CY:.0f}" r="{R_RING_IN:.0f}" fill="none" stroke="#00f0ff" stroke-width="2" stroke-opacity="0.35"/>',
    ]

    # 64 sectores eclípticos (Δ = 5.625°)
    parts.append('  <g id="quantized-64-ring">')
    for i in range(64):
        ang = i * 5.625
        is_anchor = i == 0  # Vórtice 41 / θ₀ = 302.0° (representado en posición cardinal superior)
        is_major = i % 8 == 0
        is_mid = i % 4 == 0
        r1 = R_RING_IN - (10 if is_major else 0)
        r2 = R_RING_OUT + (10 if is_anchor else (5 if is_major else 0))
        x1, y1 = _polar(r1, ang)
        x2, y2 = _polar(r2, ang)
        if is_anchor:
            color, width, opacity = "#fbbf24", 6.5, 1.0
        elif is_major:
            color, width, opacity = "#00f0ff", 3.5, 0.92
        elif is_mid:
            color, width, opacity = "#38bdf8", 2.2, 0.65
        else:
            color, width, opacity = "#38bdf8", 1.2, 0.35
        parts.append(
            f'    <line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke="{color}" stroke-width="{width}" stroke-opacity="{opacity}" stroke-linecap="round"/>'
        )
    # Marca triangular dorada del ancla θ₀ = 302.0° (V41)
    ax, ay = _polar(R_RING_OUT + 18, 0.0)
    parts.append(
        f'    <polygon points="{ax:.1f},{ay + 14:.1f} {ax - 11:.1f},{ay - 6:.1f} {ax + 11:.1f},{ay - 6:.1f}" '
        f'fill="#fbbf24" opacity="0.95"/>'
    )
    parts.append("  </g>")

    # Proyección Petrie del Hipercubo Booleano 6D (Q6): dodecágono + hexágono interior + 3 antípodas NOT
    petrie_pts = [_polar(R_PETRIE, i * 30.0) for i in range(12)]
    hex_pts = [_polar(R_HEX, i * 60.0) for i in range(6)]
    parts.append('  <g id="q6-petrie-projection">')
    # Dodecágono exterior
    d_str = " ".join(f"{x:.2f},{y:.2f}" for x, y in petrie_pts)
    parts.append(f'    <polygon points="{d_str}" fill="none" stroke="#38bdf8" stroke-width="2.5" stroke-opacity="0.55"/>')
    # Aristas cruzadas del Q6 (conectando vértices separados por paso 2, 3 y 5 en proyección Petrie)
    for i in range(12):
        x1, y1 = petrie_pts[i]
        x2, y2 = petrie_pts[(i + 5) % 12]
        parts.append(
            f'    <line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke="#0ea5e9" stroke-width="1.3" stroke-opacity="0.28"/>'
        )
    # 6 radios desde Petrie pares hacia el hexágono interior
    for i in range(6):
        px, py = petrie_pts[i * 2]
        hx, hy = hex_pts[i]
        parts.append(
            f'    <line x1="{px:.2f}" y1="{py:.2f}" x2="{hx:.2f}" y2="{hy:.2f}" '
            f'stroke="#00f0ff" stroke-width="2" stroke-opacity="0.48"/>'
        )
    # 3 cuerdas diametrales antípodas NOT (DH = 6)
    chord_styles = [("#ec4899", 0.78), ("#00f0ff", 0.65), ("#a855f7", 0.65)]
    for i in range(3):
        x1, y1 = petrie_pts[i * 2 + 1]
        x2, y2 = petrie_pts[(i * 2 + 7) % 12]
        col, op = chord_styles[i]
        parts.append(
            f'    <line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke="{col}" stroke-width="2.6" stroke-dasharray="10,7" stroke-opacity="{op}"/>'
        )
    # Hexágono interior
    h_str = " ".join(f"{x:.2f},{y:.2f}" for x, y in hex_pts)
    parts.append(
        f'    <polygon points="{h_str}" fill="#071326" fill-opacity="0.86" '
        f'stroke="#00f0ff" stroke-width="4"/>'
    )
    # Vértices luminosos del dodecágono Q6
    for i, (vx, vy) in enumerate(petrie_pts):
        col = "#00f0ff" if i % 2 == 0 else "#ec4899"
        r_dot = 7.5 if i % 2 == 0 else 5.5
        parts.append(f'    <circle cx="{vx:.2f}" cy="{vy:.2f}" r="{r_dot}" fill="{col}"/>')
    parts.append("  </g>")

    # Arco Solar Pre-natal de Kepler (88°)
    kepler_start = 18.0
    kepler_end = kepler_start + KEPLER_ARC_DEG
    sx, sy = _polar(R_KEPLER, kepler_start)
    px, py = _polar(R_KEPLER, kepler_end)
    parts.append('  <g id="kepler-88-arc">')
    parts.append(
        f'    <path d="{_svg_arc_path(R_KEPLER, kepler_start, KEPLER_ARC_DEG)}" '
        f'fill="none" stroke="url(#keplerGrad)" stroke-width="11" stroke-linecap="round"/>'
    )
    parts.append(
        f'    <path d="{_svg_arc_path(R_KEPLER, kepler_start, KEPLER_ARC_DEG)}" '
        f'fill="none" stroke="#fef08a" stroke-width="3" stroke-opacity="0.8" stroke-linecap="round"/>'
    )
    # Nodo Sol Natal (cian) y Nodo Sol Pre-natal -88° (dorado)
    parts.append(f'    <circle cx="{sx:.2f}" cy="{sy:.2f}" r="18" fill="#00f0ff" fill-opacity="0.25"/>')
    parts.append(f'    <circle cx="{sx:.2f}" cy="{sy:.2f}" r="10.5" fill="#00f0ff" stroke="#e0f2fe" stroke-width="3"/>')
    parts.append(f'    <circle cx="{px:.2f}" cy="{py:.2f}" r="18" fill="#fbbf24" fill-opacity="0.28"/>')
    parts.append(f'    <circle cx="{px:.2f}" cy="{py:.2f}" r="10.5" fill="#fbbf24" stroke="#fef3c7" stroke-width="3"/>')
    parts.append("  </g>")

    # Núcleo de Fase [E, C, R]
    parts.append('  <g id="ecr-phase-core">')
    parts.append(
        f'    <path d="{_svg_arc_path(R_PHASE_E, 210.0, 108.0)}" fill="none" stroke="#f43f5e" stroke-width="8" stroke-linecap="round" stroke-opacity="0.9"/>'
    )
    parts.append(
        f'    <path d="{_svg_arc_path(R_PHASE_C, 330.0, 108.0)}" fill="none" stroke="#00f0ff" stroke-width="8" stroke-linecap="round" stroke-opacity="0.95"/>'
    )
    parts.append(
        f'    <path d="{_svg_arc_path(R_PHASE_R, 90.0, 108.0)}" fill="none" stroke="#4ade80" stroke-width="8" stroke-linecap="round" stroke-opacity="0.95"/>'
    )
    # Núcleo central brillante con monograma "64" geométrico (sin dependencia de fuentes)
    parts.append(f'    <circle cx="{CX:.0f}" cy="{CY:.0f}" r="76" fill="#050b18" stroke="#00f0ff" stroke-width="3" stroke-opacity="0.85"/>')
    parts.append('    <g fill="none" stroke="#e0f2fe" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">')
    # Dígito "6" (x: 465..501, y: 478..546)
    parts.append('      <path d="M 499 484 C 493 477 475 477 469 488 C 464 498 464 522 467 533 C 470 544 484 548 494 542 C 503 536 504 520 495 513 C 487 507 471 509 466 518"/>')
    # Dígito "4" (x: 521..561, y: 478..546)
    parts.append('      <path d="M 549 545 L 549 480 L 520 526 L 560 526"/>')
    parts.append('    </g>')
    parts.append("  </g>")

    parts.append("</svg>\n")
    out_path.write_text("\n".join(parts), encoding="utf-8")


def _draw_arc_qt(painter: QPainter, r: float, start_deg: float, span_deg: float) -> None:
    """Dibuja un arco circular en QPainter (0° arriba, sentido horario)."""
    rect = QRectF(CX - r, CY - r, r * 2.0, r * 2.0)
    # Qt usa 1/16°, 0° a las 3 en punto y sentido antihorario
    qt_start = (90.0 - start_deg) * 16.0
    qt_span = -span_deg * 16.0
    painter.drawArc(rect, int(round(qt_start)), int(round(qt_span)))


def generate_png_and_ico(png_path: Path, ico_path: Path) -> None:
    """Renderiza el emblema a 1024×1024 con QPainter y genera PNG 512×512 + ICO multi-resolución."""
    _app = QGuiApplication.instance() or QGuiApplication([])  # noqa: F841

    img = QImage(SIZE, SIZE, QImage.Format_ARGB32_Premultiplied)
    img.fill(Qt.transparent)

    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing, True)
    p.setRenderHint(QPainter.TextAntialiasing, True)

    # Fondo circular con gradiente radial
    bg_grad = QRadialGradient(QPointF(CX, CY - 40.0), R_BG * 1.08)
    bg_grad.setColorAt(0.0, QColor("#0f2547"))
    bg_grad.setColorAt(0.62, QColor("#081225"))
    bg_grad.setColorAt(1.0, QColor("#050a14"))

    border_grad = QLinearGradient(QPointF(0, 0), QPointF(SIZE, SIZE))
    border_grad.setColorAt(0.0, QColor("#00f0ff"))
    border_grad.setColorAt(0.5, QColor("#38bdf8"))
    border_grad.setColorAt(1.0, QColor("#a855f7"))

    p.setBrush(bg_grad)
    p.setPen(QPen(border_grad, 10.0))
    p.drawEllipse(QPointF(CX, CY), R_BG, R_BG)

    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor(30, 58, 95, 200), 2.0))
    p.drawEllipse(QPointF(CX, CY), R_BG - 16.0, R_BG - 16.0)

    # Resplandor interior
    glow = QRadialGradient(QPointF(CX, CY), R_PETRIE)
    glow.setColorAt(0.0, QColor(0, 240, 255, 72))
    glow.setColorAt(0.55, QColor(0, 240, 255, 16))
    glow.setColorAt(1.0, QColor(0, 240, 255, 0))
    p.setBrush(glow)
    p.setPen(Qt.NoPen)
    p.drawEllipse(QPointF(CX, CY), R_PETRIE, R_PETRIE)

    # Anillos límite del sector cuantizado de 64 fases
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor(0, 240, 255, 115), 2.5))
    p.drawEllipse(QPointF(CX, CY), R_RING_OUT, R_RING_OUT)
    p.setPen(QPen(QColor(0, 240, 255, 90), 2.0))
    p.drawEllipse(QPointF(CX, CY), R_RING_IN, R_RING_IN)

    # 64 sectores eclípticos (Δ = 5.625°)
    for i in range(64):
        ang = i * 5.625
        is_anchor = i == 0
        is_major = i % 8 == 0
        is_mid = i % 4 == 0
        r1 = R_RING_IN - (10.0 if is_major else 0.0)
        r2 = R_RING_OUT + (10.0 if is_anchor else (5.0 if is_major else 0.0))
        x1, y1 = _polar(r1, ang)
        x2, y2 = _polar(r2, ang)
        if is_anchor:
            pen = QPen(QColor(251, 191, 36, 255), 6.5, Qt.SolidLine, Qt.RoundCap)
        elif is_major:
            pen = QPen(QColor(0, 240, 255, 235), 3.5, Qt.SolidLine, Qt.RoundCap)
        elif is_mid:
            pen = QPen(QColor(56, 189, 248, 165), 2.2, Qt.SolidLine, Qt.RoundCap)
        else:
            pen = QPen(QColor(56, 189, 248, 90), 1.2, Qt.SolidLine, Qt.RoundCap)
        p.setPen(pen)
        p.drawLine(QPointF(x1, y1), QPointF(x2, y2))

    # Marca triangular dorada del ancla θ₀ = 302.0° (V41)
    ax, ay = _polar(R_RING_OUT + 18.0, 0.0)
    tri = QPolygonF([
        QPointF(ax, ay + 14.0),
        QPointF(ax - 11.0, ay - 6.0),
        QPointF(ax + 11.0, ay - 6.0),
    ])
    p.setBrush(QColor(251, 191, 36, 245))
    p.setPen(Qt.NoPen)
    p.drawPolygon(tri)

    # Proyección Petrie del Hipercubo Booleano 6D (Q6)
    petrie_pts = [QPointF(*_polar(R_PETRIE, i * 30.0)) for i in range(12)]
    hex_pts = [QPointF(*_polar(R_HEX, i * 60.0)) for i in range(6)]

    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor(56, 189, 248, 140), 2.5))
    p.drawPolygon(QPolygonF(petrie_pts))

    # Aristas cruzadas del Q6
    p.setPen(QPen(QColor(14, 165, 233, 72), 1.3))
    for i in range(12):
        p.drawLine(petrie_pts[i], petrie_pts[(i + 5) % 12])

    # Radios Petrie → Hexágono interior
    p.setPen(QPen(QColor(0, 240, 255, 125), 2.0))
    for i in range(6):
        p.drawLine(petrie_pts[i * 2], hex_pts[i])

    # 3 cuerdas diametrales antípodas NOT (DH = 6)
    chord_colors = [
        QColor(236, 72, 153, 200),
        QColor(0, 240, 255, 170),
        QColor(168, 85, 247, 170),
    ]
    for i in range(3):
        pen = QPen(chord_colors[i], 2.6, Qt.CustomDashLine, Qt.RoundCap)
        pen.setDashPattern([4.0, 3.0])
        p.setPen(pen)
        p.drawLine(petrie_pts[i * 2 + 1], petrie_pts[(i * 2 + 7) % 12])

    # Hexágono interior
    p.setBrush(QColor(7, 19, 38, 220))
    p.setPen(QPen(QColor("#00f0ff"), 4.0))
    p.drawPolygon(QPolygonF(hex_pts))

    # Vértices luminosos Q6
    p.setPen(Qt.NoPen)
    for i, pt in enumerate(petrie_pts):
        p.setBrush(QColor("#00f0ff") if i % 2 == 0 else QColor("#ec4899"))
        rad = 7.5 if i % 2 == 0 else 5.5
        p.drawEllipse(pt, rad, rad)

    # Arco Solar Pre-natal de Kepler (88°)
    kepler_start = 18.0
    kepler_end = kepler_start + KEPLER_ARC_DEG
    sx, sy = _polar(R_KEPLER, kepler_start)
    px, py = _polar(R_KEPLER, kepler_end)

    k_grad = QLinearGradient(QPointF(sx, sy), QPointF(px, py))
    k_grad.setColorAt(0.0, QColor("#00f0ff"))
    k_grad.setColorAt(0.45, QColor("#fbbf24"))
    k_grad.setColorAt(1.0, QColor("#f59e0b"))

    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(k_grad, 11.0, Qt.SolidLine, Qt.RoundCap))
    _draw_arc_qt(p, R_KEPLER, kepler_start, KEPLER_ARC_DEG)
    p.setPen(QPen(QColor(254, 240, 138, 205), 3.0, Qt.SolidLine, Qt.RoundCap))
    _draw_arc_qt(p, R_KEPLER, kepler_start, KEPLER_ARC_DEG)

    # Nodos terminales del arco solar (Sol Natal cian / Sol Pre-natal -88° dorado)
    p.setPen(Qt.NoPen)
    p.setBrush(QColor(0, 240, 255, 65))
    p.drawEllipse(QPointF(sx, sy), 18.0, 18.0)
    p.setBrush(QColor("#00f0ff"))
    p.setPen(QPen(QColor("#e0f2fe"), 3.0))
    p.drawEllipse(QPointF(sx, sy), 10.5, 10.5)

    p.setPen(Qt.NoPen)
    p.setBrush(QColor(251, 191, 36, 72))
    p.drawEllipse(QPointF(px, py), 18.0, 18.0)
    p.setBrush(QColor("#fbbf24"))
    p.setPen(QPen(QColor("#fef3c7"), 3.0))
    p.drawEllipse(QPointF(px, py), 10.5, 10.5)

    # Núcleo de Fase [E, C, R]
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor(244, 63, 94, 230), 8.0, Qt.SolidLine, Qt.RoundCap))
    _draw_arc_qt(p, R_PHASE_E, 210.0, 108.0)
    p.setPen(QPen(QColor(0, 240, 255, 242), 8.0, Qt.SolidLine, Qt.RoundCap))
    _draw_arc_qt(p, R_PHASE_C, 330.0, 108.0)
    p.setPen(QPen(QColor(74, 222, 128, 242), 8.0, Qt.SolidLine, Qt.RoundCap))
    _draw_arc_qt(p, R_PHASE_R, 90.0, 108.0)

    # Círculo central y monograma "64" vectorial (QPainterPath, independiente de fuentes del sistema)
    p.setBrush(QColor("#050b18"))
    p.setPen(QPen(QColor(0, 240, 255, 215), 3.0))
    p.drawEllipse(QPointF(CX, CY), 76.0, 76.0)

    digit_pen = QPen(QColor("#e0f2fe"), 9.0, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
    p.setBrush(Qt.NoBrush)
    p.setPen(digit_pen)

    path6 = QPainterPath()
    path6.moveTo(499.0, 484.0)
    path6.cubicTo(493.0, 477.0, 475.0, 477.0, 469.0, 488.0)
    path6.cubicTo(464.0, 498.0, 464.0, 522.0, 467.0, 533.0)
    path6.cubicTo(470.0, 544.0, 484.0, 548.0, 494.0, 542.0)
    path6.cubicTo(503.0, 536.0, 504.0, 520.0, 495.0, 513.0)
    path6.cubicTo(487.0, 507.0, 471.0, 509.0, 466.0, 518.0)
    p.drawPath(path6)

    path4 = QPainterPath()
    path4.moveTo(549.0, 545.0)
    path4.lineTo(549.0, 480.0)
    path4.lineTo(520.0, 526.0)
    path4.lineTo(560.0, 526.0)
    p.drawPath(path4)

    p.end()

    # Convertir QImage (RGBA) a Pillow y guardar PNG 512×512 + ICO multi-resolución
    rgba_img = img.convertToFormat(QImage.Format_RGBA8888)
    width = rgba_img.width()
    height = rgba_img.height()
    ptr = rgba_img.constBits()
    pil_full = Image.frombytes("RGBA", (width, height), bytes(ptr))

    pil_512 = pil_full.resize((512, 512), Image.LANCZOS)
    pil_512.save(png_path, format="PNG", optimize=True)

    ico_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    pil_full.save(ico_path, format="ICO", sizes=ico_sizes)


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    svg_path = ASSETS_DIR / "hexamatrix_logo.svg"
    png_path = ASSETS_DIR / "hexamatrix_logo.png"
    ico_path = ASSETS_DIR / "hexamatrix_logo.ico"

    generate_svg(svg_path)
    generate_png_and_ico(png_path, ico_path)

    print(f"OK SVG: {svg_path} ({svg_path.stat().st_size} bytes)")
    print(f"OK PNG: {png_path} ({png_path.stat().st_size} bytes)")
    print(f"OK ICO: {ico_path} ({ico_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

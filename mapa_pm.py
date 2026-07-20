#!/usr/bin/env python3
"""
Mapa Conceptual - Gerente de Proyecto (Project Manager)
Genera un PDF profesional en una sola pagina usando ReportLab.
"""

from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import mm, inch
from reportlab.lib.colors import HexColor, Color, black, white, transparent
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
import math

# ──────────────────────────────────────────────────────────
# COLORES (tema oscuro)
# ──────────────────────────────────────────────────────────
BG         = HexColor("#0b0e14")
CENTER_1   = HexColor("#2563eb")
CENTER_2   = HexColor("#7c3aed")
CENTER_GLOW= HexColor("#3b82f6")

RESP_BG    = HexColor("#f59e0b")
RESP_BDR   = HexColor("#fbbf24")
RESP_TXT   = HexColor("#1c1917")

SKILL_BG   = HexColor("#10b981")
SKILL_BDR  = HexColor("#34d399")
SKILL_TXT  = HexColor("#052e16")

SUB_R_BG   = HexColor("#f97316")
SUB_R_TXT  = white
SUB_S_BG   = HexColor("#14b8a6")
SUB_S_TXT  = white

LINE_RESP  = HexColor("#f59e0b")
LINE_SKILL = HexColor("#10b981")
LINE_SUB   = HexColor("#6366f1")
LINE_SUB2  = HexColor("#f97316")

TXT_SEC    = HexColor("#b8c9e6")
TXT_SUB    = HexColor("#8a9eb8")

# ──────────────────────────────────────────────────────────
# DATOS
# ──────────────────────────────────────────────────────────
responsabilidades = [
    ("Planificaci\u00f3n", "Define la hoja de ruta: cronogramas, hitos, WBS, recursos y dependencias. Anticipa cuellos de botella y establece la l\u00ednea base de tiempo."),
    ("Stakeholders", "Identifica, analiza y gestiona expectativas de todas las partes interesadas. Mapeo de influencia, comunicaci\u00f3n y negociaci\u00f3n constante."),
    ("Alcance y Costo", "Gestiona scope (qu\u00e9 est\u00e1 incluido/excluido), presupuestos, EVM. Evita scope creep y asegura rentabilidad del proyecto."),
    ("Seguimiento", "Monitorea progreso vs l\u00ednea base. Usa KPI (SPI, CPI), reuniones de estado, informes y acciones correctivas."),
    ("Coordinaci\u00f3n", "Articula \u00e1reas, departamentos y proveedores. Facilita comunicaci\u00f3n, resuelve conflictos y asigna tareas."),
    ("Liderazgo", "Inspira, motiva y gu\u00eda al equipo. Toma decisiones dif\u00edciles, empodera y crea ambiente de alto rendimiento."),
    ("Gesti\u00f3n Riesgos", "Identifica, analiza y mitiga riesgos. Planes de respuesta (evitar, transferir, mitigar, aceptar) y monitoreo continuo."),
    ("Control", "Verifica entregables vs criterios de aceptaci\u00f3n. QA/QC, auditor\u00edas y gesti\u00f3n formal de cambios."),
]

habilidades = [
    ("Liderazgo", "Inspirar y guiar con visi\u00f3n estrat\u00e9gica. Inteligencia emocional, empat\u00eda, delegaci\u00f3n y decisi\u00f3n bajo presi\u00f3n."),
    ("Organizaci\u00f3n", "Estructurar trabajo, priorizar, gestionar tiempo. Uso de cronogramas, Kanban, time blocking y matrices de priorizaci\u00f3n."),
    ("Metod. \u00c1giles", "Dominio de Scrum (sprints, ceremonias) y Kanban (flujo, WIP). Entrega incremental de valor y autoorganizaci\u00f3n del equipo."),
    ("Comunicaci\u00f3n", "Transmite ideas con claridad. Escucha activa, reporting, presentaciones, facilitaci\u00f3n de reuniones y negociaci\u00f3n."),
    ("Negociaci\u00f3n", "Soluciones ganar-ganar. T\u00e9cnicas distributivas e integrativas, mediaci\u00f3n y acuerdos sin da\u00f1ar relaciones."),
    ("Pens. Anal\u00edtico", "Analiza datos, eval\u00faa alternativas. FODA, \u00e1rboles de decisi\u00f3n, costo-beneficio y gesti\u00f3n cuantitativa de riesgos."),
    ("Gesti\u00f3n Personas", "Forma, desarrolla y retiene talento. Feedback, mentor\u00eda, evaluaci\u00f3n de desempe\u00f1o y ambiente inclusivo."),
    ("Adaptabilidad", "Se ajusta a cambios r\u00e1pidamente. Flexibilidad cognitiva, manejo del estr\u00e9s, aprendizaje continuo y resiliencia."),
]


# ──────────────────────────────────────────────────────────
# DIBUJO
# ──────────────────────────────────────────────────────────
W, H = landscape(letter)  # 11x8.5 -> 11" alto x 8.5" ancho? No: landscape(letter) = (11*inch, 8.5*inch)
# En landscape: width=11in=792, height=8.5in=612
# Queremos que quepa TODO en una pagina.

c = canvas.Canvas("mapa_gerente_proyecto.pdf", pagesize=landscape(letter))
c.setTitle("Mapa Conceptual - Gerente de Proyecto")

# ── Fondo ──
c.setFillColor(BG)
c.rect(0, 0, W, H, fill=1, stroke=0)

# ── Titulo ──
c.setFillColor(TXT_SEC)
c.setFont("Helvetica-Bold", 18)
c.drawCentredString(W/2, H - 32, "GERENTE DE PROYECTO")
c.setFont("Helvetica", 9)
c.setFillColor(HexColor("#5a7a9a"))
c.drawCentredString(W/2, H - 48, "MAPA CONCEPTUAL — ROL · RESPONSABILIDADES · COMPETENCIAS")

# ── Funciones auxiliares ──
def rounded_rect(x, y, w, h, r):
    c.roundRect(x, y, w, h, r, fill=1, stroke=1)

def draw_glow_node(cx, cy, r, fill1, fill2, stroke_col, text1, text2="", font_size=9):
    """Dibuja un nodo circular con glow y texto centrado."""
    # Glow
    c.saveState()
    c.setFillColor(fill2)
    for i in range(5, 0, -1):
        alpha = 0.03 * i
        c.setFillColor(Color(fill2.red, fill2.green, fill2.blue, alpha=alpha))
        c.circle(cx, cy, r + i * 4, fill=1, stroke=0)
    c.restoreState()

    # Circulo principal
    c.setFillColor(fill1)
    c.setStrokeColor(stroke_col)
    c.setLineWidth(1.5)
    c.circle(cx, cy, r, fill=1, stroke=1)

    # Texto
    c.setFillColor(white if fill1 != RESP_BG and fill1 != SKILL_BG else RESP_TXT)
    c.setFont("Helvetica-Bold", font_size)
    c.drawCentredString(cx, cy - 3, text1)
    if text2:
        c.setFont("Helvetica", 7)
        c.setFillColor(Color(255/255,255/255,255/255,alpha=0.55) if fill1 != SKILL_BG else Color(28/255,25/255,23/255,alpha=0.55))
        c.drawCentredString(cx, cy - 16, text2)


def draw_pill(x, y, w, h, grad1, grad2, bdr, text, font_size=10):
    """Dibuja un rectangulo pill-shaped con borde."""
    r = h / 2
    c.setFillColor(grad1)
    c.setStrokeColor(bdr)
    c.setLineWidth(0.8)
    c.roundRect(x, y, w, h, r, fill=1, stroke=1)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", font_size)
    # icono + texto
    c.drawCentredString(x + w/2, y + h/2 - 5, text)

def draw_sub_pill(x, y, w, h, fill_col, stroke_col, text, font_size=9):
    r = h / 2
    c.setFillColor(fill_col)
    c.setStrokeColor(stroke_col)
    c.setLineWidth(0.6)
    c.roundRect(x, y, w, h, r, fill=1, stroke=1)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", font_size)
    c.drawCentredString(x + w/2, y + h/2 - 4, text)


def draw_arrow(x1, y1, x2, y2, col, dash=False):
    """Dibuja una flecha curva o recta."""
    c.setStrokeColor(col)
    c.setLineWidth(1.2)
    if dash:
        c.setDash(3, 3)
    else:
        c.setDash()

    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2

    # Curva suave
    c.saveState()
    if abs(x2 - x1) > 100:
        # Curva
        cpath = c.beginPath()
        cpath.moveTo(x1, y1)
        cpath.curveTo(mx, y1, mx, y2, x2, y2)
        c.drawPath(cpath, stroke=1)
    else:
        c.line(x1, y1, x2, y2)
    c.restoreState()

    # Punta de flecha
    angle = math.atan2(y2 - y1, x2 - x1) if abs(x2 - x1) < 100 else math.atan2(y2 - y1, x2 - x1)
    # Ajustar para curva - usamos la tangente en el punto final
    # Simplificamos: siempre hacia x2,y2
    c.saveState()
    c.setFillColor(col)
    c.translate(x2, y2)
    c.rotate(angle * 180 / math.pi)
    arr = 5
    p = c.beginPath()
    p.moveTo(0,0)
    p.lineTo(-arr*1.6, -arr*0.8)
    p.lineTo(-arr*1.6, arr*0.8)
    p.close()
    c.drawPath(p, fill=1, stroke=0)
    c.restoreState()


# ──────────────────────────────────────────────────────────
# POSICIONES (coordenadas en puntos)
# ──────────────────────────────────────────────────────────

# Centro
CX, CY = W/2, H/2 + 10
R_CENTER = 55

# Responsabilidades - columna izquierda
RX = 120
R_Y_TOP = H - 100
R_H = 22
R_W = 150
R_GAP = 6

# Skills - columna derecha
SX = W - 120 - R_W
S_Y_TOP = H - 100

# Sub-nodos responsabilidades
SUB_R_X = 35
SUB_R_W = 140
SUB_R_H = 20

# Sub-nodos habilidades
SUB_S_X = W - 35 - SUB_R_W
SUB_S_W = 140
SUB_S_H = 20

# ── Dibujar flechas centro → responsabilidades ──
for i in range(4):
    yy = R_Y_TOP + i * (R_H + R_GAP) + R_H/2
    # from center to right edge of pill
    draw_arrow(CX - R_CENTER, CY, RX + R_W, yy, LINE_RESP)

# Flechas centro → habilidades
for i in range(4):
    yy = S_Y_TOP + i * (R_H + R_GAP) + R_H/2
    draw_arrow(CX + R_CENTER, CY, SX, yy, LINE_SKILL)

# ── Responsabilidades (4 principales) ──
resp_main = [
    ("Planificaci\u00f3n y\nStakeholders", RESP_BG, RESP_BDR),
    ("Alcance, Costo\ny Seguimiento", RESP_BG, RESP_BDR),
    ("Coordinaci\u00f3n y\nLiderazgo", RESP_BG, RESP_BDR),
    ("Riesgos y\nControl", RESP_BG, RESP_BDR),
]

for i, (txt, bg, bdr) in enumerate(resp_main):
    yy = R_Y_TOP + i * (R_H + R_GAP)
    draw_pill(RX, yy, R_W, R_H, bg, bdr, bdr, txt, font_size=9)

# ── Habilidades (4 principales) ──
skill_main = [
    ("Liderazgo y\nOrganizaci\u00f3n", SKILL_BG, SKILL_BDR),
    ("Metod. \u00c1giles y\nComunicaci\u00f3n", SKILL_BG, SKILL_BDR),
    ("Negociaci\u00f3n y\nPens. Anal\u00edtico", SKILL_BG, SKILL_BDR),
    ("Gest. Personas\ny Adaptabilidad", SKILL_BG, SKILL_BDR),
]
for i, (txt, bg, bdr) in enumerate(skill_main):
    yy = S_Y_TOP + i * (R_H + R_GAP)
    draw_pill(SX, yy, R_W, R_H, bg, bdr, bdr, txt, font_size=9)


# ── Nodo central ──
draw_glow_node(CX, CY, R_CENTER, CENTER_1, CENTER_2, CENTER_GLOW,
               "GERENTE DE", "PROYECTO", font_size=11)


# ── Sub-nodos de responsabilidades (lado izquierdo) ──
resp_order = [
    ("Planificaci\u00f3n", 0),   # 0=primera fila
    ("Stakeholders", 0),
    ("Alcance y Costo", 1),
    ("Seguimiento", 1),
    ("Coordinaci\u00f3n", 2),
    ("Liderazgo", 2),
    ("Gesti\u00f3n Riesgos", 3),
    ("Control", 3),
]

sub_positions = {}
# Colocamos 2 sub-nodos por fila, escalonados verticalmente
# Fila 0: y = R_Y_TOP + 0*(R_H+R_GAP) -> subnod en y1, y2
# etc.
for idx, (label, row) in enumerate(resp_order):
    base_y = R_Y_TOP + row * (R_H + R_GAP)
    # offset dentro de la fila: primer sub va en base_y - 20, segundo en base_y + R_H + 4
    if idx % 2 == 0:
        sub_y = base_y - 16
    else:
        sub_y = base_y + R_H + 2

    sub_x = SUB_R_X
    sub_w = SUB_R_W
    sub_h = SUB_R_H

    draw_sub_pill(sub_x, sub_y, sub_w, sub_h, SUB_R_BG, LINE_SUB, label, 8)

    # Flecha desde el pill de responsabilidad hacia el sub-nodo
    pill_x = RX + R_W
    pill_cy = base_y + R_H/2
    sub_center_x = sub_x + sub_w
    sub_cy = sub_y + sub_h/2
    draw_arrow(pill_x, pill_cy, sub_center_x, sub_cy, LINE_SUB2)

    # Definición pequeña debajo del sub-nodo
    # Buscar definicion
    def_text = ""
    for rl, rd in responsabilidades:
        if rl.startswith(label[:5]):
            def_text = rd
            break
    if def_text:
        c.setFont("Helvetica", 5.5)
        c.setFillColor(TXT_SUB)
        lines = simpleSplit(def_text, "Helvetica", 5.5, sub_w + 20)
        max_lines = 3
        for li, line in enumerate(lines[:max_lines]):
            c.drawString(sub_x, sub_y - 8 - li * 7, line)


# ── Sub-nodos de habilidades (lado derecho) ──
skill_order = [
    ("Liderazgo", 0),
    ("Organizaci\u00f3n", 0),
    ("Metod. \u00c1giles", 1),
    ("Comunicaci\u00f3n", 1),
    ("Negociaci\u00f3n", 2),
    ("Pens. Anal\u00edtico", 2),
    ("Gesti\u00f3n Personas", 3),
    ("Adaptabilidad", 3),
]

for idx, (label, row) in enumerate(skill_order):
    base_y = S_Y_TOP + row * (R_H + R_GAP)
    if idx % 2 == 0:
        sub_y = base_y - 16
    else:
        sub_y = base_y + R_H + 2

    sub_x = SUB_S_X
    sub_w = SUB_S_W
    sub_h = SUB_S_H

    draw_sub_pill(sub_x, sub_y, sub_w, sub_h, SUB_S_BG, LINE_SUB, label, 8)

    # Flecha desde el pill de habilidad hacia el sub-nodo
    pill_x = SX
    pill_cy = base_y + R_H/2
    sub_center_x = sub_x
    sub_cy = sub_y + sub_h/2
    draw_arrow(pill_x, pill_cy, sub_center_x, sub_cy, LINE_SUB)

    # Definición
    def_text = ""
    for hl, hd in habilidades:
        if hl.startswith(label[:5]):
            def_text = hd
            break
    if def_text:
        c.setFont("Helvetica", 5.5)
        c.setFillColor(TXT_SUB)
        lines = simpleSplit(def_text, "Helvetica", 5.5, sub_w + 20)
        for li, line in enumerate(lines[:3]):
            c.drawString(sub_x, sub_y - 8 - li * 7, line)


# ── Leyenda ──
leyenda_y = 28
c.setFont("Helvetica", 7)
c.setFillColor(HexColor("#8a9eb8"))

legend_items = [
    (CENTER_1, "Rol Central"),
    (RESP_BG, "Responsabilidades"),
    (SUB_R_BG, "Sub-responsabilidades"),
    (SKILL_BG, "Habilidades"),
    (SUB_S_BG, "Sub-competencias"),
]
start_x = W/2 - (len(legend_items) * 120) / 2
for i, (color, label) in enumerate(legend_items):
    lx = start_x + i * 120
    c.setFillColor(color)
    c.roundRect(lx, leyenda_y, 14, 8, 2, fill=1, stroke=0)
    c.setFillColor(TXT_SUB)
    c.drawString(lx + 20, leyenda_y + 1, label)


# ── Footer ──
c.setFont("Helvetica", 6)
c.setFillColor(HexColor("#3a4a5e"))
c.drawCentredString(W/2, 10, "Pasa el cursor sobre los elementos en la versi\u00f3n interactiva HTML para ver definiciones detalladas")

# ── Guardar ──
c.save()
print("PDF generado: mapa_gerente_proyecto.pdf")

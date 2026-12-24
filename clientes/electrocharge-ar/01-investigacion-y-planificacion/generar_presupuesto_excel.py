#!/usr/bin/env python3
"""
Generador de Excel de Presupuesto por Etapas (50% / 50%) — ElectroCharge (@electrocharge.ar)
Basado en el presupuesto real enviado al cliente (Implementación $1.000.000 con 50% OFF en Logo,
Hosting Anual $120.000 y Gestión Mensual de Redes $350.000/mes).
"""

from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

# Paleta visual alineada a la propuesta ElectroCharge
NAVY = "0D1B2A"
NAVY_MID = "1B263B"
EMERALD = "00C896"
EMERALD_SOFT = "E6F9F3"
BLUE_TECH = "0077B6"
BLUE_SOFT = "E8F4FA"
INPUT_BG = "FFF9DB"
INPUT_FONT = "003399"
GRAY_LIGHT = "F4F6F8"
GRAY_BORDER = "CBD5E1"
WHITE = "FFFFFF"
TEXT_DARK = "0F172A"
TEXT_MUTED = "475569"
GREEN_OK_BG = "DCFCE7"
GREEN_OK_TXT = "166534"

# Formatos
FMT_ARS = '"$" #,##0'
FMT_PCT = "0.0%"
FMT_HRS = '0.0" h"'

# Bordes
THIN_SIDE = Side(style="thin", color=GRAY_BORDER)
MED_NAVY = Side(style="medium", color=NAVY)
BORDER_CELL = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)
BORDER_SUBTOTAL = Border(
    left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=MED_NAVY
)

# Rellenos
FILL_NAVY = PatternFill("solid", fgColor=NAVY)
FILL_NAVY_MID = PatternFill("solid", fgColor=NAVY_MID)
FILL_EMERALD = PatternFill("solid", fgColor=EMERALD)
FILL_EMERALD_SOFT = PatternFill("solid", fgColor=EMERALD_SOFT)
FILL_BLUE_TECH = PatternFill("solid", fgColor=BLUE_TECH)
FILL_BLUE_SOFT = PatternFill("solid", fgColor=BLUE_SOFT)
FILL_INPUT = PatternFill("solid", fgColor=INPUT_BG)
FILL_GRAY = PatternFill("solid", fgColor=GRAY_LIGHT)
FILL_WHITE = PatternFill("solid", fgColor=WHITE)
FILL_GREEN_OK = PatternFill("solid", fgColor=GREEN_OK_BG)

# Fuentes
FONT_TITLE = Font(name="Calibri", size=15, bold=True, color=WHITE)
FONT_SUBTITLE = Font(name="Calibri", size=10, italic=True, color="E2E8F0")
FONT_SEC_HDR = Font(name="Calibri", size=11, bold=True, color=WHITE)
FONT_TBL_HDR = Font(name="Calibri", size=10, bold=True, color=WHITE)
FONT_EMERALD_HDR = Font(name="Calibri", size=10, bold=True, color=NAVY)
FONT_KPI_LBL = Font(name="Calibri", size=9, bold=True, color=TEXT_MUTED)
FONT_KPI_VAL = Font(name="Calibri", size=14, bold=True, color=NAVY)
FONT_BOLD = Font(name="Calibri", size=10, bold=True, color=TEXT_DARK)
FONT_REGULAR = Font(name="Calibri", size=10, color=TEXT_DARK)
FONT_MUTED = Font(name="Calibri", size=9, italic=True, color=TEXT_MUTED)
FONT_INPUT = Font(name="Calibri", size=10, bold=True, color=INPUT_FONT)
FONT_OK = Font(name="Calibri", size=10, bold=True, color=GREEN_OK_TXT)

# Alineaciones
ALIGN_L = Alignment(horizontal="left", vertical="center", wrap_text=True)
ALIGN_C = Alignment(horizontal="center", vertical="center", wrap_text=True)
ALIGN_R = Alignment(horizontal="right", vertical="center", wrap_text=True)


def style_banner(ws, max_col: int, title: str, subtitle: str) -> None:
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max_col)
    c1 = ws.cell(row=1, column=1, value=title)
    c1.font = FONT_TITLE
    c1.fill = FILL_NAVY
    c1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 30

    c2 = ws.cell(row=2, column=1, value=subtitle)
    c2.font = FONT_SUBTITLE
    c2.fill = FILL_NAVY_MID
    c2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[2].height = 22

    for col in range(1, max_col + 1):
        ws.cell(row=1, column=col).fill = FILL_NAVY
        ws.cell(row=2, column=col).fill = FILL_NAVY_MID


def setup_print(ws, landscape: bool = True) -> None:
    ws.views.sheetView[0].showGridLines = True
    ws.page_setup.orientation = (
        ws.ORIENTATION_LANDSCAPE if landscape else ws.ORIENTATION_PORTRAIT
    )
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0


def set_col_widths(ws, widths: dict[int, float]) -> None:
    for col_idx, width in widths.items():
        ws.column_dimensions[get_column_letter(col_idx)].width = width


def build_sheet_presupuesto_etapas(ws) -> dict[str, int]:
    """Pestaña 01: Presupuesto por etapas (50%/50% secuencial) + Logo 50% OFF + Cronograma hito a hito."""
    style_banner(
        ws,
        9,
        "ELECTROCHARGE (@electrocharge.ar) — PRESUPUESTO POR ETAPAS (MODALIDAD 50% / 50%)",
        "Estructura económica clara, sin costos ocultos · Pagás 50% al iniciar cada etapa y 50% al terminarla para avanzar al siguiente proceso",
    )

    # Fila 4-6: Tarjetas KPI de Resumen (linkeadas a los subtotales de Tabla 1)
    # Filas de Tabla 1 serán:
    # 11: 01 Logo (50% OFF)
    # 12: 02 Identidad Inicial Redes
    # 13: 03 Sitio Web + Chatbot
    # 14: SUBTOTAL IMPLEMENTACIÓN INICIAL
    # 15: 04 Hosting y Gestión Anual
    # 16: TOTAL ARRANQUE (Impl + Hosting)
    # 17: 05 Posteos Mensuales (CM)

    kpis = [
        (1, 2, "IMPLEMENTACIÓN INICIAL (ETAPAS 1 A 3)", "=F14", FILL_BLUE_SOFT),
        (3, 4, "HOSTING Y GESTIÓN ANUAL (12 MESES)", "=F15", FILL_EMERALD_SOFT),
        (5, 6, "TOTAL ARRANQUE (IMPL. + 1° AÑO HOSTING)", "=F16", FILL_EMERALD_SOFT),
        (7, 7, "GESTIÓN MENSUAL REDES (CM)", "=F17", FILL_GRAY),
    ]
    ws.row_dimensions[4].height = 20
    ws.row_dimensions[5].height = 28
    for c_start, c_end, lbl, formula, fill in kpis:
        if c_end > c_start:
            ws.merge_cells(start_row=4, start_column=c_start, end_row=4, end_column=c_end)
            ws.merge_cells(start_row=5, start_column=c_start, end_row=5, end_column=c_end)
        cl = ws.cell(row=4, column=c_start, value=lbl)
        cl.font = FONT_KPI_LBL
        cl.fill = fill
        cl.alignment = ALIGN_C
        cv = ws.cell(row=5, column=c_start, value=formula)
        cv.font = FONT_KPI_VAL
        cv.fill = fill
        cv.alignment = ALIGN_C
        cv.number_format = FMT_ARS
        for cc in range(c_start, c_end + 1):
            ws.cell(row=4, column=cc).border = BORDER_CELL
            ws.cell(row=4, column=cc).fill = fill
            ws.cell(row=5, column=cc).border = BORDER_SUBTOTAL
            ws.cell(row=5, column=cc).fill = fill

    # Parámetros 50/50 en H4:I6
    ws.merge_cells("H4:I4")
    ph = ws["H4"]
    ph.value = "PARÁMETROS DE PAGO"
    ph.font = FONT_EMERALD_HDR
    ph.fill = FILL_EMERALD
    ph.alignment = ALIGN_C
    ws["H4"].border = BORDER_CELL
    ws["I4"].border = BORDER_CELL

    ws["H5"] = "% Inicio etapa"
    ws["H5"].font = FONT_BOLD
    ws["H5"].fill = FILL_GRAY
    ws["H5"].alignment = ALIGN_L
    ws["H5"].border = BORDER_CELL
    ws["I5"] = 0.50
    ws["I5"].font = FONT_INPUT
    ws["I5"].fill = FILL_INPUT
    ws["I5"].alignment = ALIGN_R
    ws["I5"].number_format = FMT_PCT
    ws["I5"].border = BORDER_CELL

    ws.row_dimensions[6].height = 22
    ws["H6"] = "% Al terminar etapa"
    ws["H6"].font = FONT_BOLD
    ws["H6"].fill = FILL_GRAY
    ws["H6"].alignment = ALIGN_L
    ws["H6"].border = BORDER_CELL
    ws["I6"] = "=1-I5"
    ws["I6"].font = FONT_BOLD
    ws["I6"].fill = FILL_WHITE
    ws["I6"].alignment = ALIGN_R
    ws["I6"].number_format = FMT_PCT
    ws["I6"].border = BORDER_CELL

    # Regla de modalidad en A6:G6
    ws.merge_cells("A6:G6")
    regla = ws["A6"]
    regla.value = "MODALIDAD: Pagás 50% al iniciar cada etapa y 50% al terminarla. Una vez entregada y saldada, se continúa con el siguiente proceso."
    regla.font = FONT_OK
    regla.fill = FILL_GREEN_OK
    regla.alignment = Alignment(horizontal="left", vertical="center", indent=1, wrap_text=True)
    for cc in range(1, 8):
        ws.cell(row=6, column=cc).border = BORDER_CELL
        ws.cell(row=6, column=cc).fill = FILL_GREEN_OK

    # TABLA 1: SERVICIOS Y ETAPAS
    row = 8
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=9)
    s1 = ws.cell(
        row=row,
        column=1,
        value="1. DETALLE DE SERVICIOS POR ETAPA (CELDAS AMARILLAS EDITABLES)",
    )
    s1.font = FONT_SEC_HDR
    s1.fill = FILL_NAVY
    s1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[row].height = 25

    row = 9
    ws.row_dimensions[row].height = 30
    headers_t1 = [
        "Etapa",
        "Servicio",
        "Alcance y Entregables",
        "Precio Lista\n(ARS)",
        "Bonif. /\nDesc. (%)",
        "Inversión Final\n(ARS)",
        "50% Al Iniciar\nEtapa (ARS)",
        "50% Al Terminar\nEtapa (ARS)",
        "Condición de Avance",
    ]
    for c, h in enumerate(headers_t1, start=1):
        cell = ws.cell(row=row, column=c, value=h)
        cell.font = FONT_EMERALD_HDR if c in (7, 8) else FONT_TBL_HDR
        cell.fill = FILL_EMERALD if c in (7, 8) else FILL_NAVY_MID
        cell.alignment = ALIGN_C
        cell.border = BORDER_CELL

    # Nota: dejo fila 10 en blanco? No, mejor arrancar directo en fila 10 o ajustar KPIs!
    # Ajustemos: headers en fila 10 para que los datos queden EXACTAMENTE en filas 11..17 como referencian los KPIs!
    # Movamos s1 a fila 9 y headers a fila 10.
    ws.unmerge_cells("A8:I8")
    for cc in range(1, 10):
        ws.cell(row=8, column=cc, value=None).fill = FILL_WHITE
        ws.cell(row=8, column=cc).border = Border()
        ws.cell(row=9, column=cc, value=None).fill = FILL_WHITE
        ws.cell(row=9, column=cc).border = Border()
    ws.row_dimensions[8].height = 8

    ws.merge_cells("A9:I9")
    s1 = ws["A9"]
    s1.value = "1. DETALLE DE SERVICIOS POR ETAPA (CELDAS AMARILLAS EDITABLES)"
    s1.font = FONT_SEC_HDR
    s1.fill = FILL_NAVY
    s1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[9].height = 25

    ws.row_dimensions[10].height = 30
    for c, h in enumerate(headers_t1, start=1):
        cell = ws.cell(row=10, column=c, value=h)
        cell.font = FONT_EMERALD_HDR if c in (7, 8) else FONT_TBL_HDR
        cell.fill = FILL_EMERALD if c in (7, 8) else FILL_NAVY_MID
        cell.alignment = ALIGN_C
        cell.border = BORDER_CELL

    # Filas 11, 12, 13: Implementación Inicial
    impl_items = [
        (
            11,
            "Etapa 1\n(01)",
            "Adaptación de Logo y Paleta de Colores",
            "Adaptación y profesionalización del logo orientado a servicio técnico eléctrico y producto propio. Paleta de colores, manual de uso básico apto para registro en el INPI y entrega en formatos vectoriales/raster.",
            150000,
            0.00,
            "Entrega logo adaptado + manual INPI -> Habilita Etapa 2",
            52,
        ),
        (
            12,
            "Etapa 2\n(02)",
            "Identidad Inicial en Redes",
            "Aplicación del nuevo logo en @electrocharge.ar, optimización de descripción/biografía, diseño y carga de historias destacadas (Instalaciones, Consorcios, Cargadores, Presupuesto) y 3 posteos fijados.",
            200000,
            0.00,
            "Perfil @electrocharge.ar reestructurado -> Habilita Etapa 3",
            52,
        ),
        (
            13,
            "Etapa 3\n(03)",
            "Armado de Sitio Web + Chatbot",
            "Sitio web responsive (hasta 7 secciones) con diseño UI/UX enfocado en conversión a WhatsApp (embudo Instalación CABA + Cargadores Propios), Chatbot integrado, formulario, blog básico, CMS WordPress autoadministrable, SEO on-page inicial y 2 rondas de revisión.",
            500000,
            0.00,
            "Web + Chatbot aprobados -> Activa Hosting y Etapa 4 (CM)",
            64,
        ),
    ]

    for r, et, srv, alc, lista, desc, gate, height in impl_items:
        ws.row_dimensions[r].height = height
        vals = [
            et,
            srv,
            alc,
            lista,
            desc,
            f"=D{r}*(1-E{r})",
            f"=F{r}*$I$5",
            f"=F{r}*$I$6",
            gate,
        ]
        for c, v in enumerate(vals, start=1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.border = BORDER_CELL
            if c in (4, 5):
                cell.fill = FILL_INPUT
                cell.font = FONT_INPUT
            elif c in (7, 8):
                cell.fill = FILL_EMERALD_SOFT
                cell.font = FONT_BOLD
            else:
                cell.fill = FILL_WHITE
                cell.font = FONT_BOLD if c in (1, 2, 6) else (FONT_MUTED if c == 9 else FONT_REGULAR)
            cell.alignment = ALIGN_C if c == 1 else (ALIGN_L if c in (2, 3, 9) else ALIGN_R)
            if c in (4, 6, 7, 8):
                cell.number_format = FMT_ARS
            elif c == 5:
                cell.number_format = FMT_PCT

    # Fila 14: SUBTOTAL IMPLEMENTACIÓN INICIAL
    ws.row_dimensions[14].height = 28
    sub_vals = [
        "SUBTOTAL\n1–3",
        "IMPLEMENTACIÓN INICIAL (Etapas 1 a 3)",
        "Adaptación de Logo/INPI + Reestructuración Instagram + Sitio Web Completo con Chatbot",
        "=SUM(D11:D13)",
        "=IF(D14>0,(D14-F14)/D14,0)",
        "=SUM(F11:F13)",
        "=SUM(G11:G13)",
        "=SUM(H11:H13)",
        "Dividido en 6 pagos 50/50 por etapa",
    ]
    for c, v in enumerate(sub_vals, start=1):
        cell = ws.cell(row=14, column=c, value=v)
        cell.fill = FILL_BLUE_SOFT
        cell.font = FONT_MUTED if c == 9 else FONT_BOLD
        cell.border = BORDER_SUBTOTAL
        cell.alignment = ALIGN_C if c == 1 else (ALIGN_L if c in (2, 3, 9) else ALIGN_R)
        if c in (4, 6, 7, 8):
            cell.number_format = FMT_ARS
        elif c == 5:
            cell.number_format = FMT_PCT

    # Fila 15: 04 Hosting y Gestión Técnica (Anual)
    ws.row_dimensions[15].height = 54
    host_vals = [
        "Anual\n(04)",
        "Hosting y Gestión Técnica",
        "Alojamiento web + configuración completa del servidor, vinculación de dominio (DNS), certificado SSL (HTTPS), correos corporativos, backups automáticos y soporte técnico durante los 12 meses (equiv. $10.000/mes).",
        120000,
        0.00,
        "=D15*(1-E15)",
        "=F15",
        0,
        "Pago único anual al publicar el Sitio Web",
    ]
    for c, v in enumerate(host_vals, start=1):
        cell = ws.cell(row=15, column=c, value=v)
        cell.border = BORDER_CELL
        if c in (4, 5):
            cell.fill = FILL_INPUT
            cell.font = FONT_INPUT
        else:
            cell.fill = FILL_WHITE
            cell.font = FONT_BOLD if c in (1, 2, 6) else (FONT_MUTED if c == 9 else FONT_REGULAR)
        cell.alignment = ALIGN_C if c == 1 else (ALIGN_L if c in (2, 3, 9) else ALIGN_R)
        if c in (4, 6, 7, 8):
            cell.number_format = FMT_ARS
        elif c == 5:
            cell.number_format = FMT_PCT

    # Fila 16: TOTAL ARRANQUE DEL PROYECTO (Implementación + 1° Año Hosting)
    ws.row_dimensions[16].height = 30
    tot_arr_vals = [
        "TOTAL\nARRANQUE",
        "TOTAL ARRANQUE (Implementación + 1.° Año Hosting)",
        "Proyecto completo online (Adaptación Logo INPI + IG + Web/Chatbot + 12 meses de Hosting y soporte)",
        "=D14+D15",
        "=IF(D16>0,(D16-F16)/D16,0)",
        "=F14+F15",
        "=G14+G15",
        "=H14+H15",
        "Presupuesto integral por debajo de $1.000.000",
    ]
    for c, v in enumerate(tot_arr_vals, start=1):
        cell = ws.cell(row=16, column=c, value=v)
        cell.fill = FILL_EMERALD_SOFT
        cell.font = FONT_MUTED if c == 9 else FONT_BOLD
        cell.border = BORDER_SUBTOTAL
        cell.alignment = ALIGN_C if c == 1 else (ALIGN_L if c in (2, 3, 9) else ALIGN_R)
        if c in (4, 6, 7, 8):
            cell.number_format = FMT_ARS
        elif c == 5:
            cell.number_format = FMT_PCT

    # Fila 17: 05 Posteos Mensuales (CM)
    ws.row_dimensions[17].height = 48
    cm_vals = [
        "Etapa 4\n(05 · Mes)",
        "Posteos Mensuales (CM)",
        "Plan continuo de contenido para Instagram: 1 publicación semanal (4 al mes) enfocada en educación EV/PHEV y consorcios + publicación adicional cada vez que haya un nuevo cliente o instalación realizada.",
        350000,
        0.00,
        "=D17*(1-E17)",
        "Mensual",
        "Del 1 al 5",
        "Comienza al finalizar Etapas 1 a 3",
    ]
    for c, v in enumerate(cm_vals, start=1):
        cell = ws.cell(row=17, column=c, value=v)
        cell.border = BORDER_SUBTOTAL
        if c in (4, 5):
            cell.fill = FILL_INPUT
            cell.font = FONT_INPUT
        else:
            cell.fill = FILL_GRAY
            cell.font = FONT_BOLD if c in (1, 2, 6, 7, 8) else (FONT_MUTED if c == 9 else FONT_REGULAR)
        cell.alignment = ALIGN_C if c in (1, 7, 8) else (ALIGN_L if c in (2, 3, 9) else ALIGN_R)
        if c in (4, 6):
            cell.number_format = FMT_ARS
        elif c == 5:
            cell.number_format = FMT_PCT

    # TABLA 2: CRONOGRAMA DE PAGOS PASO A PASO (HITO POR HITO)
    row = 19
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=9)
    s2 = ws.cell(
        row=row,
        column=1,
        value="2. CRONOGRAMA DE PAGOS PASO A PASO (50% INICIO / 50% AL TERMINAR -> SIGUIENTE PROCESO)",
    )
    s2.font = FONT_SEC_HDR
    s2.fill = FILL_NAVY
    s2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[row].height = 25

    row = 20
    ws.row_dimensions[row].height = 28
    ws.merge_cells(start_row=row, start_column=7, end_row=row, end_column=9)
    headers_t2 = [
        "Hito",
        "Etapa / Servicio",
        "Instancia de Pago",
        "Monto a Pagar\n(ARS)",
        "Acumulado\n(ARS)",
        "Estado",
        "Entregable / Qué se desbloquea al abonar",
    ]
    for c, h in enumerate(headers_t2, start=1):
        cell = ws.cell(row=row, column=c, value=h)
        cell.font = FONT_TBL_HDR
        cell.fill = FILL_NAVY_MID
        cell.alignment = ALIGN_C
        cell.border = BORDER_CELL
    for cc in (8, 9):
        ws.cell(row=row, column=cc).fill = FILL_NAVY_MID
        ws.cell(row=row, column=cc).border = BORDER_CELL

    hitos = [
        ("Hito 1", "Etapa 1 · Adaptación de Logo y Paleta", "50% Inicio Etapa 1", "=G11", "Inicio", "Reserva de agenda y comienzo de adaptación de logo y paleta (apto INPI)"),
        ("Hito 2", "Etapa 1 · Adaptación de Logo y Paleta", "50% Al terminar Etapa 1", "=H11", "Cierre Etapa 1", "Entrega vectoriales/raster + manual INPI -> Se continúa con Etapa 2"),
        ("Hito 3", "Etapa 2 · Identidad Inicial en Redes", "50% Inicio Etapa 2", "=G12", "Inicio", "Aplicación de logo en @electrocharge.ar, bio, destacadas y 3 posteos fijados"),
        ("Hito 4", "Etapa 2 · Identidad Inicial en Redes", "50% Al terminar Etapa 2", "=H12", "Cierre Etapa 2", "Instagram reestructurado y aprobado -> Se continúa con Etapa 3"),
        ("Hito 5", "Etapa 3 · Sitio Web + Chatbot", "50% Inicio Etapa 3", "=G13", "Inicio", "Diseño UI/UX, desarrollo WordPress (hasta 7 secciones) + flujo de Chatbot"),
        ("Hito 6", "Etapa 3 · Sitio Web + Chatbot", "50% Al terminar Etapa 3", "=H13", "Cierre Etapa 3", "Web + Chatbot aprobados tras 2 rondas de revisión -> Listo para publicar"),
        ("Hito 7", "Hosting y Gestión Técnica (Anual)", "Pago único anual (12 meses)", "=F15", "Publicación", "Servidor, DNS, SSL, correos corporativos y backups -> Web 100% online"),
        ("Hito 8", "Etapa 4 · Posteos Mensuales (CM)", "Abono Mes 1 (del 1 al 5)", "=F17", "Mensual", "4 posteos mensuales + publicación por cada nuevo cliente/obra (Mes 1)"),
        ("Hito 9", "Etapa 4 · Posteos Mensuales (CM)", "Abono Mes 2 (del 1 al 5)", "=F17", "Mensual", "4 posteos mensuales + publicación por cada nuevo cliente/obra (Mes 2)"),
        ("Hito 10", "Etapa 4 · Posteos Mensuales (CM)", "Abono Mes 3 (del 1 al 5)", "=F17", "Mensual", "4 posteos mensuales + publicación por cada nuevo cliente/obra (Mes 3)"),
    ]

    h_start = 21
    row = 20
    for idx, (h_cod, et, inst, f_amt, est, desc) in enumerate(hitos):
        row += 1
        ws.row_dimensions[row].height = 26
        ws.merge_cells(start_row=row, start_column=7, end_row=row, end_column=9)
        f_acum = f"=D{row}" if idx == 0 else f"=E{row-1}+D{row}"
        vals = [h_cod, et, inst, f_amt, f_acum, est, desc]
        is_cierre = est.startswith("Cierre") or est == "Publicación"
        is_cm = est == "Mensual"
        for c, v in enumerate(vals, start=1):
            cell = ws.cell(row=row, column=c, value=v)
            cell.border = BORDER_CELL
            if is_cm:
                cell.fill = FILL_BLUE_SOFT if c < 7 else FILL_WHITE
            elif is_cierre:
                cell.fill = FILL_EMERALD_SOFT
            else:
                cell.fill = FILL_WHITE
            cell.font = FONT_BOLD if c in (1, 4) else (FONT_MUTED if c == 7 else FONT_REGULAR)
            cell.alignment = ALIGN_C if c in (1, 6) else (ALIGN_L if c in (2, 3, 7) else ALIGN_R)
            if c in (4, 5):
                cell.number_format = FMT_ARS
        for cc in (8, 9):
            ws.cell(row=row, column=cc).border = BORDER_CELL
            if is_cierre:
                ws.cell(row=row, column=cc).fill = FILL_EMERALD_SOFT

    h_end = row
    row += 1
    ws.row_dimensions[row].height = 28
    ws.merge_cells(start_row=row, start_column=7, end_row=row, end_column=9)
    ws.cell(row=row, column=1, value="TOTAL").font = FONT_BOLD
    ws.cell(row=row, column=2, value="Arranque completo (Impl. + Hosting 1 año) + 3 meses CM").font = FONT_BOLD
    ws.cell(row=row, column=3, value="10 instancias").font = FONT_BOLD
    ws.cell(row=row, column=4, value=f"=SUM(D{h_start}:D{h_end})").number_format = FMT_ARS
    ws.cell(row=row, column=5, value=f"=E{h_end}").number_format = FMT_ARS
    ws.cell(row=row, column=6, value="Control OK").font = FONT_OK
    ws.cell(
        row=row,
        column=7,
        value="Modalidad escalonada: cada etapa se abona 50% al inicio y 50% contra entrega antes de iniciar el siguiente proceso.",
    ).font = FONT_MUTED
    for c in range(1, 10):
        cell = ws.cell(row=row, column=c)
        cell.fill = FILL_GRAY
        cell.border = BORDER_SUBTOTAL
        if c in (4, 5):
            cell.font = FONT_BOLD
            cell.alignment = ALIGN_R
        elif c in (1, 3, 6):
            cell.alignment = ALIGN_C
        else:
            cell.alignment = ALIGN_L

    ws.freeze_panes = "C11"
    set_col_widths(
        ws, {1: 12, 2: 28, 3: 48, 4: 15, 5: 13, 6: 16, 7: 16, 8: 16, 9: 30}
    )
    setup_print(ws, landscape=True)
    return {
        "logo": 11,
        "ig": 12,
        "web": 13,
        "impl_sub": 14,
        "hosting": 15,
        "arranque": 16,
        "cm": 17,
    }


def build_sheet_proyeccion(ws, rows: dict[str, int]) -> None:
    """Pestaña 02: Proyección de caja Mes 1 a Mes 6 y comparativa Lista vs. Bonificado."""
    style_banner(
        ws,
        9,
        "PROYECCIÓN DE FLUJO DE CAJA (MES 1 A MES 6) Y COMPARATIVA DE AHORRO",
        "Refleja el desembolso progresivo: Etapas 1–2 en Mes 1, Etapa 3 + Hosting en Mes 2, y CM mensual a partir de Mes 2/3",
    )

    p_sh = "'01_Presupuesto_Por_Etapas'"

    # Tabla 1: Resumen de Servicios y Descuentos Editables
    ws.merge_cells("A4:E4")
    s1 = ws["A4"]
    s1.value = "1. RESUMEN ECONÓMICO (LISTA VS. FINAL CON EVENTUALES DESCUENTOS)"
    s1.font = FONT_SEC_HDR
    s1.fill = FILL_NAVY
    s1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[4].height = 24

    headers_c = ["Concepto", "Precio Lista (ARS)", "Precio Final (ARS)", "Ahorro (ARS)", "Ahorro (%)"]
    ws.row_dimensions[5].height = 26
    for c, h in enumerate(headers_c, start=1):
        cell = ws.cell(row=5, column=c, value=h)
        cell.font = FONT_TBL_HDR
        cell.fill = FILL_NAVY_MID
        cell.alignment = ALIGN_C
        cell.border = BORDER_CELL

    comp_items = [
        ("01 · Adaptación de Logo y Paleta de Colores (INPI)", rows["logo"]),
        ("02 · Identidad Inicial en Redes", rows["ig"]),
        ("03 · Armado de Sitio Web + Chatbot", rows["web"]),
        ("Subtotal Implementación Inicial", rows["impl_sub"]),
        ("04 · Hosting y Gestión Técnica (Anual)", rows["hosting"]),
        ("TOTAL ARRANQUE (Impl. + 1° Año Hosting)", rows["arranque"]),
        ("05 · Posteos Mensuales (CM — Mensual)", rows["cm"]),
    ]
    r = 5
    for lbl, src_r in comp_items:
        r += 1
        ws.row_dimensions[r].height = 23
        is_tot = src_r in (rows["impl_sub"], rows["arranque"])
        vals = [
            lbl,
            f"={p_sh}!D{src_r}",
            f"={p_sh}!F{src_r}",
            f"=B{r}-C{r}",
            f"=IF(B{r}>0,D{r}/B{r},0)",
        ]
        for c, v in enumerate(vals, start=1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.border = BORDER_SUBTOTAL if is_tot else BORDER_CELL
            cell.fill = FILL_EMERALD_SOFT if src_r == rows["arranque"] else (FILL_BLUE_SOFT if is_tot else FILL_WHITE)
            cell.font = FONT_BOLD if (is_tot or c in (1, 3)) else FONT_REGULAR
            cell.alignment = ALIGN_L if c == 1 else ALIGN_R
            if c in (2, 3, 4):
                cell.number_format = FMT_ARS
            elif c == 5:
                cell.number_format = FMT_PCT

    # Tabla 2: Flujo de Caja Mes 1 a Mes 6
    r += 2
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=9)
    s2 = ws.cell(row=r, column=1, value="2. FLUJO DE CAJA ESTIMADO (MES 1 A MES 6)")
    s2.font = FONT_SEC_HDR
    s2.fill = FILL_NAVY
    s2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[r].height = 24

    r += 1
    ws.row_dimensions[r].height = 26
    h_flujo = ["Concepto de Caja", "Mes 1", "Mes 2", "Mes 3", "TOTAL 3 MESES", "Mes 4", "Mes 5", "Mes 6", "TOTAL 6 MESES"]
    for c, h in enumerate(h_flujo, start=1):
        cell = ws.cell(row=r, column=c, value=h)
        cell.font = FONT_EMERALD_HDR if c in (5, 9) else FONT_TBL_HDR
        cell.fill = FILL_EMERALD if c in (5, 9) else FILL_NAVY_MID
        cell.alignment = ALIGN_C
        cell.border = BORDER_CELL

    f_start = r + 1
    flujo_rows = [
        ("Etapa 1 · Logo y Paleta (50% + 50% en Mes 1)", f"={p_sh}!F{rows['logo']}", 0, 0, 0, 0, 0),
        ("Etapa 2 · Identidad Inicial IG (50% + 50% en Mes 1)", f"={p_sh}!F{rows['ig']}", 0, 0, 0, 0, 0),
        ("Etapa 3 · Sitio Web + Chatbot (50% Mes 1 / 50% Mes 2)", f"={p_sh}!G{rows['web']}", f"={p_sh}!H{rows['web']}", 0, 0, 0, 0),
        ("04 · Hosting y Gestión Anual (al publicar en Mes 2)", 0, f"={p_sh}!F{rows['hosting']}", 0, 0, 0, 0),
        ("Etapa 4 · Posteos Mensuales CM (desde Mes 3)", 0, 0, f"={p_sh}!F{rows['cm']}", f"={p_sh}!F{rows['cm']}", f"={p_sh}!F{rows['cm']}", f"={p_sh}!F{rows['cm']}"),
    ]
    for lbl, m1, m2, m3, m4, m5, m6 in flujo_rows:
        r += 1
        ws.row_dimensions[r].height = 22
        vals = [lbl, m1, m2, m3, f"=SUM(B{r}:D{r})", m4, m5, m6, f"=E{r}+SUM(F{r}:H{r})"]
        for c, v in enumerate(vals, start=1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.font = FONT_REGULAR
            cell.fill = FILL_GRAY if c in (5, 9) else FILL_WHITE
            cell.border = BORDER_CELL
            cell.alignment = ALIGN_L if c == 1 else ALIGN_R
            if c > 1:
                cell.number_format = FMT_ARS

    f_end = r
    r += 1
    r_tot = r
    ws.row_dimensions[r].height = 25
    vals_tot = [
        "TOTAL DESEMBOLSO MENSUAL",
        f"=SUM(B{f_start}:B{f_end})",
        f"=SUM(C{f_start}:C{f_end})",
        f"=SUM(D{f_start}:D{f_end})",
        f"=SUM(B{r_tot}:D{r_tot})",
        f"=SUM(F{f_start}:F{f_end})",
        f"=SUM(G{f_start}:G{f_end})",
        f"=SUM(H{f_start}:H{f_end})",
        f"=E{r_tot}+SUM(F{r_tot}:H{r_tot})",
    ]
    for c, v in enumerate(vals_tot, start=1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.font = FONT_BOLD
        cell.fill = FILL_EMERALD_SOFT
        cell.border = BORDER_SUBTOTAL
        cell.alignment = ALIGN_L if c == 1 else ALIGN_R
        if c > 1:
            cell.number_format = FMT_ARS

    r += 1
    ws.row_dimensions[r].height = 22
    vals_ac = [
        "Acumulado al cierre de cada mes",
        f"=B{r_tot}",
        f"=B{r}+C{r_tot}",
        f"=C{r}+D{r_tot}",
        f"=D{r}",
        f"=D{r}+F{r_tot}",
        f"=F{r}+G{r_tot}",
        f"=G{r}+H{r_tot}",
        f"=H{r}",
    ]
    for c, v in enumerate(vals_ac, start=1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.font = FONT_MUTED
        cell.fill = FILL_WHITE
        cell.border = BORDER_CELL
        cell.alignment = ALIGN_L if c == 1 else ALIGN_R
        if c > 1:
            cell.number_format = FMT_ARS

    ws.freeze_panes = "B6"
    set_col_widths(ws, {1: 44, 2: 16, 3: 16, 4: 16, 5: 17, 6: 15, 7: 15, 8: 15, 9: 17})
    setup_print(ws, landscape=True)


def build_sheet_control_interno(ws, rows: dict[str, int]) -> None:
    """Pestaña 03: Control interno de horas, tarifa efectiva y comparativa vs. ARDG PyME."""
    style_banner(
        ws,
        9,
        "CONTROL INTERNO — HORAS ESTIMADAS, TARIFA EFECTIVA Y BENCHMARK ARDG PyME",
        "Hoja de uso exclusivamente interno (no enviar al cliente) · Celdas amarillas editables",
    )

    ws["A4"] = "Valor hora de referencia interno (ARDG PyME):"
    ws["A4"].font = FONT_BOLD
    ws["A4"].fill = FILL_GRAY
    ws["A4"].alignment = ALIGN_L
    ws.merge_cells("A4:B4")
    ws["C4"] = 31000
    ws["C4"].font = FONT_INPUT
    ws["C4"].fill = FILL_INPUT
    ws["C4"].alignment = ALIGN_R
    ws["C4"].number_format = FMT_ARS
    ws.row_dimensions[4].height = 24
    for cc in range(1, 4):
        ws.cell(row=4, column=cc).border = BORDER_CELL

    headers = [
        "Servicio",
        "Precio Final\n(ARS)",
        "Ref. ARDG PyME\n(ARS)",
        "Dif. vs. ARDG\n(%)",
        "Horas Est.\n(Editable)",
        "Costo Ref.\nInterno (ARS)",
        "Tarifa Efectiva\n($/hora)",
        "Margen s/\nRef. Hora (%)",
        "Notas Internas",
    ]
    ws.row_dimensions[6].height = 28
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=6, column=c, value=h)
        cell.font = FONT_TBL_HDR
        cell.fill = FILL_NAVY
        cell.alignment = ALIGN_C
        cell.border = BORDER_CELL

    p_sh = "'01_Presupuesto_Por_Etapas'"
    items = [
        ("01 · Adaptación de Logo y Paleta de Colores", rows["logo"], 915000, 8, "Adaptación/rediseño de logo + paleta + manual INPI (ref. ARDG rediseño)"),
        ("02 · Identidad Inicial en Redes", rows["ig"], 122000, 8, "Incluye bio, destacadas y 3 posteos fijados"),
        ("03 · Armado de Sitio Web + Chatbot", rows["web"], 1000000, 22, "WordPress hasta 7 secciones + Chatbot + 2 rondas revisión"),
        ("04 · Hosting y Gestión Técnica (Anual)", rows["hosting"], 120000, 4, "Setup inicial + soporte técnico anual"),
    ]
    start_r = 7
    r = 6
    for lbl, src_r, ardg, hrs, note in items:
        r += 1
        ws.row_dimensions[r].height = 26
        vals = [
            lbl,
            f"={p_sh}!F{src_r}",
            ardg,
            f"=IF(C{r}>0,(B{r}-C{r})/C{r},0)",
            hrs,
            f"=E{r}*$C$4",
            f"=IF(E{r}>0,B{r}/E{r},0)",
            f"=IF(B{r}>0,(B{r}-F{r})/B{r},0)",
            note,
        ]
        for c, v in enumerate(vals, start=1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.border = BORDER_CELL
            if c in (3, 5):
                cell.fill = FILL_INPUT
                cell.font = FONT_INPUT
            else:
                cell.fill = FILL_WHITE
                cell.font = FONT_MUTED if c == 9 else FONT_REGULAR
            cell.alignment = ALIGN_L if c in (1, 9) else ALIGN_R
            if c in (2, 3, 6, 7):
                cell.number_format = FMT_ARS
            elif c in (4, 8):
                cell.number_format = FMT_PCT
            elif c == 5:
                cell.number_format = FMT_HRS

    end_r = r
    r += 1
    ws.row_dimensions[r].height = 26
    tot_vals = [
        "TOTAL ARRANQUE (Impl. + Hosting Anual)",
        f"=SUM(B{start_r}:B{end_r})",
        f"=SUM(C{start_r}:C{end_r})",
        f"=IF(C{r}>0,(B{r}-C{r})/C{r},0)",
        f"=SUM(E{start_r}:E{end_r})",
        f"=SUM(F{start_r}:F{end_r})",
        f"=IF(E{r}>0,B{r}/E{r},0)",
        f"=IF(B{r}>0,(B{r}-F{r})/B{r},0)",
        "Rentabilidad consolidada del proyecto inicial",
    ]
    for c, v in enumerate(tot_vals, start=1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.fill = FILL_EMERALD_SOFT
        cell.font = FONT_MUTED if c == 9 else FONT_BOLD
        cell.border = BORDER_SUBTOTAL
        cell.alignment = ALIGN_L if c in (1, 9) else ALIGN_R
        if c in (2, 3, 6, 7):
            cell.number_format = FMT_ARS
        elif c in (4, 8):
            cell.number_format = FMT_PCT
        elif c == 5:
            cell.number_format = FMT_HRS

    # Fila separada para CM Mensual
    r += 2
    ws.row_dimensions[r].height = 26
    cm_vals = [
        "05 · Posteos Mensuales (CM — Abono Mensual)",
        f"={p_sh}!F{rows['cm']}",
        457500,
        f"=IF(C{r}>0,(B{r}-C{r})/C{r},0)",
        12,
        f"=E{r}*$C$4",
        f"=IF(E{r}>0,B{r}/E{r},0)",
        f"=IF(B{r}>0,(B{r}-F{r})/B{r},0)",
        "4 posteos fijos + posteo por nuevo cliente/obra",
    ]
    for c, v in enumerate(cm_vals, start=1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.border = BORDER_SUBTOTAL
        if c in (3, 5):
            cell.fill = FILL_INPUT
            cell.font = FONT_INPUT
        else:
            cell.fill = FILL_BLUE_SOFT
            cell.font = FONT_MUTED if c == 9 else FONT_BOLD
        cell.alignment = ALIGN_L if c in (1, 9) else ALIGN_R
        if c in (2, 3, 6, 7):
            cell.number_format = FMT_ARS
        elif c in (4, 8):
            cell.number_format = FMT_PCT
        elif c == 5:
            cell.number_format = FMT_HRS

    ws.freeze_panes = "B7"
    set_col_widths(ws, {1: 38, 2: 16, 3: 17, 4: 14, 5: 14, 6: 17, 7: 16, 8: 15, 9: 38})
    setup_print(ws, landscape=True)


def build_sheet_condiciones(ws) -> None:
    """Pestaña 04: Condiciones comerciales del esquema secuencial 50%/50%."""
    style_banner(
        ws,
        4,
        "CONDICIONES COMERCIALES Y REGLAS DE AVANCE POR ETAPA",
        "ElectroCharge (@electrocharge.ar) · Propuesta por etapas 50% / 50%",
    )

    conds = [
        ("Modalidad 50% / 50% secuencial", "Cada etapa (Logo, Identidad en Redes, Sitio Web + Chatbot) se abona 50% al iniciar y 50% al finalizar y aprobar la entrega. Una vez saldada la etapa, se comienza inmediatamente con el siguiente proceso."),
        ("Adaptación de Logo y Paleta (INPI)", "La Etapa 1 ($150.000) contempla la adaptación y profesionalización del logo actual, paleta de colores y manual de uso básico apto para registro en el INPI en formatos vectoriales y raster."),
        ("Hosting y Gestión Técnica Anual", "El abono anual de $120.000 (equiv. $10.000/mes) cubre alojamiento, DNS, SSL, correos corporativos, backups y soporte técnico durante 12 meses. Se abona al publicar el Sitio Web."),
        ("Gestión Mensual de Redes (CM)", "El abono mensual de $350.000 comienza una vez finalizada la implementación inicial y se abona por adelantado del 1 al 5 de cada mes. Incluye 1 posteo semanal (4/mes) + publicación adicional por cada nuevo cliente/obra."),
        ("Revisiones incluidas", "El armado del Sitio Web + Chatbot incluye 2 rondas de revisión. Cambios estructurales adicionales fuera del alcance acordado se cotizan aparte."),
        ("Validez del presupuesto", "15 días corridos a partir de la fecha de envío."),
    ]

    ws.row_dimensions[4].height = 24
    ws.merge_cells("A4:D4")
    h = ws["A4"]
    h.value = "TÉRMINOS Y CONDICIONES DEL PRESUPUESTO"
    h.font = FONT_SEC_HDR
    h.fill = FILL_NAVY
    h.alignment = Alignment(horizontal="left", vertical="center", indent=1)

    r = 4
    for lbl, desc in conds:
        r += 1
        ws.row_dimensions[r].height = 42
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
        c1 = ws.cell(row=r, column=1, value=lbl)
        c2 = ws.cell(row=r, column=2, value=desc)
        c1.font = FONT_BOLD
        c1.fill = FILL_GRAY
        c1.alignment = ALIGN_L
        c1.border = BORDER_CELL
        c2.font = FONT_REGULAR
        c2.fill = FILL_WHITE
        c2.alignment = ALIGN_L
        for cc in range(2, 5):
            ws.cell(row=r, column=cc).border = BORDER_CELL

    set_col_widths(ws, {1: 30, 2: 34, 3: 34, 4: 34})
    setup_print(ws, landscape=True)


def main() -> None:
    wb = Workbook()
    ws_etapas = wb.active
    ws_etapas.title = "01_Presupuesto_Por_Etapas"
    ws_proy = wb.create_sheet("02_Proyeccion_Mensual")
    ws_int = wb.create_sheet("03_Control_Interno_Horas")
    ws_cond = wb.create_sheet("04_Condiciones_y_Alcance")

    ws_etapas.sheet_properties.tabColor = EMERALD
    ws_proy.sheet_properties.tabColor = BLUE_TECH
    ws_int.sheet_properties.tabColor = "F59E0B"
    ws_cond.sheet_properties.tabColor = NAVY

    rows = build_sheet_presupuesto_etapas(ws_etapas)
    build_sheet_proyeccion(ws_proy, rows)
    build_sheet_control_interno(ws_int, rows)
    build_sheet_condiciones(ws_cond)

    out_path = Path(__file__).resolve().parent / "ElectroCharge-Presupuesto.xlsx"
    wb.save(out_path)
    print(f"Excel generado exitosamente en: {out_path}")


if __name__ == "__main__":
    main()

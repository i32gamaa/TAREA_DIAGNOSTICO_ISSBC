# -*- coding: utf-8 -*-
from PyQt5.QtWidgets import (QMainWindow, QWidget, QLabel, QComboBox, QPushButton, QTextEdit, 
                             QVBoxLayout, QHBoxLayout, QGridLayout, QMessageBox, 
                             QTableWidget, QTableWidgetItem, QHeaderView, QFileDialog, 
                             QRadioButton, QGroupBox, QDialog, QAbstractItemView, QFrame)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QIcon

# =========================================================
# ESTILO GLOBAL PROFESIONAL (UI/UX)
# =========================================================
ESTILO_GLOBAL = """
QWidget {
    font-family: 'Segoe UI', 'Roboto', 'Helvetica Neue', sans-serif;
    font-size: 10pt;
    color: #2d3748;
}

QMainWindow, QDialog {
    background-color: #f0f2f5;
}

/* Cajas de agrupación (Paneles) */
QGroupBox {
    font-weight: bold;
    font-size: 11pt;
    color: #1a202c;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    margin-top: 20px;
    background-color: #ffffff;
}
QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 10px;
    left: 15px;
    color: #2b6cb0;
    background-color: transparent;
}

/* Textos e Inputs */
QLabel {
    font-weight: 500;
}
QComboBox, QTextEdit {
    background-color: #f8fafc;
    border: 1px solid #cbd5e0;
    border-radius: 5px;
    padding: 8px;
    color: #2d3748;
    selection-background-color: #3182ce;
}
QComboBox:focus, QTextEdit:focus {
    border: 1px solid #3182ce;
    background-color: #ffffff;
}
QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 25px;
    border-left: 1px solid #cbd5e0;
}

/* Botones Estándar */
QPushButton {
    background-color: #edf2f7;
    color: #4a5568;
    font-weight: bold;
    border: 1px solid #cbd5e0;
    border-radius: 6px;
    padding: 8px 16px;
}
QPushButton:hover {
    background-color: #e2e8f0;
    border: 1px solid #a0aec0;
    color: #2d3748;
}
QPushButton:pressed {
    background-color: #cbd5e0;
}
QPushButton:disabled {
    background-color: #f7fafc;
    color: #a0aec0;
    border: 1px solid #e2e8f0;
}

/* Botones de Acción Principal (Azul) */
QPushButton#btnAccion {
    background-color: #3182ce;
    color: white;
    border: none;
    font-size: 11pt;
    padding: 14px;
    border-radius: 6px;
}
QPushButton#btnAccion:hover {
    background-color: #2b6cb0;
}
QPushButton#btnAccion:disabled {
    background-color: #a0aec0;
}

/* Botones de Éxito (Verde) */
QPushButton#btnExito {
    background-color: #38a169;
    color: white;
    border: none;
}
QPushButton#btnExito:hover {
    background-color: #2f855a;
}
QPushButton#btnExito:disabled {
    background-color: #a0aec0;
}

/* Botones de Peligro (Rojo) */
QPushButton#btnPeligro {
    background-color: #e53e3e;
    color: white;
    border: none;
}
QPushButton#btnPeligro:hover {
    background-color: #c53030;
}

/* Tablas Modernas */
QTableWidget {
    background-color: #ffffff;
    alternate-background-color: #f7fafc;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    gridline-color: transparent;
    selection-background-color: #ebf8ff;
    selection-color: #2b6cb0;
}
QTableWidget::item {
    border-bottom: 1px solid #edf2f7;
    padding: 5px;
}
QHeaderView::section {
    background-color: #2c3e50;
    color: #ffffff;
    font-weight: bold;
    padding: 10px;
    border: none;
    border-right: 1px solid #34495e;
}
QTableCornerButton::section {
    background-color: #2c3e50;
}

/* Radio Buttons */
QRadioButton {
    spacing: 8px;
    font-weight: 500;
    color: #4a5568;
}

/* Barras de desplazamiento */
QScrollBar:vertical {
    border: none;
    background: #f0f2f5;
    width: 10px;
    margin: 0px;
}
QScrollBar::handle:vertical {
    background: #cbd5e0;
    min-height: 20px;
    border-radius: 5px;
}
QScrollBar::handle:vertical:hover {
    background: #a0aec0;
}
"""

# =========================================================
# VENTANAS SECUNDARIAS Y DIÁLOGOS
# =========================================================

class DialogoDetalleHipotesis(QDialog):
    """Ventana para mostrar el análisis profundo de una avería específica."""
    def __init__(self, parent, titulo, probabilidad, estado, detalle):
        super().__init__(parent)
        self.setStyleSheet(ESTILO_GLOBAL)
        self.setWindowTitle("Expediente Técnico de Diagnosis")
        self.setMinimumSize(600, 450)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(15)

        layout.addWidget(QLabel(f"<h2 style='color: #2b6cb0; margin: 0;'>{titulo}</h2>"))
        
        # Panel de info superior
        info_panel = QFrame()
        info_panel.setStyleSheet("background-color: #ebf8ff; border: 1px solid #bee3f8; border-radius: 6px; padding: 10px;")
        info_layout = QHBoxLayout(info_panel)
        info_layout.setContentsMargins(10, 10, 10, 10)
        info_layout.addWidget(QLabel(f"<b style='color:#2c5282;'>Probabilidad Computada:</b> {probabilidad}"))
        info_layout.addWidget(QLabel(f"<b style='color:#2c5282;'>Estado de la Hipótesis:</b> {estado}"))
        layout.addWidget(info_panel)
        
        layout.addWidget(QLabel("<b>Análisis Detallado y Componentes a Revisar:</b>"))
        txt = QTextEdit()
        txt.setReadOnly(True)
        txt.setText(str(detalle))
        txt.setStyleSheet("background-color: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 15px; font-size: 14px; line-height: 1.5;")
        layout.addWidget(txt)

        btn_layout = QHBoxLayout()
        btn_cerrar = QPushButton("Cerrar Expediente")
        btn_cerrar.setFixedWidth(250)
        btn_cerrar.clicked.connect(self.close)
        btn_layout.addStretch()
        btn_layout.addWidget(btn_cerrar)
        layout.addLayout(btn_layout)

class DialogoGestorPDF(QDialog):
    def __init__(self, parent, controlador):
        super().__init__(parent)
        self.ctrl = controlador
        self.setStyleSheet(ESTILO_GLOBAL)
        self.setWindowTitle("Gestor de Base de Conocimiento (Manuales Técnicos)")
        self.setMinimumSize(650, 450)
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        layout.addWidget(QLabel("<h3 style='color: #2c3e50; margin: 0;'>Repositorio de Documentación Técnica</h3>"))

        self.tabla_pdfs = QTableWidget(0, 3)
        self.tabla_pdfs.setHorizontalHeaderLabels(["Documento", "Ruta de Origen", "Tamaño"])
        self.tabla_pdfs.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.tabla_pdfs.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tabla_pdfs.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tabla_pdfs.setAlternatingRowColors(True)
        layout.addWidget(self.tabla_pdfs)

        btn_layout = QHBoxLayout()
        btn_add = QPushButton("Importar Manual (PDF)")
        btn_add.setObjectName("btnAccion")
        btn_add.clicked.connect(self.add_pdfs)
        
        btn_del = QPushButton("Eliminar Selección")
        btn_del.setObjectName("btnPeligro")
        btn_del.clicked.connect(self.del_pdfs)
        
        btn_vaciar = QPushButton("Purgar Base de Datos")
        btn_vaciar.clicked.connect(self.vaciar_pdfs)
        
        btn_layout.addWidget(btn_add)
        btn_layout.addWidget(btn_del)
        btn_layout.addWidget(btn_vaciar)
        layout.addLayout(btn_layout)
        self.refrescar_tabla()

    def refrescar_tabla(self):
        pdfs = self.ctrl.obtener_pdfs()
        self.tabla_pdfs.setRowCount(len(pdfs))
        for i, pdf in enumerate(pdfs):
            self.tabla_pdfs.setItem(i, 0, QTableWidgetItem(str(pdf['nombre'])))
            self.tabla_pdfs.setItem(i, 1, QTableWidgetItem(str(pdf['ruta'])))
            self.tabla_pdfs.setItem(i, 2, QTableWidgetItem(str(pdf['tamaño'])))

    def add_pdfs(self):
        rutas, _ = QFileDialog.getOpenFileNames(self, "Seleccionar PDFs", "", "PDF Files (*.pdf)")
        if rutas:
            self.ctrl.agregar_pdfs(rutas)
            self.refrescar_tabla()

    def del_pdfs(self):
        filas = list(set([item.row() for item in self.tabla_pdfs.selectedItems()]))
        if filas:
            self.ctrl.eliminar_pdfs(filas)
            self.refrescar_tabla()

    def vaciar_pdfs(self):
        self.ctrl.vaciar_pdfs()
        self.refrescar_tabla()

class DialogoDiagnostico(QDialog):
    def __init__(self, parent, diag_final, confianza, recomendacion):
        super().__init__(parent)
        self.setStyleSheet(ESTILO_GLOBAL)
        self.setWindowTitle("Reporte Técnico de Diagnosis Final")
        self.setMinimumSize(650, 550)
        
        # --- FIX APLICADO: Guardamos las variables para poder exportarlas luego ---
        self.diag_final = diag_final
        self.confianza = confianza
        self.recomendacion = recomendacion
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(15)
        
        # Header
        header = QLabel("<h2 style='color: #2c3e50; margin: 0;'>Dictamen Oficial de Diagnosis</h2>")
        header.setAlignment(Qt.AlignCenter)
        layout.addWidget(header)
        
        layout.addWidget(QLabel(f"<div style='background-color:#c6f6d5; color:#22543d; padding:8px; border-radius:5px; border:1px solid #9ae6b4;'><b>Nivel de Fiabilidad del Modelo:</b> {confianza}</div>"))
        
        layout.addWidget(QLabel("<b>Conclusión de la Inferencia:</b>"))
        diag_lbl = QTextEdit()
        diag_lbl.setReadOnly(True)
        diag_lbl.setText(diag_final)
        diag_lbl.setStyleSheet("background-color: #ffffff; padding: 10px; border-radius: 5px;")
        layout.addWidget(diag_lbl)
        
        layout.addWidget(QLabel("<b>Protocolo de Actuación Recomendado:</b>"))
        rec_lbl = QTextEdit()
        rec_lbl.setReadOnly(True)
        rec_lbl.setText(recomendacion)
        rec_lbl.setStyleSheet("background-color: #ffffff; padding: 10px; border-radius: 5px;")
        layout.addWidget(rec_lbl)
        
        btn_layout = QHBoxLayout()
        btn_exportar = QPushButton("Exportar Informe (TXT)")
        btn_exportar.setObjectName("btnAccion")
        btn_exportar.clicked.connect(self.exportar_txt)
        
        btn_cerrar = QPushButton("Cerrar")
        btn_cerrar.clicked.connect(self.close)
        
        btn_layout.addWidget(btn_exportar)
        btn_layout.addStretch()
        btn_layout.addWidget(btn_cerrar)
        layout.addLayout(btn_layout)

    def exportar_txt(self):
        ruta, _ = QFileDialog.getSaveFileName(self, "Exportar Informe", "informe_diagnosis.txt", "Text Files (*.txt)")
        if ruta:
            try:
                with open(ruta, 'w', encoding='utf-8') as f:
                    f.write("=== REPORTE TÉCNICO DE DIAGNOSIS ===\n\n")
                    f.write(f"DIAGNÓSTICO:\n{self.diag_final}\n\n")
                    f.write(f"FIABILIDAD: {self.confianza}\n\n")
                    f.write(f"RECOMENDACIONES:\n{self.recomendacion}\n")
                # El mensaje de éxito ahora se mostrará correctamente sin petar
                QMessageBox.information(self, "Exportación Exitosa", "El informe técnico se ha guardado correctamente en el sistema de archivos.")
            except Exception as e:
                QMessageBox.warning(self, "Error de E/S", str(e))

class DialogoJustificacion(QDialog):
    def __init__(self, parent, texto):
        super().__init__(parent)
        self.setStyleSheet(ESTILO_GLOBAL)
        self.setWindowTitle("Terminal Lógica: Traza del Razonamiento")
        self.setMinimumSize(700, 450)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        
        layout.addWidget(QLabel("<b>Log de Procesamiento del Sistema Experto:</b>"))
        
        txt = QTextEdit()
        txt.setReadOnly(True)
        # Aspecto de consola/terminal profesional oscura
        txt.setStyleSheet("""
            background-color: #1e1e1e; 
            color: #d4d4d4; 
            font-family: 'Consolas', 'Courier New', monospace; 
            font-size: 13px;
            padding: 15px;
            border-radius: 6px;
            border: 1px solid #000000;
        """)
        txt.setText(str(texto))
        layout.addWidget(txt)
        
        btn_cerrar = QPushButton("Cerrar Terminal")
        btn_cerrar.clicked.connect(self.close)
        layout.addWidget(btn_cerrar, alignment=Qt.AlignRight)

# =========================================================
# GESTIÓN MULTIHILO
# =========================================================
class HiloDiagnostico(QThread):
    resultado_listo = pyqtSignal(dict)

    def __init__(self, ctrl, selecciones, descripcion, modelo_ia, modo_web):
        super().__init__()
        self.ctrl = ctrl
        self.selecciones = selecciones
        self.descripcion = descripcion
        self.modelo_ia = modelo_ia
        self.modo_web = modo_web

    def run(self):
        resultado = self.ctrl.solicitar_diagnostico(
            self.selecciones, self.descripcion, self.modelo_ia, self.modo_web
        )
        self.resultado_listo.emit(resultado)

# =========================================================
# VENTANA PRINCIPAL
# =========================================================
class VentanaPrincipal(QMainWindow):
    def __init__(self, controlador):
        super().__init__()
        self.ctrl = controlador
        self.combos_dinamicos = {}
        self.configuracion = self.ctrl.obtener_parametros()
        self.aplicar_estilos()
        self.initUI()

    def aplicar_estilos(self):
        self.setStyleSheet(ESTILO_GLOBAL)

    def initUI(self):
        self.setWindowTitle(self.configuracion.get("titulo_app", "Plataforma de Diagnosis Automotriz Pro"))
        self.setMinimumSize(1150, 750)
        
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        
        # Layout principal con márgenes generosos
        layout_principal = QHBoxLayout(widget_central)
        layout_principal.setContentsMargins(25, 25, 25, 25)
        layout_principal.setSpacing(20)
        
        # --- PANEL IZQUIERDO ---
        panel_izquierdo = QVBoxLayout()
        panel_izquierdo.setSpacing(15)
        
        # Cabecera Panel Izquierdo
        panel_izquierdo.addWidget(QLabel("<h2 style='color: #2c3e50; margin-bottom: 0px;'>Configuración del Test</h2>"))
        
        gb_sintomas = QGroupBox("Parámetros de Entrada del Vehículo")
        layout_params = QGridLayout()
        layout_params.setContentsMargins(20, 25, 20, 20)
        layout_params.setVerticalSpacing(15)
        
        atributos = self.configuracion.get("atributos", {})
        fila = 0
        for nombre, valores in atributos.items():
            layout_params.addWidget(QLabel(f"{nombre}:"), fila, 0)
            combo = QComboBox()
            combo.addItems(valores)
            layout_params.addWidget(combo, fila, 1)
            self.combos_dinamicos[nombre] = combo
            fila += 1
            
        layout_params.addWidget(QLabel("Observaciones Adicionales:"), fila, 0, Qt.AlignTop)
        self.txt_descripcion = QTextEdit()
        self.txt_descripcion.setPlaceholderText("Describa ruidos metálicos, comportamiento del escape, testigos encendidos, etc.")
        self.txt_descripcion.setMaximumHeight(90)
        layout_params.addWidget(self.txt_descripcion, fila, 1)
        gb_sintomas.setLayout(layout_params)
        panel_izquierdo.addWidget(gb_sintomas)

        gb_llm = QGroupBox("Motor de Inferencia Lógica")
        layout_llm = QVBoxLayout()
        layout_llm.setContentsMargins(20, 25, 20, 20)
        layout_llm.setSpacing(12)
        
        layout_modelo_info = QHBoxLayout()
        layout_modelo_info.addWidget(QLabel("Módulo Inteligente Activo:"))
        self.combo_modelo_ia = QComboBox()
        # --- FIX APLICADO: Mostramos el motor correcto ---
        self.combo_modelo_ia.addItem("Llama-3 (8B - Motor Avanzado)")
        self.combo_modelo_ia.setEnabled(False)
        layout_modelo_info.addWidget(self.combo_modelo_ia)
        layout_llm.addLayout(layout_modelo_info)

        self.rb_local = QRadioButton("Inferencia Heurística Base (Solo LLM)")
        self.rb_local.setChecked(True)
        self.rb_web = QRadioButton("Conocimiento Aumentado (LLM + Manuales PDF)")
        layout_llm.addWidget(self.rb_local)
        layout_llm.addWidget(self.rb_web)
        gb_llm.setLayout(layout_llm)
        panel_izquierdo.addWidget(gb_llm)

        # Botonera Izquierda
        btn_layout_izq = QVBoxLayout()
        btn_layout_izq.setSpacing(10)
        
        self.btn_pdfs = QPushButton("Gestor de Base de Conocimiento (PDFs)")
        self.btn_pdfs.clicked.connect(self.abrir_gestor_pdfs)
        
        self.btn_evaluar = QPushButton("EJECUTAR ANÁLISIS DEL SISTEMA")
        self.btn_evaluar.setObjectName("btnAccion")
        self.btn_evaluar.clicked.connect(self.ejecutar_analisis_heuristico)
        
        btn_layout_izq.addWidget(self.btn_pdfs)
        btn_layout_izq.addWidget(self.btn_evaluar)
        panel_izquierdo.addLayout(btn_layout_izq)
        
        panel_izquierdo.addStretch()

        # --- PANEL DERECHO ---
        panel_derecho = QVBoxLayout()
        panel_derecho.setSpacing(15)
        
        panel_derecho.addWidget(QLabel("<h2 style='color: #2c3e50; margin-bottom: 0px;'>Monitor de Resultados</h2>"))
        panel_derecho.addWidget(QLabel("<p style='color: #718096;'>Clasificación Bayesiana de Hipótesis de Avería</p>"))
        
        self.tabla_hipotesis = QTableWidget(0, 3)
        self.tabla_hipotesis.setHorizontalHeaderLabels(["Defecto o Anomalía Detectada", "Probabilidad", "Gravedad / Estado"])
        self.tabla_hipotesis.setAlternatingRowColors(True)
        
        header = self.tabla_hipotesis.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setStretchLastSection(True)
        
        self.tabla_hipotesis.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tabla_hipotesis.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tabla_hipotesis.cellDoubleClicked.connect(self.ver_detalle_fila)
        
        panel_derecho.addWidget(self.tabla_hipotesis)
        panel_derecho.addWidget(QLabel("<small style='color: #4a5568;'><i>* Interacción: Haga <b>doble clic</b> en una fila para desplegar el expediente técnico profundo.</i></small>"))

        # Botonera Derecha
        layout_post = QHBoxLayout()
        layout_post.setContentsMargins(0, 10, 0, 0)
        
        self.btn_ver_diag = QPushButton("Generar Reporte Final")
        self.btn_ver_diag.setObjectName("btnExito")
        self.btn_ver_diag.setEnabled(False)
        self.btn_ver_diag.setMinimumHeight(45)
        self.btn_ver_diag.clicked.connect(self.abrir_diagnostico)
        
        self.btn_ver_just = QPushButton("Visualizar Traza Lógica")
        self.btn_ver_just.setEnabled(False)
        self.btn_ver_just.setMinimumHeight(45)
        self.btn_ver_just.clicked.connect(self.abrir_justificacion)

        layout_post.addWidget(self.btn_ver_diag)
        layout_post.addWidget(self.btn_ver_just)
        panel_derecho.addLayout(layout_post)

        layout_principal.addLayout(panel_izquierdo, 4)
        layout_principal.addLayout(panel_derecho, 6)

    def ejecutar_analisis_heuristico(self):
        self.btn_evaluar.setText("Procesando Telemetría e Inferencia... Espere")
        self.btn_evaluar.setEnabled(False)
        self.btn_evaluar.setStyleSheet("background-color: #d69e2e; color: white;")

        selecciones = {n: c.currentText() for n, c in self.combos_dinamicos.items() if c.currentText() != "Seleccione una opción..."}
        descripcion = self.txt_descripcion.toPlainText()
        modo_web = self.rb_web.isChecked()

        self.hilo = HiloDiagnostico(self.ctrl, selecciones, descripcion, "llama3", modo_web)
        self.hilo.resultado_listo.connect(self.mostrar_resultados)
        self.hilo.start()

    def mostrar_resultados(self, resultado):
        self.btn_evaluar.setText("EJECUTAR ANÁLISIS DEL SISTEMA")
        self.btn_evaluar.setEnabled(True)
        self.btn_evaluar.setStyleSheet("")

        hipotesis = resultado.get("hipotesis", [])
        self.tabla_hipotesis.setRowCount(len(hipotesis))
        for f, datos in enumerate(hipotesis):
            self.tabla_hipotesis.setItem(f, 0, QTableWidgetItem(str(datos[0])))
            
            item_prob = QTableWidgetItem(str(datos[1]))
            item_prob.setTextAlignment(Qt.AlignCenter)
            self.tabla_hipotesis.setItem(f, 1, item_prob)
            
            self.tabla_hipotesis.setItem(f, 2, QTableWidgetItem(str(datos[2])))

        self.btn_ver_diag.setEnabled(True)
        self.btn_ver_just.setEnabled(True)

    def ver_detalle_fila(self, fila, columna):
        res = self.ctrl.obtener_ultimo_resultado()
        if res and "hipotesis" in res:
            try:
                datos = res["hipotesis"][fila]
                titulo = datos[0]
                prob = datos[1]
                estado = datos[2]
                detalle = datos[3] if len(datos) > 3 else "No existen datos telemétricos adicionales para esta hipótesis."
                diag = DialogoDetalleHipotesis(self, titulo, prob, estado, detalle)
                diag.exec_()
            except: pass

    def abrir_diagnostico(self):
        res = self.ctrl.obtener_ultimo_resultado()
        if res:
            diag_f = res.get("diagnostico_final", "Anomalía no clasificada.")
            conf = res.get("confianza", "N/A")
            rec = res.get("recomendacion", "Requiere inspección física inmediata.")
            
            if isinstance(rec, dict): rec = "\n\n".join(f"• {v}" for v in rec.values())
            elif isinstance(rec, list): rec = "\n\n".join(f"• {i}" for i in rec)
            if isinstance(diag_f, list): diag_f = "\n".join(str(i) for i in diag_f)

            diag = DialogoDiagnostico(self, str(diag_f), str(conf), str(rec))
            diag.exec_()

    def abrir_justificacion(self):
        res = self.ctrl.obtener_ultimo_resultado()
        if res:
            diag = DialogoJustificacion(self, res["justificacion"])
            diag.exec_()

    def abrir_gestor_pdfs(self):
        diag = DialogoGestorPDF(self, self.ctrl)
        diag.exec_()
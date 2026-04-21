# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication
from controladorDiagnostico import ControladorDiagnostico
from vistaDiagnostico import VentanaPrincipal

if __name__ == '__main__':
    app = QApplication(sys.argv)
    
    # 1. Instanciamos el Controlador
    controlador = ControladorDiagnostico()
    
    # 2. Inyectamos el controlador en la Ventana Principal
    ventana = VentanaPrincipal(controlador)
    ventana.show()
    
    sys.exit(app.exec_())
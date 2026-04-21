# -*- coding: utf-8 -*-
from modeloDiagnostico import ModeloDiagnostico

class ControladorDiagnostico:
    def __init__(self):
        self.modelo = ModeloDiagnostico()

    def obtener_parametros(self): return self.modelo.cargar_configuracion_vista()
    def agregar_pdfs(self, rutas): return self.modelo.agregar_pdf(rutas)
    def eliminar_pdfs(self, indices): self.modelo.eliminar_pdf(indices)
    def vaciar_pdfs(self): self.modelo.vaciar_pdfs()
    def obtener_pdfs(self): return self.modelo.obtener_pdfs()
    def solicitar_diagnostico(self, selecciones, descripcion, modelo_llm, modo_web):
        return self.modelo.generar_diagnostico_llm(selecciones, descripcion, modelo_llm, modo_web)
    def obtener_ultimo_resultado(self):
        return self.modelo.ultimo_resultado_llm
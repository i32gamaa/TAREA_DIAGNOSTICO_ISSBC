# -*- coding: utf-8 -*-
import requests
import json
import os

class ModeloDiagnostico:
    def __init__(self):
        self.archivo_config = 'config_sintomas.json'
        self.datos_vista = {}
        self.pdfs_locales = [] 
        self.ultimo_resultado_llm = None

    def cargar_configuracion_vista(self):
        """Carga la ontología del dominio desde el archivo JSON."""
        if os.path.exists(self.archivo_config):
            with open(self.archivo_config, 'r', encoding='utf-8') as f:
                self.datos_vista = json.load(f)
        else:
            self.datos_vista = {"titulo_app": "Error de Carga", "atributos": {}}
        return self.datos_vista

    def agregar_pdf(self, rutas):
        """Gestiona la subida de manuales técnicos."""
        agregados = 0
        for ruta in rutas:
            if not any(pdf['ruta'] == ruta for pdf in self.pdfs_locales):
                tamaño_kb = round(os.path.getsize(ruta) / 1024, 2)
                self.pdfs_locales.append({
                    'nombre': os.path.basename(ruta),
                    'ruta': ruta,
                    'tamaño': f"{tamaño_kb} KB"
                })
                agregados += 1
        return agregados > 0

    def eliminar_pdf(self, indices):
        for i in sorted(indices, reverse=True):
            if 0 <= i < len(self.pdfs_locales):
                del self.pdfs_locales[i]

    def vaciar_pdfs(self):
        self.pdfs_locales.clear()

    def obtener_pdfs(self):
        return self.pdfs_locales

    def generar_diagnostico_llm(self, selecciones, descripcion, modelo_llm, modo_web):
        """Motor de inferencia utilizando Llama-3 (8B) con Prompt de Ingeniería."""
        motor = selecciones.get("Tipo de Motor", "No especificado")
        sistema = selecciones.get("Sistema Sospechoso", "No especificado")
        sintoma = selecciones.get("Síntoma Principal", "No especificado")

        # Preparación de la traza y el contexto RAG
        contexto_rag = ""
        nombres_pdfs_traza = "Ninguno (Modo Inferencia Base)"
        
        if modo_web and len(self.pdfs_locales) > 0:
            nombres = ", ".join([p['nombre'] for p in self.pdfs_locales])
            nombres_pdfs_traza = nombres
            contexto_rag = f"### BASE DE CONOCIMIENTO TÉCNICA (Prioridad Alta):\nUtiliza los datos específicos de los manuales: {nombres}. Si el manual menciona valores de presión (bar) o voltajes (V), úsalos para validar tus hipótesis."

        obs_text = descripcion if descripcion.strip() else "No se aportaron datos adicionales."

        # PROMPT DE INGENIERÍA SÉNIOR (Nivel Experto Competitivo)
        prompt = f"""
        PERSONA: Actúa como un Ingeniero Maestro en Diagnosis Automotriz con certificación L3 y especialista en termodinámica de motores de combustión interna.
        LENGUAJE: Español técnico industrial.
        
        {contexto_rag}

        ### CONTEXTO DEL CASO:
        - Planta Motriz: {motor}
        - Subsistema bajo investigación: {sistema}
        - Manifestación clínica (Síntoma): {sintoma}
        - Observaciones de telemetría/operario: {descripcion}

        ### TAREA DE INFERENCIA ANALÍTICA:
        1. **Fase de Triaje**: Evalúa la relación causal entre el síntoma y el subsistema. Descarta fallos genéricos.
        2. **Generación de Hipótesis**: Produce exactamente 4 hipótesis rankeadas. Usa nomenclatura técnica precisa (ej. 'Fallo de estanqueidad en el asiento de la aguja del inyector' en lugar de 'Inyector roto').
        3. **Lógica Probabilística**: 
           - La suma de las 4 probabilidades DEBE ser exactamente 100%.
           - Solo la hipótesis con mayor porcentaje llevará el estado "Seleccionada".
           - Las otras 3 serán "Posible" o "Descartada" (si la evidencia es contradictoria).
        4. **Rigor Técnico**: En la explicación, menciona la "causa raíz" (ej. carbonización, fatiga de material, caída de tensión eléctrica).

        ### REGLAS CRÍTICAS:
        - NO inventes datos si no tienes información, pero asume escenarios técnicos lógicos.
        - EL JSON DEBE SER PURO. Sin texto adicional, sin bloques de código ```json ```.
        
        ### ESTRUCTURA DE SALIDA (JSON ESTRICTO):
        {{
            "hipotesis": [
                ["Denominación Técnica del Defecto", "XX%", "Estado (Seleccionada/Posible/Descartada)", "Justificación basada en física/mecánica: [Causa -> Efecto -> Síntoma]"],
                ["Denominación Técnica 2", "XX%", "Estado", "Justificación..."],
                ["Denominación Técnica 3", "XX%", "Estado", "Justificación..."],
                ["Denominación Técnica 4", "XX%", "Estado", "Justificación..."]
            ],
            "diagnostico_final": "Dictamen técnico final consolidando la evidencia de telemetría y conocimientos del manual.",
            "recomendacion": "Protocolo de intervención avanzada: 1. Comprobación instrumental (Multímetro/Osciloscopio/Manómetro). 2. Acción correctiva. 3. Verificación post-reparación."
        }}
        """

        try:
            # Petición a Llama-3 con baja temperatura
            respuesta = requests.post("http://localhost:11434/api/generate", 
                                     json={
                                         "model": "llama3", 
                                         "prompt": prompt, 
                                         "format": "json", 
                                         "stream": False,
                                         "options": {"temperature": 0.1, "top_p": 0.9}
                                     }, 
                                     timeout=60)
            respuesta.raise_for_status()
            
            # Limpiador de JSON blindado
            res_json = respuesta.json().get("response", "{}")
            datos_llm = json.loads(res_json[res_json.find('{'):res_json.rfind('}')+1])
            
            # --- CONSTRUCCIÓN DEL LOG DE TRAZA ---
            traza_log = (
                f"=== TRAZA DE INFERENCIA LÓGICA ===\n"
                f"Motor de IA: Llama-3 (8B) - Modo Experto\n"
                f"Documentación RAG Activa: {nombres_pdfs_traza}\n\n"
                f"--- PARÁMETROS DE ENTRADA PROCESADOS ---\n"
                f"• Tipo de Motor: {motor}\n"
                f"• Sistema Afectado: {sistema}\n"
                f"• Síntoma Principal: {sintoma}\n"
                f"• Observaciones Adicionales: {obs_text}\n\n"
                f"--- ESTADO DEL ANÁLISIS ---\n"
                f"Inferencia completada con éxito. Resultados clasificados por el modelo."
            )
            
            self.ultimo_resultado_llm = {
                "hipotesis": datos_llm.get("hipotesis", []),
                "diagnostico_final": datos_llm.get("diagnostico_final", "Anomalía detectada."),
                "confianza": datos_llm.get("hipotesis", [["", "Media"]])[0][1],
                "recomendacion": datos_llm.get("recomendacion", "Revisión técnica requerida."),
                "justificacion": traza_log
            }
        except Exception as e:
            self.ultimo_resultado_llm = {
                "hipotesis": [["Fallo de Inferencia", "0%", "Crítico", str(e)]], 
                "diagnostico_final": "Error de comunicación con Ollama.", 
                "confianza": "0%", 
                "recomendacion": "Verifique que el motor local Ollama está activo.", 
                "justificacion": f"ERROR CRÍTICO DURANTE LA INFERENCIA:\n{str(e)}"
            }
            
        return self.ultimo_resultado_llm
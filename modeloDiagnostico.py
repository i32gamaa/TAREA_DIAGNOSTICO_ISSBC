# -*- coding: utf-8 -*-
import requests
import json
import os

# --- NUEVAS LIBRERÍAS PARA RAG PROFESIONAL ---
try:
    from langchain_community.document_loaders import PyPDFLoader
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from langchain_community.vectorstores import FAISS
    from langchain_community.embeddings import HuggingFaceEmbeddings
except ImportError:
    print("ADVERTENCIA: Faltan librerías de RAG. Ejecuta: pip install langchain langchain-community pypdf faiss-cpu sentence-transformers")

class ModeloDiagnostico:
    def __init__(self):
        self.archivo_config = 'config_sintomas.json'
        self.datos_vista = {}
        self.pdfs_locales = [] 
        self.ultimo_resultado_llm = None
        
        # INICIALIZACIÓN RAG: Cargamos el modelo matemático que entiende el texto (multilingüe para Español)
        try:
            self.embeddings = HuggingFaceEmbeddings(model_name="paraphrase-multilingual-MiniLM-L12-v2")
            self.vector_store = None
        except Exception as e:
            print(f"Error cargando motor de embeddings: {e}")
            self.embeddings = None
            self.vector_store = None

    def cargar_configuracion_vista(self):
        """Carga la ontología del dominio desde el archivo JSON."""
        if os.path.exists(self.archivo_config):
            with open(self.archivo_config, 'r', encoding='utf-8') as f:
                self.datos_vista = json.load(f)
        else:
            self.datos_vista = {"titulo_app": "Error de Carga", "atributos": {}}
        return self.datos_vista

    def agregar_pdf(self, rutas):
        """Gestiona la subida de manuales técnicos y procesa el texto para RAG."""
        agregados = 0
        nuevos_fragmentos = []
        
        for ruta in rutas:
            if not any(pdf['ruta'] == ruta for pdf in self.pdfs_locales):
                tamaño_kb = round(os.path.getsize(ruta) / 1024, 2)
                self.pdfs_locales.append({
                    'nombre': os.path.basename(ruta),
                    'ruta': ruta,
                    'tamaño': f"{tamaño_kb} KB"
                })
                agregados += 1
                
                # --- FASE 1 y 2 DEL RAG: INGESTA Y FRAGMENTACIÓN ---
                if self.embeddings:
                    try:
                        # 1. Leer el PDF real
                        loader = PyPDFLoader(ruta)
                        documentos = loader.load()
                        # 2. Cortarlo en trozos manejables (1000 caracteres) sin romper frases (200 solapamiento)
                        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
                        fragmentos = splitter.split_documents(documentos)
                        nuevos_fragmentos.extend(fragmentos)
                    except Exception as e:
                        print(f"Error procesando el PDF {ruta} para RAG: {e}")

        # --- FASE 3 DEL RAG: ALMACENAMIENTO VECTORIAL (Base de datos de conocimiento) ---
        if nuevos_fragmentos and self.embeddings:
            if self.vector_store is None:
                # Si es el primer PDF, creamos la BD vectorial
                self.vector_store = FAISS.from_documents(nuevos_fragmentos, self.embeddings)
            else:
                # Si ya hay PDFs, añadimos los nuevos fragmentos
                self.vector_store.add_documents(nuevos_fragmentos)
                
        return agregados > 0

    def eliminar_pdf(self, indices):
        """Elimina PDFs y reconstruye la base de datos vectorial para mantener consistencia."""
        for i in sorted(indices, reverse=True):
            if 0 <= i < len(self.pdfs_locales):
                del self.pdfs_locales[i]
        self._reconstruir_vector_store()

    def vaciar_pdfs(self):
        self.pdfs_locales.clear()
        self.vector_store = None

    def obtener_pdfs(self):
        return self.pdfs_locales

    def _reconstruir_vector_store(self):
        """Método interno para recalcular el conocimiento si se borra un manual."""
        self.vector_store = None
        if not self.pdfs_locales or not self.embeddings: return
        
        fragmentos_totales = []
        for pdf in self.pdfs_locales:
            try:
                loader = PyPDFLoader(pdf['ruta'])
                docs = loader.load()
                splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
                fragmentos_totales.extend(splitter.split_documents(docs))
            except: pass
            
        if fragmentos_totales:
            self.vector_store = FAISS.from_documents(fragmentos_totales, self.embeddings)

    def generar_diagnostico_llm(self, selecciones, descripcion, modelo_llm, modo_web):
        """Motor de inferencia utilizando Ollama con RAG Activo."""
        motor = selecciones.get("Tipo de Motor", "No especificado")
        sistema = selecciones.get("Sistema Sospechoso", "No especificado")
        sintoma = selecciones.get("Síntoma Principal", "No especificado")
        obs_text = descripcion if descripcion.strip() else "No se aportaron datos adicionales."

        # Preparación de la traza y el contexto RAG
        contexto_rag = ""
        nombres_pdfs_traza = "Ninguno (Modo Inferencia Base)"
        
        if modo_web and len(self.pdfs_locales) > 0:
            nombres = ", ".join([p['nombre'] for p in self.pdfs_locales])
            nombres_pdfs_traza = nombres
            
            # --- FASE 4 DEL RAG: RECUPERACIÓN (RETRIEVAL SEMÁNTICO) ---
            if self.vector_store:
                # Creamos una consulta basada en la avería real del usuario
                query_busqueda = f"Avería sistema {sistema} motor {motor}. Síntoma: {sintoma}. {descripcion}"
                
                # Buscamos en los PDFs los 4 fragmentos matemáticamente más parecidos a la avería
                fragmentos_recuperados = self.vector_store.similarity_search(query_busqueda, k=4)
                
                # Formateamos los fragmentos encontrados
                texto_manuales = "\n\n".join([f"- Documento Pág {doc.metadata.get('page','?')}: {doc.page_content}" for doc in fragmentos_recuperados])
                
                # Inyectamos los fragmentos reales en el prompt de la IA
                contexto_rag = f"### BASE DE CONOCIMIENTO TÉCNICA RECUPERADA (RAG):\nBasa tu diagnóstico en la siguiente información oficial extraída de los manuales en este momento:\n{texto_manuales}\n"
            else:
                contexto_rag = f"### BASE DE CONOCIMIENTO TÉCNICA:\nSe indicaron manuales pero hubo un error leyendo el texto."

        # PROMPT DE INGENIERÍA
        prompt = f"""
        {contexto_rag}

        ### CONTEXTO DEL CASO REPORTADO:
        - Planta Motriz: {motor}
        - Subsistema bajo investigación: {sistema}
        - Manifestación clínica (Síntoma): {sintoma}
        - Observaciones de telemetría/operario: {obs_text}
        """

        try:
            # Nota: Asegúrate de usar el modelo correcto que configuraste (ej. "llama3" o "Mecanico")
            respuesta = requests.post("http://localhost:11434/api/generate", 
                                     json={
                                         "model": "Mecanico", 
                                         "prompt": prompt, 
                                         "format": "json", 
                                         "stream": False,
                                         "options": {"temperature": 0.1, "top_p": 0.9}
                                     }, 
                                     timeout=120)  # Aumentamos timeout por si el RAG añade mucho texto
            respuesta.raise_for_status()
            
            res_json = respuesta.json().get("response", "{}")
            datos_llm = json.loads(res_json[res_json.find('{'):res_json.rfind('}')+1])
            
            # Construcción del log
            traza_log = (
                f"=== TRAZA DE INFERENCIA LÓGICA Y RAG ===\n"
                f"Documentos analizados: {nombres_pdfs_traza}\n"
                f"{'Búsqueda semántica ejecutada con éxito en Vector Store.' if self.vector_store and modo_web else 'Sin RAG activo.'}\n\n"
                f"--- PARÁMETROS PROCESADOS ---\n"
                f"• Motor: {motor} | Sistema: {sistema}\n"
                f"• Síntoma: {sintoma}\n\n"
                f"--- ESTADO DEL ANÁLISIS ---\n"
                f"Inferencia completada con éxito."
            )
            
            self.ultimo_resultado_llm = {
                "hipotesis": datos_llm.get("hipotesis", []),
                "diagnostico_final": datos_llm.get("diagnostico_final", "Anomalía detectada."),
                "confianza": datos_llm.get("hipotesis", [["", "Media"]])[0][1] if datos_llm.get("hipotesis") else "N/A",
                "recomendacion": datos_llm.get("recomendacion", "Revisión técnica requerida."),
                "justificacion": traza_log
            }
        except Exception as e:
            self.ultimo_resultado_llm = {
                "hipotesis": [["Fallo de Inferencia", "0%", "Crítico", str(e)]], 
                "diagnostico_final": "Error de comunicación con Ollama.", 
                "confianza": "0%", 
                "recomendacion": "Verifique el motor local.", 
                "justificacion": str(e)
            }
            
        return self.ultimo_resultado_llm
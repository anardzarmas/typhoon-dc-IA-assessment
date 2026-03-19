import streamlit as st
from fpdf import FPDF
from datetime import date
import os

# --- Configuración de la página ---
st.set_page_config(page_title="Assessment: Data Center IA", layout="wide")

st.title("Formulario de Evaluación: Data Center IA")
st.subheader("Partner de Cisco: Typhoon Technology")
st.write("Complete este cuestionario de descubrimiento para mapear la estrategia de trabajo híbrido, infraestructura y preparación de datos para Inteligencia Artificial.")

# --- SECCIÓN 1: Información General del Proyecto ---
st.header("1. Información General del Proyecto")
col1, col2 = st.columns(2)

with col1:
    empresa = st.text_input("Nombre de la empresa")
    contacto = st.text_input("Contacto principal")
    correo = st.text_input("Correo electrónico")
    puesto = st.text_input("Puesto")

with col2:
    am_cisco = st.text_input("AM de Cisco")
    resp_best = st.text_input("Resp de Best")
    fecha = st.date_input("Fecha de evaluación", date.today())
    vertical = st.selectbox("Vertical de negocio", 
                            ["Finanzas", "Salud", "Retail", "Manufactura", "Educación", "Gobierno", "Tecnología", "Otro"])

# --- DICCIONARIO DE PREGUNTAS OPTIMIZADAS (Desplegables + Ejemplos) ---
PREGUNTAS_DISCOVERY = {
    "A. IA: Perfil del Cliente y Necesidades del Negocio": [
        {
            "pregunta": "¿Cuáles son las prioridades de su organización y los resultados deseados relacionados con Gen AI?",
            "opciones": ["Seleccione", "Eficiencia operativa", "Mejora de experiencia del cliente", "Generación de nuevos ingresos", "Reducción de riesgos/costos", "Aún en exploración"],
            "placeholder": "Ej. Buscan automatizar el área de atención al cliente con un chatbot avanzado para reducir el tiempo de respuesta."
        },
        {
            "pregunta": "¿Qué resultados esperamos que la IA ofrezca (Automatización, Aceleración, Adopción, Aumento)?",
            "opciones": ["Seleccione", "Automatización de tareas repetitivas", "Aceleración de procesos creativos/desarrollo", "Aumento de capacidades analíticas", "Múltiples resultados"],
            "placeholder": "Ej. Reducir el tiempo de análisis de datos financieros en un 50% mensual."
        },
        {
            "pregunta": "¿Cómo describiría la preparación de su organización para adoptar Gen AI (madurez según el modelo de Gartner)?",
            "opciones": ["Seleccione", "Nivel 1: Conciencia (Explorando)", "Nivel 2: Activo (Pilotos)", "Nivel 3: Operativo (En producción)", "Nivel 4: Sistemático", "Nivel 5: Transformacional"],
            "placeholder": "Ej. Actualmente tienen 2 pilotos corriendo en nube pública, pero buscan traerlos on-premise por costos."
        },
        {
            "pregunta": "¿Existe ya un proyecto de IA definido? De ser así, ¿cuál es el caso de uso?",
            "opciones": ["Seleccione", "Sí, caso de uso en producción", "Sí, en fase de prueba de concepto (PoC)", "No, buscando casos de uso", "No aplica"],
            "placeholder": "Ej. Sí, generación de código automatizado para desarrolladores internos y analítica de fraude."
        },
        {
            "pregunta": "¿Cuáles son los principales desafíos comerciales o resultados definidos (Presupuesto, Autoridad, Necesidad, Tiempo)?",
            "opciones": ["Seleccione", "Falta de presupuesto definido", "Falta de conocimiento técnico", "Problemas de seguridad/privacidad", "Infraestructura insuficiente", "Alineación directiva"],
            "placeholder": "Ej. Tienen el presupuesto ($500k) pero el CISO aún no aprueba la arquitectura de seguridad..."
        },
        {
            "pregunta": "¿Cómo se medirá el éxito? (KPIs de negocio y/o técnicos)",
            "opciones": ["Seleccione", "Reducción de costos", "Incremento de productividad", "Mejora de latencia/rendimiento", "Satisfacción del usuario", "Por definir"],
            "placeholder": "Ej. Medirán el ROI comercial y la latencia de inferencia de red (buscan menos de 5ms)."
        }
    ],
    "B. IA: Descubrimiento del Data Center": [
        {
            "pregunta": "Describa su entorno de infraestructura de hardware actual y su capacidad para soportar cargas de trabajo específicas de IA.",
            "opciones": ["Seleccione", "Altamente capacitado (GPUs, Red Lossless)", "Capacidad media (Servidores estándar, red tradicional)", "Obsoleto/Inadecuado para IA", "100% Cloud (buscando repatriar)"],
            "placeholder": "Ej. Tienen servidores Blade antiguos sin GPUs y switches Core de hace 7 años que no soportan RoCEv2."
        },
        {
            "pregunta": "Describa sus capacidades actuales de Operaciones de Día 1 y 2 para la gestión de la infraestructura del Data Center.",
            "opciones": ["Seleccione", "Altamente automatizado (Infra as Code)", "Gestión centralizada (Controladores/SDN)", "Manual (CLI/Scripts básicos)", "Tercerizado (Servicios Administrados)"],
            "placeholder": "Ej. Utilizan Ansible de forma básica, pero los switches se configuran uno por uno por consola CLI."
        },
        {
            "pregunta": "¿Cómo se manejan las actualizaciones de firmware, parches y despliegues de SO en el entorno? ¿Esto soporta cargas de IA?",
            "opciones": ["Seleccione", "Proceso automatizado sin disrupción", "Proceso manual con ventanas de mantenimiento", "Despliegues reactivos", "No definido"],
            "placeholder": "Ej. Tienen ventanas de mantenimiento trimestrales de 6 horas, lo cual afectaría el entrenamiento de IA."
        },
        {
            "pregunta": "¿Qué herramientas de seguridad se utilizan y son aplicables para cargas de IA? (Protección de modelos, guardrails, alucinaciones, etc.)",
            "opciones": ["Seleccione", "Seguridad integral específica para IA", "Microsegmentación y Zero Trust", "Seguridad perimetral tradicional (Firewalls)", "Sin seguridad aplicada a cargas internas"],
            "placeholder": "Ej. Solo tienen Firewalls de borde, el tráfico este-oeste (GPU a GPU) no está segmentado ni protegido."
        },
        {
            "pregunta": "Describa la gestión actual de la infraestructura. ¿Qué herramientas existen para monitoreo/observabilidad y se extienden a la IA?",
            "opciones": ["Seleccione", "Observabilidad Full-Stack (App a Red)", "Monitoreo de red tradicional (SNMP/Netflow)", "Monitoreo básico/aislado", "Ciego a nivel de aplicación"],
            "placeholder": "Ej. Usan SolarWinds para up/down, pero no pueden detectar micro-ráfagas (microbursts) de tráfico."
        }
    ],
    "C. IA: Descubrimiento de IA Generativa (Gen AI)": [
        {
            "pregunta": "¿Qué categoría describe mejor su interés? (Agentes Virtuales, Análisis de Datos, Creación de Contenido)",
            "opciones": ["Seleccione", "Agentes Virtuales / Chatbots", "Análisis de Datos / Insights", "Creación de Contenido / Copilotos", "Codificación Asistida", "Múltiples"],
            "placeholder": "Ej. Su principal interés es implementar un sistema RAG (Retrieval-Augmented Generation) para soporte técnico interno."
        },
        {
            "pregunta": "¿Qué modelos de Gen AI utiliza o planea utilizar su organización? ¿Cuáles son los parámetros del modelo y el soporte deseado?",
            "opciones": ["Seleccione", "Modelos Open Source (Llama, Mistral)", "Modelos Comerciales (OpenAI, Anthropic)", "Modelos entrenados desde cero (Custom)", "Por definir"],
            "placeholder": "Ej. Planean usar Llama 3 (70B) On-Premise para asegurar que sus datos de manufactura no salgan a internet."
        },
        {
            "pregunta": "¿Qué infraestructura de TI se utiliza para construir, entrenar, alojar o ejecutar estos modelos?",
            "opciones": ["Seleccione", "Nube pública (AWS, Azure, GCP)", "Data Center On-Premise", "Entorno Híbrido", "Edge Computing"],
            "placeholder": "Ej. Actualmente pagan inferencia en AWS, pero los costos se dispararon un 300% el último trimestre."
        },
        {
            "pregunta": "¿Cómo describiría la capacidad actual para aprovechar los datos empresariales dentro de los modelos o proyectos de Gen AI?",
            "opciones": ["Seleccione", "Alta (Datos estructurados, ecosistema unificado)", "Media (Procesos en desarrollo)", "Baja (Silos de datos, difícil acceso)", "Nula"],
            "placeholder": "Ej. Tienen bases de datos muy robustas pero están en silos, lo que dificulta conectarlas al LLM."
        },
        {
            "pregunta": "¿Cuáles son las principales fuentes de datos para IA? ¿Quién es el propietario y responsable?",
            "opciones": ["Seleccione", "Bases de datos relacionales internas", "Documentos no estructurados (PDFs, Word)", "Datos de clientes/CRM", "Data Lakes / Múltiples fuentes"],
            "placeholder": "Ej. Bases SQL y un servidor de archivos con miles de PDFs históricos. El dueño es el área de Operaciones."
        },
        {
            "pregunta": "Describa los datos y su almacenamiento (estructurados, etiquetados, normalizados). ¿Con qué frecuencia se actualizan?",
            "opciones": ["Seleccione", "Estructurados y limpios (Tiempo real/Diario)", "Semi-estructurados (Actualización semanal)", "No estructurados y sin limpiar", "Desconocido"],
            "placeholder": "Ej. Son datos desestructurados que cambian cada hora, alojados en un almacenamiento Flash NAS."
        },
        {
            "pregunta": "¿Cómo se utilizan los datos empresariales (clientes, empleados, operativos)? ¿Tienen el apoyo de los stakeholders?",
            "opciones": ["Seleccione", "Uso interno para eficiencia (Fuerte apoyo)", "Uso externo para clientes (Apoyo parcial)", "Uso mixto", "Falta alineación de stakeholders"],
            "placeholder": "Ej. Recursos Humanos apoya usar datos de empleados para el bot, pero Legal aún está revisando los riesgos."
        },
        {
            "pregunta": "¿Existen requisitos de cumplimiento normativo sobre los tipos de datos en uso para proyectos de Gen AI?",
            "opciones": ["Seleccione", "Altamente regulado (Finanzas/Salud)", "Regulación moderada (Privacidad general)", "Baja regulación", "Por investigar"],
            "placeholder": "Ej. Al ser entidad bancaria, están estrictamente sujetos a regulaciones de la CNBV y PCI-DSS."
        }
    ],
    "D. IA Datos: Gobernanza": [
        {
            "pregunta": "¿Cómo integrará datos de diferentes fuentes para asegurar la interoperabilidad y cómo asegurará la integridad de los datos?",
            "opciones": ["Seleccione", "ETL robusto y Data Fabric", "Scripts manuales y APIs", "Plataformas de integración estándar", "Aún no definido"],
            "placeholder": "Ej. Desarrollarán pipelines de Python y APIs dedicadas, pero temen cuellos de botella en la red."
        },
        {
            "pregunta": "¿Cómo rastrea el linaje de los datos y asegura la trazabilidad desde el origen hasta el destino?",
            "opciones": ["Seleccione", "Herramientas de gobierno automáticas", "Documentación manual", "No hay trazabilidad actual", "Planificado a futuro"],
            "placeholder": "Ej. Actualmente se lleva registro manual en Excel, buscan automatizar este proceso."
        },
        {
            "pregunta": "¿Qué herramientas o plataformas se utilizan para gestionar la gobernanza de datos en su organización?",
            "opciones": ["Seleccione", "Plataformas Enterprise (Collibra, Informatica)", "Herramientas nativas de la nube", "Comités internos / Documentos", "Ninguna"],
            "placeholder": "Ej. Dependen de políticas en papel y un comité mensual que aprueba los flujos de datos."
        },
        {
            "pregunta": "¿Quién es el líder (champion) de esta iniciativa y qué stakeholders están alineados en prácticas de gobernanza, privacidad y seguridad?",
            "opciones": ["Seleccione", "CDO/CIO y equipo de Seguridad", "Línea de negocio (Ventas/Operaciones)", "TI/Infraestructura solamente", "Falta liderazgo claro"],
            "placeholder": "Ej. El proyecto es impulsado por la Dirección General, y TI está ejecutando la visión tecnológica."
        },
        {
            "pregunta": "¿Cómo asegura la comunicación transparente de los hallazgos de datos y resultados de IA a perfiles no técnicos?",
            "opciones": ["Seleccione", "Dashboards interactivos (PowerBI, Tableau)", "Reportes estáticos/Presentaciones", "Reuniones periódicas", "No hay proceso establecido"],
            "placeholder": "Ej. Crearán tableros de PowerBI ejecutivos para demostrar la efectividad del modelo de IA a la junta."
        }
    ],
    "E. IA Datos: Ciclo de Vida, Privacidad y Seguridad": [
        {
            "pregunta": "¿Cuáles son sus políticas de retención de datos y cómo gestiona el archivo, la eliminación y el versionado?",
            "opciones": ["Seleccione", "Políticas automatizadas estrictas", "Políticas manuales", "Sin políticas claras", "Depende de la unidad de negocio"],
            "placeholder": "Ej. Se retienen los logs y datos de entrenamiento por 5 años, luego pasan a almacenamiento en cinta."
        },
        {
            "pregunta": "¿Qué contingencias, planes de recuperación y copias de seguridad de datos aplicará?",
            "opciones": ["Seleccione", "DRP completo (RPO/RTO cercano a cero)", "Backups diarios", "Backups periódicos básicos", "Sin DRP para el cluster de IA"],
            "placeholder": "Ej. Tienen replicación síncrona a un sitio secundario, necesitan que la red garantice baja latencia entre sitios."
        },
        {
            "pregunta": "¿Las fuentes de datos cumplen con las leyes de privacidad relevantes (GDPR, CCPA, HIPAA, etc.) y de soberanía de datos?",
            "opciones": ["Seleccione", "Cumplimiento total (Auditado)", "Cumplimiento parcial (En revisión)", "Preocupaciones de soberanía", "No aplica / Desconocido"],
            "placeholder": "Ej. Los datos de pacientes no pueden salir de sus instalaciones, obligándolos a una nube privada de IA."
        },
        {
            "pregunta": "¿Qué consideraciones éticas incorpora y qué pasos toma para mitigar sesgos en los datos o manejar datos sensibles?",
            "opciones": ["Seleccione", "Comité de ética y anonimización de datos", "Pruebas de sesgo en modelos", "Solo anonimización básica", "Sin estrategia definida"],
            "placeholder": "Ej. Implementan scripts para ofuscar (masking) nombres y números de tarjetas de crédito antes del entrenamiento."
        },
        {
            "pregunta": "¿Dónde almacena los datos y cómo asegura la transferencia (red, nube, on-premise, edge)?",
            "opciones": ["Seleccione", "All-Flash On-Premise (Red 100G/400G)", "Almacenamiento Híbrido", "Nube Pública", "Dispositivos Edge"],
            "placeholder": "Ej. Almacenamiento NVMe On-Premise. Buscan fabric a 400G para no saturar los enlaces al procesar petabytes de datos."
        },
        {
            "pregunta": "¿Cómo cifra los datos en reposo y en tránsito, y qué controles previenen el acceso no autorizado?",
            "opciones": ["Seleccione", "Cifrado HW (MACsec) y reposo (AES-256)", "Solo cifrado en reposo", "Solo cifrado perimetral (IPsec/SSL)", "Sin cifrado interno"],
            "placeholder": "Ej. Interesados en habilitar cifrado a velocidad de línea (MACsec) en los switches Leaf para proteger el clúster GPU."
        }
    ],
    "F. IA Datos: Transformación, Pruebas y Validación": [
        {
            "pregunta": "¿Quién es el propietario del proceso de transformación de datos y cómo procesa los datos para casos de uso de IA?",
            "opciones": ["Seleccione", "Equipo de Data Engineering dedicado", "Científicos de datos", "TI / Operaciones", "Tercerizado"],
            "placeholder": "Ej. Un equipo interno de 5 Ingenieros de Datos se encarga de estructurar la información en bases vectoriales."
        },
        {
            "pregunta": "¿Cómo optimiza los procesos de transformación para rendimiento y escalabilidad sin introducir errores o sesgos?",
            "opciones": ["Seleccione", "Pipelines automatizados y escalables (Kubernetes)", "Procesos Batch programados", "Transformación manual ad-hoc", "Por definir"],
            "placeholder": "Ej. Usan contenedores Docker y orquestación con Kubernetes, necesitan la red lista para microservicios CNI."
        },
        {
            "pregunta": "¿Qué hipótesis impulsa este proyecto de IA y qué preguntas específicas o suposiciones está probando?",
            "opciones": ["Seleccione", "Mejora de eficiencia vs métodos tradicionales", "Descubrimiento de nuevos patrones de datos", "Aceptación de usuarios", "Demostrar viabilidad técnica"],
            "placeholder": "Ej. Hipótesis: La herramienta de Gen AI reducirá en un 35% el tiempo de investigación jurídica."
        },
        {
            "pregunta": "¿Cómo medirá el éxito o validará los resultados (herramientas para cumplimiento, seguridad, calidad y rendimiento del modelo)?",
            "opciones": ["Seleccione", "Métricas MLOps y monitoreo continuo", "Validación manual (Human in the loop)", "Métricas de negocio básicas", "No hay herramientas definidas"],
            "placeholder": "Ej. Validarán usando la plataforma MLflow y encuestas de calidad a los usuarios beta."
        }
    ]
}

# --- SECCIÓN 2: Dominios de Evaluación ---
st.header("2. Dominios de Evaluación de Descubrimiento")
st.write("Expanda cada sección para documentar la situación actual. Seleccione una opción rápida y agregue comentarios de contexto si es necesario.")

respuestas = {}

# Generación dinámica de la interfaz con Dropdowns + Text Areas
for seccion, lista_q in PREGUNTAS_DISCOVERY.items():
    with st.expander(seccion):
        respuestas[seccion] = []
        for i, q_dict in enumerate(lista_q):
            st.markdown(f"**{q_dict['pregunta']}**")
            
            # Selector de opción rápida
            sel_val = st.selectbox(
                "Seleccione una opción:", 
                q_dict['opciones'], 
                key=f"sel_{seccion[:2]}_{i}",
                label_visibility="collapsed"
            )
            
            # Área de texto para detalles guiados por placeholder
            txt_val = st.text_area(
                "Comentarios adicionales:", 
                key=f"txt_{seccion[:2]}_{i}", 
                placeholder=q_dict['placeholder'], 
                height=68,
                label_visibility="collapsed"
            )
            
            # Formatear la respuesta combinada si el usuario interactuó
            resp_final = ""
            if sel_val != "Seleccione":
                resp_final += f"Selección: {sel_val}\n"
            if txt_val.strip():
                resp_final += f"Comentarios: {txt_val.strip()}"
                
            respuestas[seccion].append((q_dict['pregunta'], resp_final))
            
            st.divider() # Línea divisoria entre preguntas

# --- SECCIÓN 3: Información Estratégica (BANT Clásico) ---
st.header("3. Información Estratégica General")
st.write("Calificación de la oportunidad comercial a nivel macro.")

col_bant1, col_bant2 = st.columns(2)
with col_bant1:
    bant_reto = st.selectbox("¿Cuál es el reto principal tecnológico?", 
                             ["Seleccione", "Infraestructura para Gen AI", "Modernización de Data Center", "Seguridad y Gobernanza de Datos", "Múltiples retos"])
    bant_presupuesto = st.selectbox("Presupuesto", 
                                    ["Seleccione", "Sí, presupuesto aprobado", "En proceso de aprobación", "Sin presupuesto asignado aún"])
with col_bant2:
    bant_tiempo = st.selectbox("Tiempo de implementación esperado", 
                               ["Seleccione", "0 a 3 meses", "3 a 6 meses", "6 a 12 meses", "Más de 12 meses"])
    bant_comp = st.selectbox("Plataformas evaluadas (Competencia principal)", 
                             ["Seleccione", "Arista / NVIDIA (Data Center)", "HP / Dell (Cómputo)", "Juniper Networks", "Solo Cisco", "Múltiples / Otras"])

bant_notas = st.text_area("Detalles adicionales de la estrategia comercial", 
                          placeholder="Ej. El cliente busca implementar un clúster de GPU en Q3...")

# --- LÓGICA DE RECOMENDACIÓN DE PRODUCTOS (Solo DC & AI) ---
def generar_recomendaciones():
    recomendaciones = [
        "- **Infraestructura de Data Center para IA (Cisco Nexus & UCS):** Para soportar los modelos de Gen AI mencionados y el ciclo de vida de los datos, sugerimos una arquitectura de red sin pérdida basada en Cisco Nexus 9000 (soportando RoCEv2, PFC) y servidores Cisco UCS Serie X optimizados para aceleración por GPU.",
        "- **Visibilidad y Operaciones (Nexus Dashboard):** Habilitar telemetría avanzada y resolución proactiva de problemas para asegurar que la red del Data Center escale eficientemente conforme crecen los consumos de datos de IA.",
        "- **Seguridad y Gobernanza de Datos (Secure Workload & MACsec):** Para proteger los datos sensibles de entrenamiento y cumplir con normativas, recomendamos implementar políticas de Zero-Trust, microsegmentación de cargas de IA (Tetration) y cifrado de hardware en tránsito para cargas críticas."
    ]
    return recomendaciones

# --- GENERACIÓN DE PDF DINÁMICA ---
def crear_pdf(empresa, contacto, correo, puesto, am_cisco, resp_best, fecha, vertical, bant_reto, bant_presupuesto, bant_tiempo, bant_comp, bant_notas, dict_respuestas, recomendaciones):
    pdf = FPDF()
    pdf.add_page()
    
    def clean_txt(texto):
        if not texto: return "N/A"
        return str(texto).encode('latin-1', 'replace').decode('latin-1')

    # Logos
    ruta_logo_best = 'logo_typhoon.jpg'
    ruta_logo_cisco = 'logo_cisco.jpg'

    if os.path.exists(ruta_logo_best):
        pdf.image(ruta_logo_best, 10, 8, 40) 

    if os.path.exists(ruta_logo_cisco):
        pdf.image(ruta_logo_cisco, 160, 8, 30)
        
    pdf.ln(25)
        
    # Cabecera
    pdf.set_font("Arial", 'B', 15)
    pdf.set_text_color(0, 51, 102)
    pdf.cell(0, 10, clean_txt("Acta de Discovery: Data Center IA"), ln=True, align='C')
    pdf.set_font("Arial", 'I', 11)
    pdf.cell(0, 6, clean_txt("Elaborado por: Typhoon Technology"), ln=True, align='C')
    pdf.ln(6)
    
    # 1. Info General
    pdf.set_font("Arial", 'B', 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 8, clean_txt("1. Información General del Cliente"), ln=True)
    pdf.set_font("Arial", '', 10)
    
    datos = [
        ("Empresa:", empresa, "Vertical:", vertical),
        ("Contacto:", contacto, "Fecha:", fecha),
        ("Correo:", correo, "AM Cisco:", am_cisco),
        ("Puesto:", puesto, "Resp Best:", resp_best)
    ]
    for eti1, val1, eti2, val2 in datos:
        pdf.cell(30, 6, clean_txt(eti1), border=0)
        pdf.cell(65, 6, clean_txt(val1), border=0)
        pdf.cell(30, 6, clean_txt(eti2), border=0)
        pdf.cell(65, 6, clean_txt(val2), border=0, ln=True)
    pdf.ln(5)
    
    # 2. Cuestionario Dinámico
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 8, clean_txt("2. Resumen de Evaluación (Discovery)"), ln=True)
    
    for seccion, lista_qa in dict_respuestas.items():
        respuestas_validas = [qa for qa in lista_qa if qa[1].strip() != ""]
        if respuestas_validas:
            pdf.set_font("Arial", 'B', 10)
            pdf.set_text_color(0, 51, 102)
            pdf.cell(0, 6, clean_txt(seccion), ln=True)
            
            for pregunta, respuesta in respuestas_validas:
                pdf.set_font("Arial", 'I', 9)
                pdf.set_text_color(0, 0, 0)
                pdf.set_x(10)
                pdf.multi_cell(0, 5, clean_txt(f"Q: {pregunta}"))
                
                pdf.set_font("Arial", '', 9)
                pdf.set_text_color(50, 50, 50)
                pdf.set_x(14)
                # La respuesta combinada ya trae los saltos de línea (\n) configurados
                pdf.multi_cell(0, 5, clean_txt(respuesta))
                pdf.ln(2)
            pdf.ln(2)

    # 3. BANT
    pdf.set_font("Arial", 'B', 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 8, clean_txt("3. Información Estratégica"), ln=True)
    pdf.set_font("Arial", '', 10)
    pdf.set_x(10)
    pdf.multi_cell(0, 6, clean_txt(f"Reto Principal: {bant_reto} | Presupuesto: {bant_presupuesto}"))
    pdf.set_x(10)
    pdf.multi_cell(0, 6, clean_txt(f"Tiempo: {bant_tiempo} | Competencia: {bant_comp}"))
    pdf.set_font("Arial", 'I', 9)
    pdf.set_text_color(50, 50, 50)
    pdf.set_x(10)
    pdf.multi_cell(0, 5, clean_txt(f"Detalles Adicionales: {bant_notas}"))
    pdf.ln(5)
    
    # 4. Recomendaciones
    pdf.set_font("Arial", 'B', 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 8, clean_txt("4. Arquitectura Cisco Recomendada"), ln=True)
    pdf.set_font("Arial", '', 10)
    for rec in recomendaciones:
        texto_limpio = rec.replace("**", "")
        pdf.set_x(10)
        pdf.multi_cell(0, 5, clean_txt(texto_limpio))
        pdf.ln(2)
        
    # Disclaimer
    pdf.ln(8)
    pdf.set_font("Arial", 'I', 8)
    pdf.set_text_color(100, 100, 100)
    disclaimer = "Nota importante: Esta información es una sugerencia preliminar basada en el discovery. Sujeta a validación técnica y diseño formal por un Arquitecto de Soluciones de Typhoon Technology."
    pdf.set_x(10)
    pdf.multi_cell(0, 4, clean_txt(disclaimer))
    
    # Exportación
    salida_pdf = pdf.output(dest="S")
    if isinstance(salida_pdf, str):
        return salida_pdf.encode("latin-1")
    else:
        return bytes(salida_pdf)

# --- BOTÓN DE GENERACIÓN ---
st.divider()

if st.button("Generar Evaluación y Preparar PDF"):
    if not empresa:
        st.warning("Por favor, introduzca al menos el nombre de la empresa en la Información General para generar el documento.")
    else:
        recomendaciones = generar_recomendaciones()
        
        st.success("¡Análisis completado exitosamente!")
        st.subheader("Sugerencia de Soluciones (Vista Previa):")
        for r in recomendaciones:
            st.markdown(r)
            
        pdf_bytes = crear_pdf(empresa, contacto, correo, puesto, am_cisco, resp_best, fecha, vertical, 
                              bant_reto, bant_presupuesto, bant_tiempo, bant_comp, bant_notas, 
                              respuestas, recomendaciones)
                              
        nombre_archivo = f"Discovery_DC_AI_{empresa.replace(' ', '_')}.pdf"
        
        st.download_button(
            label="📄 Descargar PDF de la Evaluación",
            data=pdf_bytes,
            file_name=nombre_archivo,
            mime="application/pdf"
        )
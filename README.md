# Minutado — Suite de Etiquetado y Minutado Audiovisual

Herramienta Java y recursos de configuración para el minutado estructurado de escenas, personajes, secuencias, tramas y zonas en vídeo.

> **Categoría:** Análisis Audiovisual · Java / NetBeans  
> **Stack principal:** Java · Apache Ant / Maven · Protocolos de Minutado  
> **Autor:** Daniel San Miguel López  
> **Portfolio:** https://danielsanmiguel.vercel.app

---

## 1. Funcionalidades principales

1. **Catalogación estructurada por taxonomías:**
   - Diccionarios configurables de `escenas`, `elementos`, `personajes`, `secuencias`, `tramas`, `pantalla` y `zonas`.
   - Evolución documentada entre `MinutarV2_jar` y `MinutarV3.5` con protocolos de uso en `.docx`.

---

## 2. Arquitectura del repositorio

```text
Minutado/
├── .gitignore
├── MinutarV2_jar/Protocolo.docx
├── MinutarV2_jar/build.xml
├── MinutarV2_jar/elementos.txt
├── MinutarV2_jar/escenas.txt
├── MinutarV2_jar/libs/README.md
├── MinutarV2_jar/libs/doc/gpl.txt
├── MinutarV2_jar/libs/doc/lgpl-3.0.txt
├── MinutarV2_jar/libs/pom.xml
├── MinutarV2_jar/nbproject/build-impl.xml
├── MinutarV2_jar/nbproject/private/private.xml
├── MinutarV2_jar/nbproject/project.xml
├── MinutarV2_jar/pantalla.txt
├── MinutarV2_jar/personajes.txt
├── MinutarV2_jar/secuencias.txt
├── MinutarV2_jar/src/main/elementos.txt
├── MinutarV2_jar/src/main/escenas.txt
├── MinutarV2_jar/src/main/pantalla.txt
└── ... (17 archivos adicionales)
```

---

## 3. Puesta en marcha

```bash
# Clonar el repositorio
git clone https://github.com/Dvni9/Minutado.git
cd Minutado

# Ejecutar
# Compilar o abrir MinutarV2_jar en NetBeans / Ant
ant -f MinutarV2_jar/build.xml jar
```

---

## 4. Tecnologías utilizadas

| Capa | Tecnología | Uso |
|---|---|---|
| Lenguaje | Java | Aplicación de minutado |
| Build | Ant / Maven | Construcción del proyecto |
| Taxonomías | Texto estructurado | Diccionarios de etiquetado |

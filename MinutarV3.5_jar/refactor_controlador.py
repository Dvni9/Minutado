import sys
import re

def process_controlador():
    with open('src/main/Controlador.java', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Variables
    variables_old = """    private TablaElemZon tabla_elementos;
    private TablaElemZon tabla_zonas;
    private TablaPerTram tabla_personajes;
    private TablaPerTram tabla_tramas;
    private TablaSecEsc tabla_secuencias;
    private TablaSecEsc tabla_escenas;

    private botones botones;
    private JSplitPane split;
    private ArrayList<String> elementos;
    private ArrayList<String> zonas;
    private ArrayList<String> personajes;
    private ArrayList<String> tramas;
    private ArrayList<String> secuencias;
    private ArrayList<String> escenas;
    private ArrayList<String> tam;

    private int tabla_activa = 0;   // 0 si esta la de elementos, 1 si esta la de zonas

    private HashMap lineaBoton = new HashMap();

    private int numLineaElementos = 1;
    private int numLineaZonas = 1;
    private int numLineaPersonajes = 1;
    private int numLineaTramas = 1;
    private int numLineaSecuencias = 1;
    private int numLineaEscenas = 1;"""

    variables_new = """    private java.util.Map<String, javax.swing.JPanel> tablasDin = new java.util.LinkedHashMap<>();
    private java.util.Map<String, ArrayList<String>> datosArchivos = new java.util.LinkedHashMap<>();
    private java.util.Map<String, Integer> numLineas = new java.util.HashMap<>();
    private HashMap lineaBoton = new HashMap();
    
    private botones botones;
    private JSplitPane split;
    private ArrayList<String> tam;
    private int tabla_activa = 0;
"""
    content = content.replace(variables_old, variables_new)
    
    # 2. Constructor first part
    cons_old = """        elementos = new ArrayList<>();
        zonas = new ArrayList<>();
        personajes = new ArrayList<>();
        tramas = new ArrayList<>();
        secuencias = new ArrayList<>();
        escenas = new ArrayList<>();
        tam = new ArrayList<>();
        
        leeElementos();
        leeZonas();
        leePersonajes();
        leeTramas();
        leeSecuencias();
        leeEscenas();
        leePantalla();"""
    cons_new = """        tam = new ArrayList<>();
        leeTodosTxt();
        leePantalla();"""
    content = content.replace(cons_old, cons_new)
    
    # 3. Constructor second part (table creation)
    tablas_old = """        tabla_elementos = new TablaElemZon(this);
        tabla_zonas = new TablaElemZon(this);
        tabla_personajes = new TablaPerTram(this);
        tabla_tramas = new TablaPerTram(this);
        tabla_tramas.cambiaTextoColumna();
        tabla_secuencias = new TablaSecEsc(this);
        tabla_escenas = new TablaSecEsc(this);
        tabla_escenas.cambiaTextoColumna();"""
        
    tablas_new = """        for (String key : datosArchivos.keySet()) {
            if (key.equals("personajes") || key.equals("tramas")) {
                TablaPerTram t = new TablaPerTram(this);
                if (key.equals("tramas")) t.cambiaTextoColumna();
                tablasDin.put(key, t);
            } else if (key.equals("secuencias") || key.equals("escenas")) {
                TablaSecEsc t = new TablaSecEsc(this);
                if (key.equals("escenas")) t.cambiaTextoColumna();
                tablasDin.put(key, t);
            } else {
                TablaElemZon t = new TablaElemZon(this);
                tablasDin.put(key, t);
            }
        }"""
    content = content.replace(tablas_old, tablas_new)
    
    # Add dynamic methods at the bottom of the file (before the last brace or before unirVideos)
    dynamic_methods = """
    public java.util.Map<String, ArrayList<String>> getDatosArchivos() { return datosArchivos; }
    
    public int getNumLinea(String cat) { return numLineas.getOrDefault(cat, 1); }
    public void incrementaNumLinea(String cat) { numLineas.put(cat, getNumLinea(cat) + 1); }
    
    public void addRow(String cat, Object object) {
        javax.swing.JPanel p = tablasDin.get(cat);
        if (p instanceof TablaElemZon) ((TablaElemZon)p).setRow(object);
        else if (p instanceof TablaPerTram) ((TablaPerTram)p).setRow(object);
        else if (p instanceof TablaSecEsc) ((TablaSecEsc)p).setRow(object);
    }
    
    public JTable getTabla(String cat) {
        javax.swing.JPanel p = tablasDin.get(cat);
        if (p == null) return null;
        if (p instanceof TablaElemZon) return ((TablaElemZon)p).getTabla();
        else if (p instanceof TablaPerTram) return ((TablaPerTram)p).getTabla();
        else if (p instanceof TablaSecEsc) return ((TablaSecEsc)p).getTabla();
        return null;
    }
    
    public int getMarcaInicial(String cat) {
        javax.swing.JPanel p = tablasDin.get(cat);
        if (p instanceof TablaElemZon) return ((TablaElemZon)p).getMarcaInicial();
        else if (p instanceof TablaPerTram) return ((TablaPerTram)p).getMarcaInicial();
        else if (p instanceof TablaSecEsc) return ((TablaSecEsc)p).getMarcaInicial();
        return 0;
    }
    
    public void setFinElemento(String cat, int linea) {
        javax.swing.JPanel p = tablasDin.get(cat);
        if (p instanceof TablaElemZon) ((TablaElemZon)p).setFinElemento(linea);
        else if (p instanceof TablaPerTram) ((TablaPerTram)p).setFinElemento(linea);
        else if (p instanceof TablaSecEsc) ((TablaSecEsc)p).setFinElemento(linea);
    }
    
    private void leeTodosTxt() {
        File folder = new File(".");
        File[] listOfFiles = folder.listFiles();
        if (listOfFiles != null) {
            for (File file : listOfFiles) {
                if (file.isFile() && file.getName().endsWith(".txt")) {
                    String name = file.getName().replace(".txt", "");
                    if (name.equals("pantalla") || name.equals("lista_videos")) continue;
                    ArrayList<String> lines = new ArrayList<>();
                    try {
                        FileReader fr = new FileReader(file);
                        BufferedReader br = new BufferedReader(fr);
                        String linea;
                        while ((linea = br.readLine()) != null) {
                            lines.add(linea);
                        }
                        fr.close();
                        datosArchivos.put(name, lines);
                    } catch (Exception e) {
                        System.out.println("Excepcion leyendo fichero " + file.getName() + ": " + e);
                    }
                }
            }
        }
    }
    """
    
    # insert before unirVideos
    idx = content.find("public void unirVideos()")
    if idx > 0:
        content = content[:idx] + dynamic_methods + "\n" + content[idx:]
        
    # Replace the fixed cambiaTabla(String i)
    cambia_tabla_old = """    public void cambiaTabla(String i) {
        try {
            switch (i) {
                case "Elementos":
                    split.setLeftComponent(tabla_elementos);
                    tabla_activa = 1;
                    break;
                case "Zonas":
                    split.setLeftComponent(tabla_zonas);
                    tabla_activa = 2;
                    break;
                case "Personajes":
                    split.setLeftComponent(tabla_personajes);
                    tabla_activa = 3;
                    break;
                case "Tramas":
                    split.setLeftComponent(tabla_tramas);
                    tabla_activa = 4;
                    break;
                case "Secuencias":
                    split.setLeftComponent(tabla_secuencias);
                    tabla_activa = 5;
                    break;
                case "Escenas":
                    split.setLeftComponent(tabla_escenas);
                    tabla_activa = 6;
                    break;
                default:
                    split.setLeftComponent(new JPanel());
                    break;
            }
        } catch (Exception e) {

        }
    }"""
    
    cambia_tabla_new = """    public void cambiaTabla(String i) {
        try {
            String cat = i.toLowerCase();
            if (tablasDin.containsKey(cat)) {
                split.setLeftComponent(tablasDin.get(cat));
            } else {
                split.setLeftComponent(new JPanel());
            }
        } catch (Exception e) {
        }
    }"""
    content = content.replace(cambia_tabla_old, cambia_tabla_new)
    
    # Replace tabla_elementos in unirVideos()
    uv_old = "DefaultTableModel model = (DefaultTableModel) tabla_elementos.getTabla().getModel();"
    uv_new = """        DefaultTableModel model = null;
        if (tablasDin.containsKey("elementos")) {
            model = (DefaultTableModel) ((TablaElemZon)tablasDin.get("elementos")).getTabla().getModel();
        } else {
            for(javax.swing.JPanel p : tablasDin.values()) {
                 if (p instanceof TablaElemZon) { model = (DefaultTableModel) ((TablaElemZon)p).getTabla().getModel(); break; }
            }
        }
        if (model == null) { showDialog("No hay tabla con vídeos."); return; }"""
    content = content.replace(uv_old, uv_new)

    with open('src/main/Controlador.java', 'w', encoding='utf-8') as f:
        f.write(content)
        
process_controlador()

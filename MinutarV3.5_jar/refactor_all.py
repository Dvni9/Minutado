import sys

def go():
    with open('src/main/botones.java', 'r', encoding='latin-1') as f:
        lines = f.readlines()
        
    out = []
    in_constructor = False
    in_export = False
    added_dynamic = False
    
    for i, line in enumerate(lines):
        if 'public botones(Controlador controlador) {' in line:
            in_constructor = True
            
            # Add the new constructor
            new_cons = """    public botones(Controlador controlador) {
        this.controlador = controlador;
        initComponents();
        while(tabbed.getTabCount() > 1) {
            tabbed.removeTabAt(1);
        }
        jPanel2.removeAll();
        cargaTodoDinamico();
    }
"""
            out.append(new_cons)
            continue
            
        if in_constructor:
            if line.strip() == '}':
                in_constructor = False
            continue
            
        if 'private void cargaElementos()' in line and not added_dynamic:
            added_dynamic = True
            dyn = """
    private java.util.Map<String, javax.swing.JScrollPane> scrollPanesDin = new java.util.HashMap<>();
    private java.util.Map<String, javax.swing.JPanel> panelsDin = new java.util.HashMap<>();
    private String lastButton2 = null;
    
    private void cargaTodoDinamico() {
        for (String categoria : controlador.getDatosArchivos().keySet()) {
            java.util.ArrayList<String> elementosCategoria = controlador.getDatosArchivos().get(categoria);
            javax.swing.JCheckBox chk = new javax.swing.JCheckBox(categoria.substring(0, 1).toUpperCase() + categoria.substring(1));
            chk.setSelected(false);  chk.setName("chk_" + categoria);
            javax.swing.JPanel pnl = new javax.swing.JPanel(new java.awt.GridLayout(0, 2));
            pnl.setName("pnl_" + categoria);
            javax.swing.JScrollPane scroll = new javax.swing.JScrollPane(pnl);
            scroll.setName(categoria);
            scrollPanesDin.put(categoria, scroll); panelsDin.put(categoria, pnl);
            
            chk.addItemListener(new java.awt.event.ItemListener() {
                public void itemStateChanged(java.awt.event.ItemEvent evt) {
                    if (chk.isSelected()) tabbed.addTab(chk.getText(), scroll);
                    else tabbed.remove(scroll);
                }
            });
            jPanel2.add(chk);
            
            for (int j = 0; j < elementosCategoria.size(); j++) {
                String elementoNombre = elementosCategoria.get(j);
                javax.swing.JToggleButton boton = new javax.swing.JToggleButton();
                boolean isFormat3 = categoria.equals("secuencias") || categoria.equals("escenas");
                boolean isFormat2 = categoria.equals("personajes") || categoria.equals("tramas");
                boton.setText(isFormat3 ? elementoNombre : "Inicio");
                boton.setVisible(true); boton.setName("Boton_" + categoria + "_" + j);
                if (isFormat3) {
                    boton.addActionListener((java.awt.event.ActionEvent e) -> {
                        if (boton.isSelected()) {
                            controlador.getLineaBoton().put(boton.getName(), controlador.getNumLinea(categoria));
                            controlador.addRow(categoria, new Object[]{controlador.getNumLinea(categoria), elementoNombre, controlador.getTime()});
                            controlador.incrementaNumLinea(categoria);
                            if (lastButton2 != null) controlador.setFinElemento(categoria, controlador.getNumLinea(categoria) - 1);
                            lastButton2 = boton.getName();
                        }
                    });
                } else {
                    boton.addActionListener((java.awt.event.ActionEvent e) -> {
                        if (boton.isSelected()) {
                            boton.setText("Fin");
                            controlador.getLineaBoton().put(boton.getName(), controlador.getNumLinea(categoria));
                            Object[] row = isFormat2 ? new Object[]{controlador.getNumLinea(categoria), elementoNombre, controlador.getTime(), ""} : new Object[]{controlador.getNumLinea(categoria), elementoNombre, controlador.getTime(), "", controlador.getVideoName()};
                            controlador.addRow(categoria, row);
                            controlador.incrementaNumLinea(categoria);
                        } else {
                            boton.setText("Inicio");
                            java.util.Iterator it = controlador.getLineaBoton().entrySet().iterator();
                            while (it.hasNext()) {
                                java.util.Map.Entry pair = (java.util.Map.Entry) it.next();
                                if (pair.getKey().equals(boton.getName())) {
                                    controlador.setFinElemento(categoria, (int) pair.getValue());
                                    controlador.getLineaBoton().remove(pair.getKey());
                                    it.remove();
                                }
                            }
                        }
                    });
                }
                pnl.add(boton);
                if (!isFormat3) {
                    javax.swing.JLabel etiqueta = new javax.swing.JLabel(elementoNombre);
                    etiqueta.setHorizontalAlignment(javax.swing.JLabel.CENTER); etiqueta.setVisible(true);
                    pnl.add(etiqueta);
                } else {
                    pnl.add(new javax.swing.JLabel(""));
                }
            }
        }
        jPanel2.revalidate(); jPanel2.repaint();
    }
"""
            out.append(dyn)
            out.append(line)
            continue
            
        if 'private void btnExportActionPerformed(' in line:
            in_export = True
            exp = """    private void btnExportActionPerformed(java.awt.event.ActionEvent evt) {
        boolean correcto = true;
        java.io.File directory = new java.io.File("./csv");
        if (!directory.exists()) directory.mkdir();
        
        for (String categoria : controlador.getDatosArchivos().keySet()) {
            try {
                javax.swing.JScrollPane scroll = scrollPanesDin.get(categoria);
                if (tabbed.indexOfComponent(scroll) != -1) {
                     javax.swing.JTable temp = controlador.getTabla(categoria);
                     if (temp != null) {
                         java.io.PrintWriter writer = new java.io.PrintWriter("./csv/" + categoria + ".csv", "ISO-8859-1");
                         if (categoria.equals("secuencias") || categoria.equals("escenas")) {
                             javax.swing.table.DefaultTableModel model = (javax.swing.table.DefaultTableModel) temp.getModel();
                             for (int j = 0; j < temp.getRowCount(); j++) {
                                 for (int k = 1; k < temp.getColumnCount(); k++) {
                                     writer.print(model.getValueAt(j, k));
                                     if (k != temp.getColumnCount() - 1) writer.print(";");
                                 }
                                 writer.println();
                             }
                         } else {
                             java.util.ArrayList<java.util.ArrayList<String>> model = construir(temp, controlador.getMarcaInicial(categoria));
                             escribir(writer, model);
                         }
                         writer.close();
                     }
                }
            } catch (Exception e) {
                correcto = false;
                controlador.showDialog("No exportable: " + categoria);
            }
        }
        if (correcto) controlador.showDialog("Exportado con ?xito");
    }
"""
            out.append(exp)
            continue
            
        if in_export:
            # We are skipping until end of btnExport
            # Wait, the closing brace of btnExport might be tricky. Let's just find "if (correcto) {" and the }
            if "if (correcto) {" in line:
                pass # it's near the end
            elif "controlador.showDialog(\"Exportado" in line:
                in_export = False
                continue # we will skip this and next line (the brace)
            continue
            
        out.append(line)
        
    with open('src/main/botones.java', 'w', encoding='latin-1') as f:
        f.writelines(out)

    # -----------------------------------------------
    # CONTROLADOR.JAVA
    # -----------------------------------------------
    with open('src/main/Controlador.java', 'r', encoding='latin-1') as f:
        lines = f.readlines()
        
    out = []
    
    del_lines_vars = range(48-1, 75-1)
    del_lines_numlines = range(76-1, 131-1)
    del_lines_cons1 = range(141-1, 155-1)
    del_lines_cons2 = range(182-1, 189-1)
    del_lines_methods = range(260-1, 631-1)
    
    for i, line in enumerate(lines):
        if i in del_lines_vars: continue
        if i in del_lines_numlines: continue
        
        if i == 47: # Inject vars
            out.append("""    private java.util.Map<String, javax.swing.JPanel> tablasDin = new java.util.LinkedHashMap<>();
    private java.util.Map<String, java.util.ArrayList<String>> datosArchivos = new java.util.LinkedHashMap<>();
    private java.util.Map<String, Integer> numLineas = new java.util.HashMap<>();
    private java.util.HashMap lineaBoton = new java.util.HashMap();
""")
        
        if i == 75:
            out.append("""    public java.util.HashMap getLineaBoton() { return lineaBoton; }\n""")
            
        if i in del_lines_cons1: continue
        if i == 140:
            out.append("""        tam = new java.util.ArrayList<>();
        leeTodosTxt();
        leePantalla();\n""")
            
        if i in del_lines_cons2: continue
        if i == 181:
            out.append("""        for (String key : datosArchivos.keySet()) {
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
        }\n""")
            
        if i in del_lines_methods: continue
        if i == 259:
            out.append("""
    public java.util.Map<String, java.util.ArrayList<String>> getDatosArchivos() { return datosArchivos; }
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
                    java.util.ArrayList<String> lines = new java.util.ArrayList<>();
                    try {
                        FileReader fr = new FileReader(file);
                        BufferedReader br = new BufferedReader(fr);
                        String linea;
                        while ((linea = br.readLine()) != null) lines.add(linea);
                        fr.close();
                        datosArchivos.put(name, lines);
                    } catch (Exception e) {}
                }
            }
        }
    }
    public void cambiaTabla(String cat) {
        try {
            if (tablasDin.containsKey(cat)) split.setLeftComponent(tablasDin.get(cat));
            else split.setLeftComponent(new JPanel());
        } catch (Exception e) {}
    }
""")

        if 'DefaultTableModel model = (DefaultTableModel) tabla_elementos.getTabla().getModel();' in line:
            uv_new = """        DefaultTableModel model = null;
        if (tablasDin.containsKey("elementos")) model = (DefaultTableModel) ((TablaElemZon)tablasDin.get("elementos")).getTabla().getModel();
        else {
            for(javax.swing.JPanel p : tablasDin.values()) if (p instanceof TablaElemZon) { model = (DefaultTableModel) ((TablaElemZon)p).getTabla().getModel(); break; }
        }
        if (model == null) { showDialog("No hay tabla compatible."); return; }\n"""
            out.append(uv_new)
            continue
            
        out.append(line)
        
    with open('src/main/Controlador.java', 'w', encoding='latin-1') as f:
        f.writelines(out)

go()

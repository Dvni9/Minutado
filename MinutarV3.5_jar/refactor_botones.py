import sys

def process_botones():
    with open('src/main/botones.java', 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace constructor
    old_constructor = """    public botones(Controlador controlador) {
        this.controlador = controlador;

        elementos = controlador.getElementos();
        zonas = controlador.getZonas();
        personajes = controlador.getPersonajes();
        tramas = controlador.getTramas();
        secuencias = controlador.getSecuencias();
        escenas = controlador.getEscenas();

        initComponents();
        tabbed.removeTabAt(1);
        tabbed.removeTabAt(1);
        tabbed.removeTabAt(1);
        tabbed.removeTabAt(1);
        tabbed.removeTabAt(1);
        tabbed.removeTabAt(1);
        //tabbed.addTab("Configuracion", pnlConfig);

        //Crea boton y etiqueta por cada elemento leido del txt
        cargaElementos();

        //Crea un boton zona por cada zona leida del txt
        cargaZonas();

        cargaPersonajes();

        cargaTramas();

        cargaSecuencias();

        cargaEscenas();
    }"""
    
    new_constructor = """    public botones(Controlador controlador) {
        this.controlador = controlador;

        initComponents();
        
        // Remove all hardcoded tabs except the first one (Configuracion)
        while(tabbed.getTabCount() > 1) {
            tabbed.removeTabAt(1);
        }
        
        // Clear hardcoded checkboxes
        jPanel2.removeAll();
        
        cargaTodoDinamico();
    }"""
    
    content = content.replace(old_constructor, new_constructor)
    
    # Write the dynamic method before properties
    dynamic_methods = """
    private java.util.Map<String, javax.swing.JScrollPane> scrollPanesDin = new java.util.HashMap<>();
    private java.util.Map<String, javax.swing.JPanel> panelsDin = new java.util.HashMap<>();
    
    private void cargaTodoDinamico() {
        for (String categoria : controlador.getDatosArchivos().keySet()) {
            java.util.ArrayList<String> elementosCategoria = controlador.getDatosArchivos().get(categoria);
            
            // 1. Create Checkbox
            javax.swing.JCheckBox chk = new javax.swing.JCheckBox(categoria.substring(0, 1).toUpperCase() + categoria.substring(1));
            chk.setSelected(false);
            chk.setName("chk_" + categoria);
            
            // 2. Create Panel and ScrollPane
            javax.swing.JPanel pnl = new javax.swing.JPanel(new java.awt.GridLayout(0, 2));
            pnl.setName("pnl_" + categoria);
            javax.swing.JScrollPane scroll = new javax.swing.JScrollPane(pnl);
            scroll.setName(categoria);
            
            scrollPanesDin.put(categoria, scroll);
            panelsDin.put(categoria, pnl);
            
            // Add listener to checkbox
            chk.addItemListener(new java.awt.event.ItemListener() {
                public void itemStateChanged(java.awt.event.ItemEvent evt) {
                    if (chk.isSelected()) {
                        tabbed.addTab(chk.getText(), scroll);
                    } else {
                        tabbed.remove(scroll);
                    }
                }
            });
            jPanel2.add(chk);
            
            // 3. Create buttons and labels
            for (int i = 0; i < elementosCategoria.size(); i++) {
                String elementoNombre = elementosCategoria.get(i);
                javax.swing.JToggleButton boton = new javax.swing.JToggleButton();
                
                boolean isFormat3 = categoria.equals("secuencias") || categoria.equals("escenas");
                boolean isFormat2 = categoria.equals("personajes") || categoria.equals("tramas");
                
                boton.setText(isFormat3 ? elementoNombre : "Inicio");
                boton.setVisible(true);
                boton.setName("Boton_" + categoria + "_" + i);
                
                if (isFormat3) {
                    // Solo un click
                    boton.addActionListener((java.awt.event.ActionEvent e) -> {
                        if (boton.isSelected()) {
                            controlador.getLineaBoton().put(boton.getName(), controlador.getNumLinea(categoria));
                            controlador.addRow(categoria, new Object[]{controlador.getNumLinea(categoria), elementoNombre, controlador.getTime()});
                            controlador.incrementaNumLinea(categoria);
                            if (lastButton2 != null) {
                                controlador.setFinElemento(categoria, controlador.getNumLinea(categoria) - 1);
                            }
                            lastButton2 = boton.getName();
                        } else {
                            // nothing?
                        }
                    });
                } else {
                    // Inicio / Fin
                    boton.addActionListener((java.awt.event.ActionEvent e) -> {
                        if (boton.isSelected()) {
                            boton.setText("Fin");
                            controlador.getLineaBoton().put(boton.getName(), controlador.getNumLinea(categoria));
                            
                            Object[] row;
                            if (isFormat2) {
                                row = new Object[]{controlador.getNumLinea(categoria), elementoNombre, controlador.getTime(), ""};
                            } else {
                                row = new Object[]{controlador.getNumLinea(categoria), elementoNombre, controlador.getTime(), "", controlador.getVideoName()};
                            }
                            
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
                    etiqueta.setHorizontalAlignment(javax.swing.JLabel.CENTER);
                    etiqueta.setVisible(true);
                    pnl.add(etiqueta);
                } else {
                    // Format 3 leaves blank label space to match grid layout or handles it differently?
                    // Actually, Original format 3 (Secuencias) added buttons to a group S, didn't add labels. Wait...
                    // In Grid(0, 2), it expects 2 columns. If we only add buttons, they span half?
                    // Let's add an empty label to preserve layout
                     javax.swing.JLabel etiqueta = new javax.swing.JLabel("");
                     pnl.add(etiqueta);
                }
            }
        }
        
        jPanel2.revalidate();
        jPanel2.repaint();
    }
    """
    
    # Insert dynamic_methods right before the first private void cargaElementos
    idx = content.find("private void cargaElementos()")
    if idx > 0:
        content = content[:idx] + dynamic_methods + "\n" + content[idx:]

    # Fix export CSV
    btnExport = """
    private void btnExportActionPerformed(java.awt.event.ActionEvent evt) {
        boolean correcto = true;

        java.io.File directory = new java.io.File("./csv");
        if (!directory.exists()) {
            directory.mkdir();
        }
        
        // Loop through all active dynamic categories
        for (String categoria : controlador.getDatosArchivos().keySet()) {
            try {
                // If it is active in UI
                javax.swing.JScrollPane scroll = scrollPanesDin.get(categoria);
                if (tabbed.indexOfComponent(scroll) != -1) {
                     javax.swing.JTable temp = controlador.getTabla(categoria);
                     if (temp != null) {
                         java.io.PrintWriter writer = new java.io.PrintWriter("./csv/" + categoria + ".csv", "ISO-8859-1");
                         
                         if (categoria.equals("secuencias") || categoria.equals("escenas")) {
                             javax.swing.table.DefaultTableModel model = (javax.swing.table.DefaultTableModel) temp.getModel();
                             for (int i = 0; i < temp.getRowCount(); i++) {
                                 for (int j = 1; j < temp.getColumnCount(); j++) {
                                     writer.print(model.getValueAt(i, j));
                                     if (j != temp.getColumnCount() - 1) writer.print(";");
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
                controlador.showDialog("No se ha podido exportar la tabla '" + categoria + "'");
            }
        }
        if (correcto) controlador.showDialog("Exportado con éxito");
    }
    """
    old_export_start = content.find("private void btnExportActionPerformed")
    old_export_end = content.find("private void cargaElementos", old_export_start)
    # Actually wait, cargaElementos might be before or after? It was after Variable Declarations.
    # We will just replace btnExportActionPerformed using regex or find.
    
    with open('src/main/botones.java', 'w', encoding='utf-8') as f:
        f.write(content)
        
process_botones()

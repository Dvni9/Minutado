import re

with open('src/main/Controlador.java', 'r', encoding='utf-8') as f:
    text = f.read()

# Remove methods that refer to the static categories
patterns_to_remove = [
    r'public void addRow\w+\(Object object\) \{[^}]*\}',
    r'public void getRows\w+\(int numFila\, String tiempo\) \{[^}]*\}',
    r'public void incrementaNumLinea\w+\(\) \{[^}]*\}',
    r'public void decrementaNumLinea\w+\(\) \{[^}]*\}',
    r'public ArrayList<String> get\w+\(\) \{\s*return \w+;\s*\}', # getElementos, getPersonajes
    r'public void cambiaTabla\(String i\) \{[\s\S]*?\}', # Was already replaced earlier, but wait, the old one might still exist if replace failed?
    r'public void muestraTabla\w+\(\) \{[^}]*\}',
    r'public int getTablaActiva\(\) \{[^}]*\}',
    r'public void setFin\w+\(int linea\) \{[^}]*\}',
    r'public JTable getTabla\w+\(\) \{\s*return tabla_\w+\.getTabla\(\);\s*\}',
    r'public int getMarcaInicial\w+\(\) \{\s*return tabla_\w+\.getMarcaInicial\(\);\s*\}'
]

for p in patterns_to_remove:
    text = re.sub(p, '', text)

# There are also:
text = re.sub(r'public void setNumLinea\w*\(int \w+\) \{[^}]*\}', '', text)
text = re.sub(r'public int getNumLinea\w+\(\) \{[^}]*\}', '', text)
text = re.sub(r'public HashMap getLineaBoton\(\) \{[^}]*\}', '', text)
text = re.sub(r'public void setLineaBoton\(HashMap \w+\) \{[^}]*\}', '', text)

with open('src/main/Controlador.java', 'w', encoding='utf-8') as f:
    f.write(text)

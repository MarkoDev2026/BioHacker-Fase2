from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def iniciar_db():
    conn = sqlite3.connect('biohacker.db')
    cursor = conn.cursor()
    # Se añade la columna estado (1 = Activo, 0 = Inhabilitado) para el borrado lógico
    cursor.execute("CREATE TABLE IF NOT EXISTS Registro_Diario (id_registro INTEGER PRIMARY KEY AUTOINCREMENT, fecha TEXT, horas_sueno REAL, nivel_estres INTEGER, estado INTEGER DEFAULT 1)")
    conn.commit()
    conn.close()

# 1. RUTA PARA GUARDAR (CREATE)
@app.route('/guardar', methods=['POST'])
def guardar():
    f = request.form['fecha']
    h = request.form['horas_sueno']
    e = request.form['nivel_estres']
    
    conn = sqlite3.connect('biohacker.db')
    conn.execute("INSERT INTO Registro_Diario (fecha, horas_sueno, nivel_estres) VALUES (?,?,?)", (f, h, e))
    conn.commit()
    conn.close()
    return "<h1>✅ Guardado correctamente</h1><a href='http://localhost:5000/static/frontend.html'>Volver al inicio</a>"

# 2. RUTA PARA VER DATOS (READ) - Solo muestra los Activos (estado=1)
@app.route('/api/registros', methods=['GET'])
def obtener_registros():
    conn = sqlite3.connect('biohacker.db')
    cursor = conn.cursor()
    # Solo traemos los que NO están borrados
    cursor.execute("SELECT id_registro, fecha, horas_sueno, nivel_estres FROM Registro_Diario WHERE estado = 1")
    filas = cursor.fetchall()
    conn.close()
    
    # Convertir a formato JSON para que la página web lo entienda
    datos = [{"id": f[0], "fecha": f[1], "horas": f[2], "estres": f[3]} for f in filas]
    return jsonify(datos)

# 3. RUTA PARA ACTUALIZAR (UPDATE)
@app.route('/api/actualizar', methods=['POST'])
def actualizar():
    id_reg = request.form['id_editar']
    h = request.form['horas_editar']
    e = request.form['estres_editar']
    
    conn = sqlite3.connect('biohacker.db')
    # Comando UPDATE con WHERE para asegurar que solo se edite el registro seleccionado
    conn.execute("UPDATE Registro_Diario SET horas_sueno = ?, nivel_estres = ? WHERE id_registro = ?", (h, e, id_reg))
    conn.commit()
    conn.close()
    return "<h1>✅ Registro Actualizado</h1><a href='http://localhost:5000/static/frontend.html'>Volver al inicio</a>"

# 4. RUTA PARA INHABILITAR / BORRAR (DELETE LÓGICO)
@app.route('/api/inhabilitar', methods=['POST'])
def inhabilitar():
    id_reg = request.form['id_borrar']
    conn = sqlite3.connect('biohacker.db')
    # Soft Delete: Cambiamos estado a 0 en lugar de borrar físicamente
    conn.execute("UPDATE Registro_Diario SET estado = 0 WHERE id_registro = ?", (id_reg,))
    conn.commit()
    conn.close()
    return "<h1>🗑️ Registro Ocultado correctamente</h1><a href='http://localhost:5000/static/frontend.html'>Volver al inicio</a>"

if __name__ == '__main__':
    iniciar_db()
    app.run(debug=True, port=5000)
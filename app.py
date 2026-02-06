# backend-python/app.py
from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)  # Permitir conexiones desde el navegador

def get_db_connection():
    """Conectar a la base de datos"""
    conn = sqlite3.connect('empleados.db')
    conn.row_factory = sqlite3.Row  # Para obtener diccionarios
    return conn

@app.route('/')
def inicio():
    return jsonify({
        "mensaje": "API de Empleados",
        "endpoints": {
            "todos_empleados": "/empleados",
            "empleado_por_id": "/empleados/<id>",
            "por_departamento": "/empleados/departamento/<nombre>",
            "estadisticas": "/estadisticas"
        }
    })

@app.route('/empleados')
def obtener_todos():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM empleados")
    empleados = cursor.fetchall()
    conn.close()
    
    # Convertir a lista de diccionarios
    resultado = [dict(emp) for emp in empleados]
    return jsonify(resultado)

@app.route('/empleados/<int:id>')
def obtener_por_id(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM empleados WHERE id = ?", (id,))
    empleado = cursor.fetchone()
    conn.close()
    
    if empleado:
        return jsonify(dict(empleado))
    else:
        return jsonify({"error": "Empleado no encontrado"}), 404

@app.route('/empleados/departamento/<string:depto>')
def obtener_por_departamento(depto):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM empleados WHERE departamento = ?", (depto,))
    empleados = cursor.fetchall()
    conn.close()
    
    resultado = [dict(emp) for emp in empleados]
    return jsonify(resultado)

@app.route('/estadisticas')
def estadisticas():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Total empleados
    cursor.execute("SELECT COUNT(*) FROM empleados")
    total = cursor.fetchone()[0]
    
    # Salario promedio
    cursor.execute("SELECT AVG(salario) FROM empleados")
    promedio = cursor.fetchone()[0]
    
    # Total por departamento
    cursor.execute('''
        SELECT departamento, COUNT(*) as cantidad 
        FROM empleados 
        GROUP BY departamento
    ''')
    por_depto = cursor.fetchall()
    
    conn.close()
    
    return jsonify({
        "total_empleados": total,
        "salario_promedio": round(promedio, 2),
        "por_departamento": [dict(depto) for depto in por_depto]
    })

if __name__ == '__main__':
    print("🚀 Servidor iniciando en http://localhost:5000")
    print("📊 Base de datos: empleados.db")
    print("\nEndpoints disponibles:")
    print("  http://localhost:5000/empleados")
    print("  http://localhost:5000/empleados/1")
    print("  http://localhost:5000/empleados/departamento/TI")
    print("  http://localhost:5000/estadisticas")
    print("\nPresiona Ctrl+C para detener")
    app.run(debug=True, port=5000)
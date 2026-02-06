# backend-python/consultas.py
import sqlite3

def consultas_basicas():
    conexion = sqlite3.connect('empleados.db')
    cursor = conexion.cursor()
    
    print("1. Empleados de TI:")
    cursor.execute("SELECT nombre, puesto FROM empleados WHERE departamento = 'TI'")
    for emp in cursor.fetchall():
        print(f"   - {emp[0]}: {emp[1]}")
    
    print("\n2. Salario mayor a 40000:")
    cursor.execute("SELECT nombre, salario FROM empleados WHERE salario > 40000 ORDER BY salario DESC")
    for emp in cursor.fetchall():
        print(f"   - {emp[0]}: ${emp[1]:,}")
    
    print("\n3. Promedio por departamento:")
    cursor.execute('''
        SELECT departamento, AVG(salario) as promedio 
        FROM empleados 
        GROUP BY departamento
    ''')
    for depto in cursor.fetchall():
        print(f"   - {depto[0]}: ${depto[1]:,.2f}")
    
    conexion.close()

if __name__ == "__main__":
    consultas_basicas()
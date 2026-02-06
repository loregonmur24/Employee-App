# backend-python/database.py
import sqlite3

def crear_base_datos():
    """Crea la base de datos y tabla de empleados"""
    try:
        # 1. Conectar (crea el archivo si no existe)
        conexion = sqlite3.connect('empleados.db')
        cursor = conexion.cursor()
        
        # 2. Crear tabla
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS empleados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            puesto TEXT,
            salario REAL,
            departamento TEXT,
            email TEXT
        )
        ''')
        
        # 3. Insertar datos de ejemplo
        empleados = [
            ('Ana García', 'Desarrolladora', 45000, 'TI', 'ana@empresa.com'),
            ('Carlos López', 'Gerente', 60000, 'Ventas', 'carlos@empresa.com'),
            ('María Rodríguez', 'Diseñadora', 38000, 'Marketing', 'maria@empresa.com'),
            ('Luis Martínez', 'Analista', 42000, 'Finanzas', 'luis@empresa.com'),
            ('Sofía Fernández', 'RH', 35000, 'Recursos Humanos', 'sofia@empresa.com')
        ]
        
        cursor.executemany('''
        INSERT OR IGNORE INTO empleados (nombre, puesto, salario, departamento, email)
        VALUES (?, ?, ?, ?, ?)
        ''', empleados)
        
        # 4. Guardar cambios
        conexion.commit()
        
        print("✅ Base de datos creada exitosamente!")
        print("📊 Tabla 'empleados' lista con 5 empleados de ejemplo")
        
        # Mostrar datos insertados
        cursor.execute("SELECT COUNT(*) FROM empleados")
        total = cursor.fetchone()[0]
        print(f"👥 Total de empleados: {total}")
        
    except Exception as error:
        print(f"❌ Error: {error}")
    finally:
        # Cerrar conexión
        if conexion:
            conexion.close()
            print("🔒 Conexión cerrada")

def ver_empleados():
    """Muestra todos los empleados en la consola"""
    try:
        conexion = sqlite3.connect('empleados.db')
        cursor = conexion.cursor()
        
        cursor.execute("SELECT * FROM empleados")
        empleados = cursor.fetchall()
        
        print("\n" + "="*70)
        print("📋 LISTA DE EMPLEADOS")
        print("="*70)
        print(f"{'ID':<3} | {'Nombre':<20} | {'Puesto':<15} | {'Salario':<10} | {'Departamento':<15}")
        print("-"*70)
        
        for emp in empleados:
            print(f"{emp[0]:<3} | {emp[1]:<20} | {emp[2]:<15} | ${emp[3]:<9} | {emp[4]:<15}")
        
        print("="*70)
        
    except Exception as error:
        print(f"Error: {error}")
    finally:
        if conexion:
            conexion.close()

# Ejecutar solo si se llama directamente
if __name__ == "__main__":
    crear_base_datos()
    ver_empleados()
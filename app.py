
import streamlit as st
import sqlite3

ADMIN_USER = "husarph1"
ADMIN_PASS = "SpaceGh0st"

# ---- DATABASE ----
def init_db():
    conn = sqlite3.connect('empresa.db')
    c = conn.cursor()

    # Tabla departamentos
    c.execute('''CREATE TABLE IF NOT EXISTS departamentos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL
                )''')

    # Tabla trabajadores
    c.execute('''CREATE TABLE IF NOT EXISTS trabajadores (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    departamento TEXT NOT NULL,
                    salario REAL NOT NULL,
                    correo TEXT NOT NULL
                )''')

    # Insertar datos solo si está vacío
    c.execute("SELECT COUNT(*) FROM trabajadores")
    if c.fetchone()[0] == 0:
        trabajadores_data = [
            ("Osmar Sandoval", "Informatica", 5000, "osmar@empresa.com"),
            ("Ana Pérez", "Recursos Humanos", 4800, "ana.rh@empresa.com"),
            ("Luis Gómez", "Ventas", 5200, "luis.ventas@empresa.com"),
            ("María López", "Marketing", 5100, "maria.marketing@empresa.com"),
            ("Jorge Ruiz", "Informatica", 6000, "jorge.dev@empresa.com"),
            ("Camila Torres", "Finanzas", 4700, "camila.fin@empresa.com"),
            ("Pedro Salinas", "Logística", 4500, "pedro.log@empresa.com"),
            ("Laura Peña", "Finanzas", 5600, "laura.fin@empresa.com"),
            ("Andrés Silva", "Soporte Técnico", 4300, "andres.soporte@empresa.com"),
            ("Sofía Díaz", "Marketing", 5200, "sofia.mark@empresa.com"),
            ("Mateo Cruz", "Ventas", 6100, "mateo.ventas@empresa.com"),
            ("Elena Castro", "Recursos Humanos", 4500, "elena.rh@empresa.com"),
            ("Hugo Ríos", "Seguridad", 3900, "hugo.seg@empresa.com"),
            ("Diana Molina", "QA", 5500, "diana.qa@empresa.com"),
            ("Carlos Vega", "DevOps", 6200, "carlos.devops@empresa.com"),
            ("Paula Herrera", "Producción", 4700, "paula.prod@empresa.com"),
            ("Rubén Castillo", "Producción", 4600, "ruben.prod@empresa.com"),
            ("Valeria Neri", "Informatica", 5800, "valeria.dev@empresa.com"),
            ("Tomás Duarte", "Logística", 4300, "tomas.log@empresa.com"),
            ("Karina Beltrán", "Finanzas", 5400, "karina.fin@empresa.com")
        ]
        c.executemany("INSERT INTO trabajadores (nombre, departamento, salario, correo) VALUES (?,?,?,?)", trabajadores_data)

        departamentos_data = [
            ("Informatica",), ("Recursos Humanos",), ("Ventas",), ("Marketing",),
            ("Finanzas",), ("Logística",), ("Soporte Técnico",),
            ("Seguridad",), ("QA",), ("DevOps",), ("Producción",)
        ]
        c.executemany("INSERT INTO departamentos (nombre) VALUES (?)", departamentos_data)

    conn.commit()
    conn.close()

def get_table_data(table):
    conn = sqlite3.connect('empresa.db')
    c = conn.cursor()
    c.execute(f"SELECT * FROM {table}")
    data = c.fetchall()
    conn.close()
    return data

def add_trabajador(nombre, depto, salario, correo):
    conn = sqlite3.connect('empresa.db')
    c = conn.cursor()
    c.execute("INSERT INTO trabajadores (nombre, departamento, salario, correo) VALUES (?,?,?,?)",
              (nombre, depto, salario, correo))
    conn.commit()
    conn.close()

def add_departamento(nombre):
    conn = sqlite3.connect('empresa.db')
    c = conn.cursor()
    c.execute("INSERT INTO departamentos (nombre) VALUES (?)", (nombre,))
    conn.commit()
    conn.close()

# ---- APP ----
st.title("Panel de Empresa con SQLite")

init_db()

table_choice = st.sidebar.selectbox(
    "Selecciona la tabla a visualizar",
    ("trabajadores", "departamentos")
)

st.subheader(f"Tabla: {table_choice}")
data = get_table_data(table_choice)
st.table(data)

# ADMIN SECTION
st.subheader("Acceso Administrador")

username = st.text_input("Usuario")
password = st.text_input("Contraseña", type="password")
is_admin = (username == ADMIN_USER and password == ADMIN_PASS)

if is_admin:
    st.success("Acceso como administrador.")

    st.subheader("Añadir trabajador")
    nombre = st.text_input("Nombre")
    depto = st.text_input("Departamento")
    salario = st.number_input("Salario", min_value=0.0)
    correo = st.text_input("Correo")

    if st.button("Agregar trabajador"):
        if nombre and depto and correo:
            add_trabajador(nombre, depto, salario, correo)
            st.success("Trabajador agregado correctamente.")
        else:
            st.error("Todos los campos son obligatorios.")

    st.subheader("Añadir departamento")
    new_depto = st.text_input("Nuevo departamento")

    if st.button("Agregar departamento"):
        if new_depto:
            add_departamento(new_depto)
            st.success("Departamento agregado correctamente.")
        else:
            st.error("Debes escribir un nombre de departamento.")

import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(
    page_title="Reportes Médicos",
    page_icon="🏥",
    layout="wide"
)

# Título principal
st.title("🏥 Sistema de Reportes Médicos")
st.write("Aplicación básica para visualizar reportes médicos de varios pacientes.")

# Datos simulados de pacientes
pacientes = {
    "Juan Pérez": {
        "Edad": 45,
        "Sexo": "Masculino",
        "DNI": "12345678",
        "Diagnóstico": "Hipertensión arterial",
        "Médico": "Dra. Ana Torres",
        "Fecha de atención": "2026-05-20",
        "Presión arterial": "145/90",
        "Temperatura": 36.8,
        "Frecuencia cardíaca": 88,
        "Saturación de oxígeno": 97,
        "Tratamiento": "Control de presión, dieta baja en sal y medicación diaria.",
        "Estado": "En observación"
    },
    "María Fernández": {
        "Edad": 62,
        "Sexo": "Femenino",
        "DNI": "87654321",
        "Diagnóstico": "Diabetes tipo 2",
        "Médico": "Dr. Luis Castillo",
        "Fecha de atención": "2026-05-21",
        "Presión arterial": "130/85",
        "Temperatura": 37.1,
        "Frecuencia cardíaca": 82,
        "Saturación de oxígeno": 96,
        "Tratamiento": "Control de glucosa, dieta saludable y seguimiento mensual.",
        "Estado": "Estable"
    },
    "Carlos Ramírez": {
        "Edad": 70,
        "Sexo": "Masculino",
        "DNI": "45678912",
        "Diagnóstico": "Bronquitis aguda",
        "Médico": "Dra. Rosa Paredes",
        "Fecha de atención": "2026-05-22",
        "Presión arterial": "120/80",
        "Temperatura": 38.2,
        "Frecuencia cardíaca": 98,
        "Saturación de oxígeno": 92,
        "Tratamiento": "Nebulización, antibióticos y control respiratorio.",
        "Estado": "Requiere atención"
    },
    "Lucía Gómez": {
        "Edad": 35,
        "Sexo": "Femenino",
        "DNI": "78912345",
        "Diagnóstico": "Anemia leve",
        "Médico": "Dr. Pedro Salas",
        "Fecha de atención": "2026-05-23",
        "Presión arterial": "110/70",
        "Temperatura": 36.6,
        "Frecuencia cardíaca": 76,
        "Saturación de oxígeno": 98,
        "Tratamiento": "Suplemento de hierro y control nutricional.",
        "Estado": "Estable"
    }
}

# Convertir datos a DataFrame
df = pd.DataFrame(pacientes).T

# Menú lateral
st.sidebar.header("Menú de opciones")

opcion = st.sidebar.radio(
    "Seleccione una opción",
    ["Lista de pacientes", "Reporte individual", "Resumen general", "Registrar nuevo reporte"]
)

# ==============================
# OPCIÓN 1: LISTA DE PACIENTES
# ==============================

if opcion == "Lista de pacientes":
    st.header("📋 Lista de pacientes registrados")

    st.dataframe(df, use_container_width=True)

# ==============================
# OPCIÓN 2: REPORTE INDIVIDUAL
# ==============================

elif opcion == "Reporte individual":
    st.header("🧾 Reporte médico individual")

    paciente_seleccionado = st.selectbox(
        "Seleccione un paciente",
        list(pacientes.keys())
    )

    datos = pacientes[paciente_seleccionado]

    st.subheader(f"Paciente: {paciente_seleccionado}")

    col1, col2 = st.columns(2)

    with col1:
        st.write("### Datos personales")
        st.write("**Edad:**", datos["Edad"])
        st.write("**Sexo:**", datos["Sexo"])
        st.write("**DNI:**", datos["DNI"])
        st.write("**Fecha de atención:**", datos["Fecha de atención"])

    with col2:
        st.write("### Datos médicos")
        st.write("**Diagnóstico:**", datos["Diagnóstico"])
        st.write("**Médico tratante:**", datos["Médico"])
        st.write("**Estado:**", datos["Estado"])

    st.write("---")

    st.write("### Signos vitales")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Presión arterial", datos["Presión arterial"])
    c2.metric("Temperatura", f"{datos['Temperatura']} °C")
    c3.metric("Frecuencia cardíaca", f"{datos['Frecuencia cardíaca']} lpm")
    c4.metric("Oxígeno", f"{datos['Saturación de oxígeno']} %")

    st.write("### Tratamiento indicado")
    st.info(datos["Tratamiento"])

    st.write("### Alerta médica")

    if datos["Temperatura"] > 37.8:
        st.warning("El paciente presenta temperatura elevada.")
    elif datos["Saturación de oxígeno"] < 94:
        st.error("El paciente presenta baja saturación de oxígeno.")
    elif datos["Frecuencia cardíaca"] > 100:
        st.warning("El paciente presenta frecuencia cardíaca elevada.")
    else:
        st.success("El paciente se encuentra estable.")

# ==============================
# OPCIÓN 3: RESUMEN GENERAL
# ==============================

elif opcion == "Resumen general":
    st.header("📊 Resumen general de pacientes")

    total_pacientes = len(df)
    pacientes_estables = len(df[df["Estado"] == "Estable"])
    pacientes_observacion = len(df[df["Estado"] == "En observación"])
    pacientes_atencion = len(df[df["Estado"] == "Requiere atención"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total pacientes", total_pacientes)
    col2.metric("Estables", pacientes_estables)
    col3.metric("En observación", pacientes_observacion)
    col4.metric("Requieren atención", pacientes_atencion)

    st.write("### Pacientes por estado")

    resumen_estado = df["Estado"].value_counts()
    st.bar_chart(resumen_estado)

    st.write("### Promedio de signos vitales")

    promedio_temperatura = df["Temperatura"].mean()
    promedio_frecuencia = df["Frecuencia cardíaca"].mean()
    promedio_oxigeno = df["Saturación de oxígeno"].mean()

    col5, col6, col7 = st.columns(3)

    col5.metric("Temperatura promedio", f"{promedio_temperatura:.1f} °C")
    col6.metric("Frecuencia promedio", f"{promedio_frecuencia:.1f} lpm")
    col7.metric("Oxígeno promedio", f"{promedio_oxigeno:.1f} %")

# ==============================
# OPCIÓN 4: REGISTRAR REPORTE
# ==============================

elif opcion == "Registrar nuevo reporte":
    st.header("➕ Registrar nuevo reporte médico")

    st.write("Formulario básico para ingresar información de un paciente.")

    nombre = st.text_input("Nombre del paciente")
    edad = st.number_input("Edad", min_value=0, max_value=120, value=30)
    sexo = st.selectbox("Sexo", ["Masculino", "Femenino"])
    dni = st.text_input("DNI")
    diagnostico = st.text_input("Diagnóstico")
    medico = st.text_input("Médico tratante")
    fecha = st.date_input("Fecha de atención")

    st.write("### Signos vitales")

    presion = st.text_input("Presión arterial", "120/80")
    temperatura = st.number_input("Temperatura", value=36.5)
    frecuencia = st.number_input("Frecuencia cardíaca", value=80)
    oxigeno = st.number_input("Saturación de oxígeno (%)", value=98)

    tratamiento = st.text_area("Tratamiento indicado")
    estado = st.selectbox("Estado del paciente", ["Estable", "En observación", "Requiere atención"])

    if st.button("Guardar reporte"):
        if nombre and dni and diagnostico:
            st.success("Reporte médico registrado correctamente.")

            st.write("### Vista previa del reporte")

            nuevo_reporte = {
                "Nombre": nombre,
                "Edad": edad,
                "Sexo": sexo,
                "DNI": dni,
                "Diagnóstico": diagnostico,
                "Médico": medico,
                "Fecha de atención": fecha,
                "Presión arterial": presion,
                "Temperatura": temperatura,
                "Frecuencia cardíaca": frecuencia,
                "Saturación de oxígeno": oxigeno,
                "Tratamiento": tratamiento,
                "Estado": estado
            }

            st.json(nuevo_reporte)

        else:
            st.warning("Por favor, complete como mínimo nombre, DNI y diagnóstico.")

# Pie de página
st.write("---")
st.caption("Aplicación educativa desarrollada con Python y Streamlit. Los datos son simulados.")

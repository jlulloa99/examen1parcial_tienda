import streamlit as st
import pandas as pd
from datetime import date

catalogo = [
    {"Nombre": "Refrigeradora", "Precio": 25500.0, "Categoría": "Cocina"},
    {"Nombre": "Lavadora", "Precio": 19600.0, "Categoría": "Hogar"},
    {"Nombre": "Microondas", "Precio": 3800.0, "Categoría": "Cocina"},
    {"Nombre": "Licuadora", "Precio": 790.0, "Categoría": "Cocina"},
    {"Nombre": "Aire acondicionado", "Precio": 17500.0, "Categoría": "Climatización"},
    {"Nombre": "Plancha", "Precio": 650.0, "Categoría": "Hogar"},
    {"Nombre": "Televisor", "Precio": 12500.0, "Categoría": "Entretenimiento"},
    {"Nombre": "Cafetera", "Precio": 1200.0, "Categoría": "Cocina"},
]

df_catalogo = pd.DataFrame(catalogo)

def agregar_carrito(nombre, categoria, precio, cantidad):
    subtotal = float(precio) * float(cantidad)

    nueva_fila = {
        "Producto": nombre,
        "Categoría": categoria,
        "Precio": float(precio),
        "Cantidad": float(cantidad),
        "SubTotal": subtotal
    }

    st.session_state.table_data = pd.concat(
        [st.session_state.table_data, pd.DataFrame([nueva_fila])],
        ignore_index=True
    )
if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns=["Producto", "Categoría", "Precio", "Cantidad", "SubTotal"]
    )

st.title("Examen I Parcial - Jorge Luis Ulloa Computacion en la nube")

precio_min = float(df_catalogo["Precio"].min())
precio_max = float(df_catalogo["Precio"].max())

rango = st.slider(
    "Filtro por precio (L.)",
    min_value=precio_min,
    max_value=precio_max,
    value=(precio_min, precio_max)
)

df_filtrado = df_catalogo[(df_catalogo["Precio"] >= rango[0]) & (df_catalogo["Precio"] <= rango[1])]

st.write("Productos disponibles:")
st.dataframe(df_filtrado)

if df_filtrado.empty:
    st.warning("No hay productos en ese rango bro")
else:
    producto=st.selectbox("Seleccione un producto", df_filtrado["Nombre"].tolist())

    info=df_catalogo[df_catalogo["Nombre"] == producto].iloc[0]
    precio=float(info["Precio"])
    categoria=str(info["Categoría"])
    cantidad=st.number_input("Cantidad", min_value=1, step=1, value=1)
    subtotal_producto=precio * float(cantidad)

    st.write("Resumen del producto:")
    st.write("Producto:", producto)
    st.write("Precio unitario: L.", precio)
    st.write("Cantidad:", int(cantidad))
    st.write("SubTotal: L.", subtotal_producto)

    if st.button("Agregar al carrito"):
        agregar_carrito(producto, categoria, precio, cantidad)
        st.success("Agregado al carrito")

st.write("Carrito / Detalle de compra:")
st.dataframe(st.session_state.table_data)


st.write("Datos del cliente:")
cliente=st.text_input("Nombre del cliente")
identidad=st.text_input("RTN / Identidad")
fecha=st.date_input("Fecha", value=date.today())

if st.button("Limpiar carrito"):
    st.session_state.table_data = pd.DataFrame(
        columns=["Producto", "Categoría", "Precio", "Cantidad", "SubTotal"]
    )
    st.success("Carrito limpiado.")

if st.button("Calcular factura"):
    isv_impuesto = 15.0

    subtotal_general = st.session_state.table_data["SubTotal"].sum()
    isv = subtotal_general * (isv_impuesto / 100)
    total = subtotal_general + isv

    st.write("Resumen de facturación:")
    st.write("Cliente:", cliente)
    st.write("RTN/Identidad:", identidad)
    st.write("Fecha:", fecha)

    st.write("Detalle de compra:")
    st.dataframe(st.session_state.table_data)

    st.write(f"Subtotal: L. {subtotal_general:,.2f}")
    st.write(f"ISV L. {isv:,.2f}")
    st.write(f"Total a pagar = L. {total:,.2f}")


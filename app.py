import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Supermercado Brizuela",
    layout="centered"
)

st.title("Supermercado Brizuela")

if "carrito" not in st.session_state:
    st.session_state.carrito = pd.DataFrame(
        columns=["Producto", "Precio", "Cantidad", "Subtotal"]
    )

def agregar_producto(nombre, precio, cantidad):
    subtotal = precio * cantidad
    nueva_fila = pd.DataFrame([{
        "Producto": nombre,
        "Precio": precio,
        "Cantidad": cantidad,
        "Subtotal": subtotal
    }])

    st.session_state.carrito = pd.concat(
        [st.session_state.carrito, nueva_fila],
        ignore_index=True
    )

def limpiar_carrito():
    st.session_state.carrito = pd.DataFrame(
        columns=["Producto", "Precio", "Cantidad", "Subtotal"]
    )
    st.rerun()

st.subheader("Agregar producto")

with st.form("form_producto", clear_on_submit=True):
    nombre_producto = st.text_input("Nombre del producto")
    precio_producto = st.number_input(
        "Precio del producto",
        min_value=0.01,
        step=0.01
    )
    cantidad_producto = st.number_input(
        "Cantidad",
        min_value=1,
        step=1
    )

    btn_agregar = st.form_submit_button("Agregar al carrito")

if btn_agregar:
    if nombre_producto.strip() == "":
        st.error("El nombre del producto no puede estar vacio")
    elif precio_producto <= 0:
        st.error("El precio debe ser mayor que 0")
    elif cantidad_producto <= 0:
        st.error("La cantidad debe ser mayor que 0")
    else:
        agregar_producto(nombre_producto, precio_producto, cantidad_producto)
        st.success("Producto agregado al carrito")

st.subheader("Carrito de compras")

if st.session_state.carrito.empty:
    st.info("El carrito esta vacio")
else:
    st.dataframe(
        st.session_state.carrito,
        use_container_width=True
    )

    total = st.session_state.carrito["Subtotal"].sum()

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Calcular total a pagar"):
            st.subheader("Total a pagar")
            st.write(f"L {total:.2f}")

    with col2:
        if st.button("Vaciar carrito"):
            limpiar_carrito()

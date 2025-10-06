import streamlit as st
import requests

st.set_page_config(page_title="Clima El Salvador", page_icon="☀️", layout="centered")

st.title("🌦️ Situación Climática Actual")

departamento = st.text_input("🌍 Escriba el departamento o ciudad:")

API_KEY = "8cfe183677ea10af02df379f64e64f53"

if st.button("Ver clima"):
    if departamento:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={departamento},SV&appid={API_KEY}&units=metric&lang=es"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            
            # Extraer datos principales
            nombre = data["name"]
            pais = data["sys"]["country"]
            descripcion = data["weather"][0]["description"].capitalize()
            icono = data["weather"][0]["icon"]
            temperatura = data["main"]["temp"]
            sensacion = data["main"]["feels_like"]
            humedad = data["main"]["humidity"]
            viento = data["wind"]["speed"]

            # Mostrar resultados con formato
            st.subheader(f"📍 {nombre}, {pais}")
            st.image(f"http://openweathermap.org/img/wn/{icono}@2x.png")

            st.markdown(f"**Condición:** {descripcion}")
            st.metric("🌡️ Temperatura", f"{temperatura}°C", delta=f"Sensación: {sensacion}°C")
            st.metric("💧 Humedad", f"{humedad}%")
            st.metric("🌬️ Velocidad del viento", f"{viento} m/s")

            # Mostrar información adicional si existe
            if "rain" in data:
                st.info(f"🌧️ Lluvia (última hora): {data['rain'].get('1h', 0)} mm")
            elif "snow" in data:
                st.info(f"❄️ Nieve (última hora): {data['snow'].get('1h', 0)} mm")

            st.caption("Datos proporcionados por OpenWeatherMap")
        
        else:
            st.error("⚠️ No se encontró el departamento o hubo un error en la solicitud.")
    else:
        st.warning("Por favor, escriba el nombre del departamento.")

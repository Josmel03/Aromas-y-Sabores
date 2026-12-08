import streamlit as st
import os
import json
import base64
import urllib.parse
from datetime import datetime, timedelta

try:
    if os.name == "nt":
        import pyodbc
        TIENE_PYODBC = True
    else:
        TIENE_PYODBC = False
except Exception:
    TIENE_PYODBC = False

st.set_page_config(page_title="Aromas y Sabores — Coffee, Brunch & Coworking", page_icon="🐼", layout="wide")

ruta_bd = os.path.abspath("Proyecto.accdb")
CARPETA_FOTOS = "Fotos_Carta"
ARCHIVO_RESERVAS_NUBE = "reservas_web.json"
TELEFONO_WHATSAPP = "34600000000"

def conectar():
    if not TIENE_PYODBC or not os.path.exists(ruta_bd):
        return None
    return pyodbc.connect(r"DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};" f"DBQ={ruta_bd};")

@st.cache_data(show_spinner=False)
def obtener_imagen_b64_cacheada(nombre_producto):
    if not os.path.isdir(CARPETA_FOTOS):
        return None
    objetivo = nombre_producto.strip().lower()
    for archivo in os.listdir(CARPETA_FOTOS):
        base, ext = os.path.splitext(archivo)
        if ext.lower() in (".jpg", ".jpeg", ".png", ".webp") and base.strip().lower() == objetivo:
            ruta = os.path.join(CARPETA_FOTOS, archivo)
            try:
                with open(ruta, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode("utf-8")
                mime = "image/png" if ext.lower() == ".png" else ("image/webp" if ext.lower() == ".webp" else "image/jpeg")
                return f"data:{mime};base64,{b64}"
            except Exception:
                return None
    return None

def leer_json_seguro(ruta, defecto):
    if not os.path.exists(ruta):
        return defecto
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return defecto

def guardar_json_seguro(ruta, datos):
    try:
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
    except Exception:
        pass
st.markdown("""
<style>
    .stApp {
        background-color: #0D0D0D !important;
        color: #F5F5F5 !important;
        font-family: 'Georgia', serif;
    }
    header[data-testid="stHeader"] { background: transparent !important; }
    .top-bar {
        text-align: center;
        font-size: 12px;
        letter-spacing: 3px;
        color: #C5A059;
        padding: 8px 0;
        border-bottom: 1px solid #262626;
        margin-bottom: 24px;
        text-transform: uppercase;
    }
    .hero-box {
        background: linear-gradient(135deg, #161616 0%, #1E1C18 100%);
        border: 1px solid #332B1D;
        border-radius: 22px;
        padding: 48px 32px;
        text-align: center;
        margin-bottom: 28px;
        box-shadow: 0 12px 35px rgba(0,0,0,0.65);
    }
    .hero-sub {
        color: #C5A059;
        font-size: 13px;
        letter-spacing: 3.5px;
        text-transform: uppercase;
        margin-bottom: 12px;
        font-family: sans-serif;
        font-weight: 700;
    }
    .hero-title {
        color: #FFFFFF !important;
        font-size: 42px !important;
        font-weight: 800 !important;
        margin: 0 0 14px 0 !important;
        line-height: 1.15;
    }
    .hero-desc {
        color: #CCCCCC;
        font-size: 16px;
        max-width: 720px;
        margin: 0 auto;
        line-height: 1.6;
        font-family: sans-serif;
    }
    .kpi-card {
        background-color: #171717;
        border: 1px solid #2B2B2B;
        border-top: 3px solid #C5A059;
        border-radius: 16px;
        padding: 22px;
        margin-bottom: 22px;
        box-shadow: 0 6px 20px rgba(0,0,0,0.5);
    }
    .kpi-card h4 { color: #C5A059 !important; margin: 0 0 8px 0 !important; font-family: sans-serif; font-size: 16px; }
    .kpi-card .num { color: #FFFFFF !important; font-size: 24px; font-weight: 800; font-family: sans-serif; }
    .kpi-card p { color: #AAAAAA; font-size: 13px; margin: 6px 0 0 0; font-family: sans-serif; }

    .item-card {
        background-color: #161616;
        border: 1px solid #2A2A2A;
        border-left: 5px solid #C5A059;
        border-radius: 14px;
        padding: 18px;
        margin-bottom: 16px;
        transition: transform 0.2s ease;
    }
    .item-card h4 { color: #FFFFFF !important; margin: 0 0 6px 0 !important; font-size: 18px; font-family: sans-serif; }
    .item-card .precio { color: #C5A059 !important; font-weight: 800; font-size: 17px; font-family: sans-serif; }
    .item-card p { color: #BBBBBB; font-size: 14px; margin: 8px 0 0 0; font-family: sans-serif; line-height: 1.45; }

    div[data-testid="stForm"] {
        background-color: #181818 !important;
        border: 2px solid #C5A059 !important;
        border-radius: 18px !important;
        padding: 24px !important;
    }
    div[data-testid="stForm"] label p, div[data-testid="stForm"] p, div[data-testid="stForm"] span {
        color: #F5F5F5 !important;
        font-family: sans-serif !important;
    }
    input, div[data-baseweb="select"] > div, div[data-baseweb="base-input"], div[data-baseweb="input"] {
        background-color: #262626 !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }
    div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
        background-color: #2E7D32 !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        border-radius: 10px !important;
        border: none !important;
        padding: 10px 16px !important;
        width: 100% !important;
        font-family: sans-serif !important;
    }
    div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
        background-color: #1B5E20 !important;
    }
    .whatsapp-float {
        position: fixed;
        bottom: 22px;
        right: 22px;
        background-color: #25D366;
        color: #FFFFFF !important;
        padding: 12px 20px;
        border-radius: 50px;
        font-weight: 800;
        font-family: sans-serif;
        font-size: 14px;
        text-decoration: none;
        box-shadow: 0 6px 18px rgba(0,0,0,0.5);
        z-index: 9999;
    }
</style>
""", unsafe_allow_html=True)
CARTA_RESPALDO = [
    ("Espresso", "Café", 1.80, "Extracción intensa de grano 100% Arábica de tueste natural."),
    ("Cortado", "Café", 1.90, "Espresso equilibrado con un toque sedoso de leche vaporizada."),
    ("Café con Leche", "Café", 2.10, "Clásico cremoso preparado con leche fresca vaporizada."),
    ("Americano", "Café", 2.00, "Espresso largo suavizado con agua filtrada a temperatura óptima."),
    ("Cappuccino", "Café Especial", 2.60, "Espresso, leche cremada y capa densa de espuma aterciopelada."),
    ("Flat White", "Café Especial", 2.80, "Doble ristretto con microespuma fina y sabor profundo."),
    ("Café Bombón", "Café Especial", 2.50, "Espresso sobre base dulce de leche condensada."),
    ("Dirty Chai Latte", "Café Especial", 3.40, "Té chai especiado con leche cremosa y un shot de espresso."),
    ("Cold Brew", "Café Especial", 3.20, "Infusión en frío durante 16 horas, notas dulces y baja acidez."),
    ("Batch Brew", "Café Especial", 2.90, "Café de filtro de origen único recién infusionado."),
    ("Espresso Tonic", "Café Premium", 3.60, "Doble espresso sobre tónica premium con hielo y twist cítrico."),
    ("Café Irlandés", "Café Premium", 5.50, "Espresso caliente, whisky irlandés, azúcar moreno y nata montada."),
    ("Tostada Gratinado", "Tostada", 4.20, "Pan masa madre con tomate natural, queso fundido y orégano."),
    ("Tostada Mediterránea", "Tostada", 4.80, "Tomate triturado, AOVE virgen extra, queso fresco y aceitunas."),
    ("Tostada Queso de Cabra, Nueces y Miel", "Tostada", 5.40, "Medallón de cabra templado, nueces crujientes y miel de la Alpujarra."),
    ("Tostada Aguacate y Huevo Poché", "Tostada", 6.20, "Aguacate maduro, huevo poché a baja temperatura y semillas."),
    ("Tostada Crema de Aguacate y Mango", "Tostada", 5.90, "Crema suave de aguacate con dados frescos de mango y lima."),
    ("Tostada Ibérica", "Tostada", 6.50, "Jamón ibérico de bellota sobre tomate rallado y AOVE."),
    ("Tostada Alpujarreña", "Tostada", 6.40, "Jamón serrano, queso curado y toque tradicional granadino."),
    ("Brunch Clásico", "Brunch", 10.20, "Café a elegir + Tostada Gratinado + Tarta de Queso."),
    ("Brunch Mediterráneo", "Brunch", 11.60, "Cold Brew / Espresso Tonic + Tostada Mediterránea + Tarta de Limón."),
    ("Brunch Dulce", "Brunch", 11.80, "Bombón / Dirty Chai + Tostada Queso de Cabra + Tarta Tres Leches."),
    ("Brunch Eggs Style", "Brunch", 12.80, "Flat White / Cappuccino + Tostada Aguacate y Huevo Poché + Brownie."),
    ("Brunch Saludable", "Brunch", 12.20, "Batch Brew / Americano + Tostada Aguacate y Mango + Tarta de Limón."),
    ("Brunch Dublin Velvet", "Brunch", 15.40, "Café Irlandés + Tostada Ibérica/Alpujarreña + Tarta 3 Chocolates."),
    ("Tarta de Queso", "Postre", 4.50, "Cremosa al horno con base crujiente de galleta artesanal."),
    ("Tarta de Limón y Merengue", "Postre", 4.60, "Crema cítrica fresca coronada con merengue tostado."),
    ("Tarta Tres Leches", "Postre", 4.80, "Bizcocho esponjoso bañado en tres leches con toque de canela."),
    ("Tarta 3 Chocolates", "Postre", 4.90, "Tres capas de chocolate negro, con leche y blanco."),
    ("Brownie de Chocolate y Nueces", "Postre", 4.40, "Bizcocho intenso de cacao templado con nueces tostadas."),
    ("Copa de Helado", "Postre", 3.90, "Dos bolas artesanales a elegir con barquillo crujiente."),
    ("Vino Rioja Crianza", "Vino", 3.50, "Copa de tinto equilibrado con crianza en barrica de roble."),
    ("Vino Verdejo Rueda", "Vino", 3.40, "Copa de blanco fresco, aromático y con notas frutales."),
    ("Aperol Spritz", "Cóctel", 6.50, "Aperol, prosecco, soda y rodaja de naranja fresca."),
    ("Mojito Clásico", "Cóctel", 6.80, "Ron blanco, hierbabuena fresca, lima natural y hielo picado."),
    ("La Pausa entre Páginas", "L'Instant", 11.50, "1 bebida a elegir + 1 bocadillo gourmet L'Instant."),
    ("Entre Líneas (2 Personas)", "L'Instant", 22.00, "2 bebidas + 2 bocadillos gourmet + 1 postre para compartir."),
    ("El Último Capítulo (4 Personas)", "L'Instant", 42.00, "4 bebidas + 4 bocadillos gourmet + 2 postres artesanos.")
]

@st.cache_data(ttl=60, show_spinner=False)
def cargar_datos_publicos():
    conn = conectar()
    if conn is not None:
        try:
            cur = conn.cursor()
            cur.execute("SELECT Nombre, Categoria, Precio FROM Productos ORDER BY Id_Producto")
            prods = [(str(r[0]), str(r[1] or "Carta"), float(r[2] or 0.0), "") for r in cur.fetchall()]
            cur.execute("SELECT Id_Puesto, Zona, Estado FROM Puestos_Coworking ORDER BY Id_Puesto")
            puestos = [(str(r[0]), str(r[1]), str(r[2])) for r in cur.fetchall()]
            conn.close()
            if prods:
                return prods, puestos, True
        except Exception:
            try:
                conn.close()
            except Exception:
                pass
    puestos_nube = [(f"CW-{i:02d}", "Coworking", "Libre") for i in range(1, 13)] + [(f"SL-{i:02d}", "Salón", "Libre") for i in range(1, 11)]
    return CARTA_RESPALDO, puestos_nube, False

productos_lista, puestos_lista, conectado_local = cargar_datos_publicos()
cw_libres = [p for p in puestos_lista if "coworking" in p[1].lower() and p[2] == "Libre"]
sl_libres = [p for p in puestos_lista if "salón" in p[1].lower() or "salon" in p[1].lower() and p[2] == "Libre"]
etiqueta_estado = "🟢 EN VIVO LOCAL" if conectado_local else "🌐 ONLINE 24/7"
if "seccion_web" not in st.session_state:
    st.session_state.seccion_web = "EXPERIENCIA"

st.markdown("""
<div class="top-bar">“TU PAUSA FAVORITA” • GRANADA</div>
<div class="hero-box">
    <div class="hero-sub">GRANADA • SPECIALTY COFFEE • BRUNCH • COWORKING & TARDEO</div>
    <h1 class="hero-title">Café, brunch y buena compañía, el trío perfecto.</h1>
    <p class="hero-desc">“Tu pausa favorita”. Aromas y Sabores es el acercamiento más placentero a un concepto donde la gastronomía de autor, el café de especialidad y un espacio coworking inspirador se unen en el centro de Granada.</p>
</div>
""", unsafe_allow_html=True)

k1, k2, k3 = st.columns(3)
with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <h4>💻 Coworking ({etiqueta_estado})</h4>
        <div class="num">{len(cw_libres)} puestos libres</div>
        <p>Fibra óptica + Enchufes individuales</p>
    </div>
    """, unsafe_allow_html=True)
with k2:
    st.markdown(f"""
    <div class="kpi-card">
        <h4>🪑 Salón & Brunch ({etiqueta_estado})</h4>
        <div class="num">{len(sl_libres)} mesas libres</div>
        <p>Sin límite de estancia en zona salón</p>
    </div>
    """, unsafe_allow_html=True)
with k3:
    st.markdown("""
    <div class="kpi-card">
        <h4>🍸 Tardeo & L'Instant</h4>
        <div class="num">Desde 11,50 €</div>
        <p>Maridaje, bocadillos de autor y coctelería</p>
    </div>
    """, unsafe_allow_html=True)

nav1, nav2, nav3, nav4, nav5 = st.columns(5)
if nav1.button("✨ EXPERIENCIA & GALERÍA"):
    st.session_state.seccion_web = "EXPERIENCIA"
    st.rerun()
if nav2.button("📖 NUESTRA CARTA"):
    st.session_state.seccion_web = "CARTA"
    st.rerun()
if nav3.button("📅 RESERVAS"):
    st.session_state.seccion_web = "RESERVAS"
    st.rerun()
if nav4.button("🥂 L'INSTANT & COWORKING"):
    st.session_state.seccion_web = "LINSTANT"
    st.rerun()
if nav5.button("📍 LOCALIZACIÓN"):
    st.session_state.seccion_web = "LOCALIZACION"
    st.rerun()

st.markdown("---")
sec = st.session_state.seccion_web
if sec == "EXPERIENCIA":
    st.subheader("✨ Nuestra Filosofía & Galería")
    c_e1, c_e2 = st.columns(2)
    with c_e1:
        st.markdown("""
        <div class="item-card">
            <h4>☕ Café de Especialidad en Granada</h4>
            <p>Seleccionamos lotes 100% Arábica de tueste natural para ofrecer espressos equilibrados, flat whites sedosos y extracciones en frío de 16 horas.</p>
        </div>
        <div class="item-card">
            <h4>💻 Coworking Sin Prisas</h4>
            <p>12 puestos equipados con enchufes individuales, WiFi de alta velocidad y acceso flexible por consumo o pases de jornada.</p>
        </div>
        """, unsafe_allow_html=True)
    with c_e2:
        st.markdown("""
        <div class="item-card">
            <h4>🥑 Brunch Artesanal Todo el Día</h4>
            <p>Pan de masa madre crujiente, aguacate fresco, huevos poché al punto y repostería casera elaborada cada mañana.</p>
        </div>
        <div class="item-card">
            <h4>🍸 Tardeo y Experiencias L'Instant</h4>
            <p>Cuando cae la tarde en Granada, nuestra barra se transforma con maridajes de vinos, cócteles de autor y tablas para compartir.</p>
        </div>
        """, unsafe_allow_html=True)
elif sec == "CARTA":
    st.subheader("📖 Nuestra Carta")
    categorias = ["Todas"] + sorted(list({p[1] for p in productos_lista}))
    cat_elegida = st.selectbox("Filtrar por categoría:", categorias)
    items_filtrados = [p for p in productos_lista if cat_elegida == "Todas" or p[1] == cat_elegida]

    cols_c = st.columns(2)
    for idx, prod in enumerate(items_filtrados):
        nom_p, cat_p, prec_p, desc_p = prod
        img_b64 = obtener_imagen_b64_cacheada(nom_p)
        img_html = f'<img src="{img_b64}" style="width:100%; height:190px; object-fit:cover; border-radius:10px; margin-bottom:10px;">' if img_b64 else ""
        with cols_c[idx % 2]:
            st.markdown(f"""
            <div class="item-card">
                {img_html}
                <h4>{nom_p} <span style="float:right;" class="precio">{prec_p:.2f} €</span></h4>
                <p><b>{cat_p}</b>{(' • ' + desc_p) if desc_p else ''}</p>
            </div>
            """, unsafe_allow_html=True)
elif sec == "RESERVAS":
    st.subheader("📅 Reserva Tu Mesa o Puesto de Coworking")
    col_r1, col_r2 = st.columns((1.15, 1))

    with col_r1:
        with st.form("form_reserva_web_rapido", clear_on_submit=True):
            zona_res = st.selectbox("Zona / Puesto deseado", [f"{p[0]} ({p[1]})" for p in puestos_lista])
            nombre_res = st.text_input("Tu Nombre y Apellidos")
            tel_res = st.text_input("Teléfono / WhatsApp de contacto")
            fecha_res = st.date_input("Fecha de la reserva", value=datetime.now().date())
            hora_res = st.time_input("Hora aproximada", value=datetime.now().time())
            notas_res = st.text_input("Notas (ej. Enchufe cerca, alergias, carrito bebé)")

            if st.form_submit_button("✅ Confirmar Reserva Ahora"):
                if not nombre_res.strip() or not tel_res.strip():
                    st.error("Por favor, indica tu nombre y teléfono para confirmar.")
                else:
                    pid_sel = zona_res.split(" ")[0].strip()
                    dt_res = datetime.combine(fecha_res, hora_res)
                    guardado_bd = False

                    conn_r = conectar()
                    if conn_r is not None:
                        try:
                            cur_r = conn_r.cursor()
                            cur_r.execute(
                                "INSERT INTO Sesiones_Coworking (Id_Puesto, Nombre_Cliente, Movilidad_Acceso, Hora_Entrada, Estado_Sesión) VALUES (?, ?, ?, ?, 'Reservada')",
                                (pid_sel, f"{nombre_res.strip()} ({tel_res.strip()})", zona_res, dt_res)
                            )
                            conn_r.commit()
                            conn_r.close()
                            guardado_bd = True
                        except Exception:
                            try:
                                conn_r.close()
                            except Exception:
                                pass

                    reservas_nube = leer_json_seguro(ARCHIVO_RESERVAS_NUBE, [])
                    reservas_nube.insert(0, {
                        "puesto": zona_res,
                        "cliente": nombre_res.strip(),
                        "telefono": tel_res.strip(),
                        "fecha_hora": dt_res.strftime("%d/%m/%Y %H:%M"),
                        "notas": notas_res.strip()
                    })
                    guardar_json_seguro(ARCHIVO_RESERVAS_NUBE, reservas_nube)

                    texto_wa = urllib.parse.quote(
                        f"Hola Aromas y Sabores, acabo de reservar:\n• Puesto/Mesa: {zona_res}\n• Nombre: {nombre_res.strip()}\n• Fecha y Hora: {dt_res.strftime('%d/%m/%Y %H:%M')}\n• Notas: {notas_res.strip()}"
                    )
                    st.success(f"¡Reserva confirmada para {nombre_res.strip()} el {dt_res.strftime('%d/%m/%Y a las %H:%M')} en {zona_res}!")
                    st.markdown(f"[📲 Enviar comprobante directo por WhatsApp al local](https://wa.me{TELEFONO_WHATSAPP}?text={texto_wa})")

    with col_r2:
        st.markdown("""
        <div class="item-card">
            <h4>💡 Condiciones de Reserva</h4>
            <p>• <b>Zona Salón (SL-01 a SL-10):</b> Estancia sin límite de tiempo para desayunos, brunch o tardeo.</p>
            <p>• <b>Zona Coworking (CW-01 a CW-12):</b> 45 min con consumo &lt; 10 €, 90 min con consumo ≥ 10 €, o pases de 1h (3,50 €), Media Jornada (10 €) y Día Completo (16 €).</p>
            <p>• Guardamos tu mesa/puesto hasta <b>15 minutos</b> después de la hora reservada.</p>
        </div>
        """, unsafe_allow_html=True)
elif sec == "LINSTANT":
    st.subheader("🥂 Experiencias L'Instant & Tarifas Coworking")
    c_l1, c_l2 = st.columns(2)
    with c_l1:
        st.markdown("""
        <div class="item-card">
            <h4>📖 La Pausa entre Páginas — 11,50 €</h4>
            <p>1 bebida a elegir (café de especialidad, copa de vino o cóctel) + 1 bocadillo gourmet L'Instant.</p>
        </div>
        <div class="item-card">
            <h4>🥂 Entre Líneas (2 Personas) — 22,00 €</h4>
            <p>2 bebidas + 2 bocadillos gourmet + 1 postre artesanal a compartir.</p>
        </div>
        <div class="item-card">
            <h4>👑 El Último Capítulo (4 Personas) — 42,00 €</h4>
            <p>4 bebidas + 4 bocadillos gourmet + 2 postres artesanos.</p>
        </div>
        """, unsafe_allow_html=True)
    with c_l2:
        st.markdown("""
        <div class="item-card">
            <h4>💻 Tarifas Zona Coworking</h4>
            <p>• <b>Consumo &lt; 10 €:</b> 45 minutos incluidos + WiFi.</p>
            <p>• <b>Consumo ≥ 10 €:</b> 90 minutos incluidos + WiFi.</p>
            <p>• <b>Pase 1 Hora:</b> 3,50 €</p>
            <p>• <b>Pase Media Jornada (4h):</b> 10,00 €</p>
            <p>• <b>Pase Día Completo:</b> 16,00 €</p>
        </div>
        """, unsafe_allow_html=True)

elif sec == "LOCALIZACION":
    st.subheader("📍 Encuéntranos en Granada")
    st.markdown("""
    <div class="item-card">
        <h4>🐼 Aromas y Sabores — Granada Centro</h4>
        <p>🕒 <b>Horario:</b> Lunes a Domingo de 08:30 a 21:30 h.</p>
        <p>📍 <b>Ubicación:</b> Centro de Granada, España.</p>
        <p>📧 <b>Contacto:</b> joseepachas@gmail.com</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown(f"""
<a class="whatsapp-float" href="https://wa.me{TELEFONO_WHATSAPP}" target="_blank">
    💬 Reserva por WhatsApp
</a>
""", unsafe_allow_html=True)

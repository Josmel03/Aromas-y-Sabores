import streamlit as st
import os
import json
import base64
from urllib.parse import quote
from datetime import datetime

try:
    import pyodbc
    TIENE_PYODBC = True
except Exception:
    TIENE_PYODBC = False

st.set_page_config(page_title="Aromas y Sabores — Coffee, Brunch, Coworking & Tardeo Granada", page_icon="🐼", layout="wide")

st.markdown("""
<style>
    @import url('https://googleapis.com');

    .stApp {
        background-color: #0D0D0D !important;
        color: #F5F5F5 !important;
        font-family: 'Montserrat', sans-serif !important;
    }
    header[data-testid="stHeader"] { background: transparent !important; }

    .top-bar-lujo {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 16px 30px;
        background-color: #141414;
        border-bottom: 2px solid #C5A059;
        border-radius: 14px;
        margin-bottom: 22px;
    }
    .brand-lujo {
        font-family: 'Cormorant Garamond', serif;
        font-size: 32px;
        font-weight: 700;
        color: #FFFFFF !important;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    .brand-sub {
        color: #C5A059 !important;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 3px;
        text-transform: uppercase;
    }

    .hero-lujo {
        background: linear-gradient(135deg, #161616 0%, #1F2620 55%, #121212 100%);
        padding: 60px 38px;
        border-radius: 22px;
        border: 1px solid #C5A059;
        border-bottom: 6px solid #2E7D32;
        text-align: center;
        margin-bottom: 28px;
        box-shadow: 0 18px 45px rgba(0,0,0,0.75);
    }
    .hero-kicker {
        color: #C5A059 !important;
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 4px;
        text-transform: uppercase;
        margin-bottom: 12px;
    }
    .hero-lujo h1 {
        font-family: 'Cormorant Garamond', serif !important;
        color: #FFFFFF !important;
        font-size: 54px !important;
        font-weight: 700 !important;
        margin: 0 0 14px 0 !important;
        line-height: 1.1;
    }
    .hero-lujo p {
        color: #D8D8D8 !important;
        font-size: 17px !important;
        max-width: 780px;
        margin: 0 auto;
        line-height: 1.7;
    }

    .sec-kicker {
        color: #C5A059 !important;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 2px;
    }
    .sec-h2 {
        font-family: 'Cormorant Garamond', serif !important;
        color: #FFFFFF !important;
        font-size: 38px !important;
        font-weight: 700 !important;
        margin: 0 0 16px 0 !important;
    }

    .panel-lujo {
        background-color: #161616;
        color: #F5F5F5;
        padding: 26px 28px;
        border-radius: 18px;
        border: 1px solid #2C2C2C;
        border-left: 5px solid #C5A059;
        box-shadow: 0 10px 28px rgba(0,0,0,0.5);
        margin-bottom: 16px;
        line-height: 1.7;
    }
    .panel-lujo h3, .panel-lujo h4 {
        font-family: 'Cormorant Garamond', serif !important;
        color: #C5A059 !important;
        font-size: 26px !important;
        margin: 0 0 8px 0 !important;
    }
    .panel-lujo p, .panel-lujo b, .panel-lujo span { color: #EAEAEA !important; }

    .card-galeria {
        background-color: #161616;
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid #2C2C2C;
        margin-bottom: 16px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .card-galeria:hover { transform: translateY(-5px); border-color: #C5A059; }
    .card-galeria img { width: 100%; height: 210px; object-fit: cover; display: block; }
    .card-galeria-body { padding: 16px 18px; }
    .card-galeria-body h4 {
        font-family: 'Cormorant Garamond', serif !important;
        color: #FFFFFF !important;
        font-size: 23px !important;
        margin: 0 0 4px 0 !important;
    }
    .tag-oro {
        display: inline-block;
        border: 1px solid #C5A059;
        color: #C5A059 !important;
        font-size: 11px;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 20px;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-right: 6px;
    }
    .precio-oro {
        float: right;
        color: #81C784 !important;
        font-weight: 800;
        font-size: 18px;
    }

    button[data-baseweb="tab"] p { color: #FFFFFF !important; font-weight: 700; font-size: 15px; letter-spacing: 1px; }
    button[data-baseweb="tab"][aria-selected="true"] { border-bottom-color: #C5A059 !important; }

    div[data-testid="stForm"] {
        background-color: #161616 !important;
        color: #FFFFFF !important;
        border-radius: 18px !important;
        padding: 28px !important;
        border: 1px solid #C5A059 !important;
    }
    div[data-testid="stForm"] label, div[data-testid="stForm"] p,
    div[data-testid="stSelectbox"] > label p, div[data-testid="stTextInput"] > label p,
    div[data-testid="stRadio"] label p { color: #F5F5F5 !important; font-weight: 600; }
    input, div[data-baseweb="select"] > div {
        background-color: #222222 !important;
        color: #FFFFFF !important;
        border-color: #444444 !important;
    }
    div[data-testid="stFormSubmitButton"] > button, div.stButton > button {
        background-color: #2E7D32 !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        letter-spacing: 1px;
        border-radius: 10px !important;
        padding: 12px 18px !important;
        border: 1px solid #C5A059 !important;
    }
    div[data-testid="stFormSubmitButton"] > button:hover, div.stButton > button:hover {
        background-color: #C5A059 !important;
        color: #0D0D0D !important;
    }
    div[data-testid="stFormSubmitButton"] > button *, div.stButton > button * { color: #FFFFFF !important; }

    .btn-whatsapp-float {
        position: fixed;
        bottom: 24px;
        right: 24px;
        background-color: #25D366;
        color: #FFFFFF !important;
        padding: 14px 22px;
        border-radius: 50px;
        font-weight: 800;
        font-size: 15px;
        text-decoration: none !important;
        box-shadow: 0 8px 25px rgba(0,0,0,0.6);
        z-index: 9999;
        border: 2px solid #FFFFFF;
    }
    .btn-whatsapp-float:hover { transform: scale(1.05); }
</style>
""", unsafe_allow_html=True)
ruta_bd = os.path.abspath("Proyecto.accdb")
ARCHIVO_WEB_CACHE = "datos_web.json"
CARPETA_FOTOS = "Fotos_Carta"
os.makedirs(CARPETA_FOTOS, exist_ok=True)

def conectar():
    return pyodbc.connect(r"DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};" f"DBQ={ruta_bd};")

def cargar_datos_locales_o_nube():
    if TIENE_PYODBC and os.path.exists(ruta_bd):
        try:
            c = conectar()
            cur = c.cursor()
            cur.execute("SELECT * FROM Productos ORDER BY Id_Producto")
            cols = [d[0].lower() for d in cur.description]
            idx_img = next((i for i, col in enumerate(cols) if col in ["imagen", "foto", "url_imagen", "img"]), None)
            prods_raw = cur.fetchall()
            prods_lista = []
            for pr in prods_raw:
                prods_lista.append({
                    "id": pr[0],
                    "nombre": str(pr[1]),
                    "categoria": str(pr[2]) if len(pr) > 2 and pr[2] else "Especialidades",
                    "precio": float(pr[3] or 0),
                    "imagen": str(pr[idx_img] or "") if idx_img is not None else ""
                })
            cur.execute("SELECT Id_Puesto, Zona, Estado FROM Puestos_Coworking ORDER BY Id_Puesto")
            puestos_lista = [{"id": p[0], "zona": str(p[1]), "estado": str(p[2])} for p in cur.fetchall()]
            c.close()

            datos_sync = {"productos": prods_lista, "puestos": puestos_lista, "modo_vivo": True}
            with open(ARCHIVO_WEB_CACHE, "w", encoding="utf-8") as f:
                json.dump(datos_sync, f, ensure_ascii=False, indent=2)
            return datos_sync
        except Exception:
            pass

    if os.path.exists(ARCHIVO_WEB_CACHE):
        try:
            with open(ARCHIVO_WEB_CACHE, "r", encoding="utf-8") as f:
                d = json.load(f)
                d["modo_vivo"] = False
                return d
        except Exception:
            pass

    return {
        "modo_vivo": False,
        "puestos": [
            {"id": "CW-01", "zona": "Coworking Silencioso", "estado": "Libre"},
            {"id": "CW-02", "zona": "Coworking Silencioso", "estado": "Libre"},
            {"id": "SL-01", "zona": "Salón Principal", "estado": "Libre"},
            {"id": "SL-02", "zona": "Salón Principal", "estado": "Libre"}
        ],
        "productos": [
            {"id": 1, "nombre": "Café Espresso", "categoria": "Café", "precio": 2.00, "imagen": "Espresso.jpeg"},
            {"id": 2, "nombre": "Flat White", "categoria": "Café Especial", "precio": 3.20, "imagen": "Flat White.jpg"},
            {"id": 3, "nombre": "Café Irlandés", "categoria": "Café Premium", "precio": 6.50, "imagen": "Café Irlandés.jpg"},
            {"id": 4, "nombre": "Brunch Clásico", "categoria": "Brunch", "precio": 10.20, "imagen": ""},
            {"id": 5, "nombre": "Tostada Aguacate y Huevo Poché", "categoria": "Tostada", "precio": 6.80, "imagen": ""},
            {"id": 6, "nombre": "Tarta de Queso", "categoria": "Postre", "precio": 4.90, "imagen": ""}
        ]
    }

def imagen_local_a_base64(ruta_archivo):
    ext = os.path.splitext(ruta_archivo)[1].lower().replace(".", "")
    if ext == "jpg":
        ext = "jpeg"
    if ext not in ["jpeg", "png", "webp", "gif"]:
        ext = "jpeg"
    with open(ruta_archivo, "rb") as f:
        datos = base64.b64encode(f.read()).decode("utf-8")
    return f"data:image/{ext};base64,{datos}"

def obtener_foto_web(nombre_prod, valor_bd_img=""):
    val_bd = str(valor_bd_img or "").strip()
    if val_bd:
        if val_bd.startswith("http://") or val_bd.startswith("https://"):
            return val_bd
        for candidata in [os.path.join(CARPETA_FOTOS, val_bd), val_bd]:
            if os.path.exists(candidata) and os.path.isfile(candidata):
                return imagen_local_a_base64(candidata)
            for ext in [".jpg", ".jpeg", ".png", ".webp"]:
                if os.path.exists(candidata + ext):
                    return imagen_local_a_base64(candidata + ext)

    if os.path.exists(CARPETA_FOTOS):
        archivos = os.listdir(CARPETA_FOTOS)
        nom_low = nombre_prod.lower().strip()
        for arch in archivos:
            base_arch = os.path.splitext(arch)[0].lower().strip()
            if base_arch == nom_low:
                return imagen_local_a_base64(os.path.join(CARPETA_FOTOS, arch))
        for arch in archivos:
            base_arch = os.path.splitext(arch)[0].lower().strip()
            if len(base_arch) >= 4 and (base_arch in nom_low or nom_low in base_arch):
                return imagen_local_a_base64(os.path.join(CARPETA_FOTOS, arch))

    svg_panda = (
        "<svg xmlns='http://w3.org' width='400' height='220'>"
        "<rect width='100%' height='100%' fill='#1A1A1A'/>"
        "<text x='50%' y='46%' dominant-baseline='middle' text-anchor='middle' font-size='44'>🐼</text>"
        "<text x='50%' y='76%' dominant-baseline='middle' text-anchor='middle' fill='#C5A059' font-family='serif' font-size='18' font-weight='bold'>Aromas y Sabores</text>"
        "</svg>"
    )
    return "data:image/svg+xml;base64," + base64.b64encode(svg_panda.encode("utf-8")).decode("utf-8")

TEXTOS = {
    "ES": {
        "kicker": "GRANADA • SPECIALTY COFFEE • BRUNCH • COWORKING & TARDEO",
        "hero_t": "Café, brunch y buena compañía, el trío perfecto.",
        "hero_sub": "“Tu pausa favorita”. Aromas y Sabores es el acercamiento más placentero a un concepto donde la gastronomía de autor, el café de especialidad y un espacio coworking inspirador se unen en el centro de Granada.",
        "tabs": ["✨ EXPERIENCIA & GALERÍA", "📖 NUESTRA CARTA", "📅 RESERVAS", "📖 L'INSTANT & COWORKING", "📍 LOCALIZACIÓN"],
        "wa_btn": "💬 Reserva por WhatsApp"
    },
    "EN": {
        "kicker": "GRANADA • SPECIALTY COFFEE • BRUNCH • COWORKING & LOUNGE",
        "hero_t": "Coffee, brunch and great company, the perfect trio.",
        "hero_sub": "“Your favorite break”. Aromas y Sabores brings together signature brunch, specialty coffee, and an inspiring coworking space right in the heart of Granada.",
        "tabs": ["✨ EXPERIENCE & GALLERY", "📖 OUR MENU", "📅 RESERVATIONS", "📖 L'INSTANT & COWORKING", "📍 LOCATION"],
        "wa_btn": "💬 Book via WhatsApp"
    }
}
col_nav1, col_nav2 = st.columns([4, 1])
with col_nav1:
    st.markdown("""
    <div class="top-bar-lujo">
        <div>
            <div class="brand-lujo">🐼 AROMAS Y SABORES</div>
            <div class="brand-sub">“Tu pausa favorita” • Granada</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
with col_nav2:
    idioma = st.radio("Idioma", ["ES", "EN"], horizontal=True)

T = TEXTOS[idioma]
datos_web = cargar_datos_locales_o_nube()
productos = datos_web["productos"]
puestos = datos_web["puestos"]

# Botón flotante de WhatsApp estilo Grupo Paripé
msg_wa = quote("Hola Aromas y Sabores, me gustaría reservar una mesa / puesto de coworking.")
st.markdown(f'<a class="btn-whatsapp-float" href="https://wa.me{msg_wa}" target="_blank">{T["wa_btn"]}</a>', unsafe_allow_html=True)

st.markdown(f"""
<div class="hero-lujo">
    <div class="hero-kicker">{T['kicker']}</div>
    <h1>{T['hero_t']}</h1>
    <p>{T['hero_sub']}</p>
</div>
""", unsafe_allow_html=True)

@st.fragment(run_every="5s")
def disponibilidad_en_vivo():
    d_act = cargar_datos_locales_o_nube()
    pts = d_act["puestos"]
    cw_l = sum(1 for p in pts if p["estado"] == "Libre" and "coworking" in p["zona"].lower())
    sl_l = sum(1 for p in pts if p["estado"] == "Libre" and "coworking" not in p["zona"].lower())
    tag_vivo = "🟢 EN VIVO" if d_act.get("modo_vivo") else "🌐 ONLINE 24/7"

    k1, k2, k3 = st.columns(3)
    k1.markdown(f"<div class='panel-lujo'><h4>💻 Coworking ({tag_vivo})</h4><b style='font-size:24px; color:#81C784 !important;'>{cw_l} puestos libres</b><br><span>Fibra óptica + Enchufes individuales</span></div>", unsafe_allow_html=True)
    k2.markdown(f"<div class='panel-lujo'><h4>🪑 Salón & Brunch ({tag_vivo})</h4><b style='font-size:24px; color:#81C784 !important;'>{sl_l} mesas libres</b><br><span>Sin límite de estancia en zona salón</span></div>", unsafe_allow_html=True)
    k3.markdown("<div class='panel-lujo'><h4>🍸 Tardeo & L'Instant</h4><b style='font-size:22px; color:#C5A059 !important;'>Desde 11,50 €</b><br><span>Maridaje, bocadillos de autor y coctelería</span></div>", unsafe_allow_html=True)

disponibilidad_en_vivo()
st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs(T["tabs"])

with tab1:
    c_es1, c_es2 = st.columns(2)
    with c_es1:
        st.markdown("""
        <div class="panel-lujo">
            <div class="sec-kicker">DISFRUTANDO SABORES</div>
            <h3>Nos vas a querer mucho.</h3>
            <p>En <b>Aromas y Sabores</b> encontrarás exquisitez en la calidad de nuestra materia prima: cafés de especialidad seleccionados, tostadas gourmet, repostería artesanal y packs Brunch pensados para cada momento del día.</p>
        </div>
        """, unsafe_allow_html=True)
    with c_es2:
        st.markdown("""
        <div class="panel-lujo">
            <div class="sec-kicker">SOBRE NOSOTROS</div>
            <h3>Un refugio con alma Panda en Granada.</h3>
            <p>Hemos creado la combinación perfecta entre una cafetería de especialidad acogedora, un espacio de trabajo tranquilo con conectividad total y una propuesta de tardeo y cócteles única en la ciudad.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div class='sec-kicker'>GALERÍA DE IMÁGENES & SELECCIÓN</div><h2 class='sec-h2'>Nuestros Imprescindibles</h2>", unsafe_allow_html=True)
    galeria_items = [
        {"nombre": "Flat White", "tag": "Specialty Coffee", "precio": 3.20, "img": "Flat White.jpg"},
        {"nombre": "Café Irlandés", "tag": "Signature Premium", "precio": 6.50, "img": "Café Irlandés.jpg"},
        {"nombre": "Capuccino", "tag": "Barista Art", "precio": 2.60, "img": "Capuccino.jpg"}
    ]
    cols_gal = st.columns(3)
    for i, item in enumerate(galeria_items):
        foto_g = obtener_foto_web(item["nombre"], item["img"])
        with cols_gal[i]:
            st.markdown(f"""
            <div class="card-galeria">
                <img src="{foto_g}" alt="{item['nombre']}">
                <div class="card-galeria-body">
                    <h4>{item['nombre']}</h4>
                    <span class="tag-oro">{item['tag']}</span>
                    <span class="precio-oro">{item['precio']:.2f} €</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
with tab2:
    st.markdown("<div class='sec-kicker'>NUESTRAS CARTAS</div><h2 class='sec-h2'>Carta Digital — Aromas y Sabores</h2>", unsafe_allow_html=True)
    categorias_w = ["Todas las secciones"] + sorted(list({p["categoria"] for p in productos if p.get("categoria")}))
    fc1, fc2 = st.columns(2)
    cat_elegida = fc1.selectbox("Filtrar por sección", categorias_w)
    busqueda_w = fc2.text_input("Buscar producto", placeholder="Ej. Espresso, Brunch, Tostada, Tarta, Cóctel...")

    secciones_ver = categorias_w[1:] if cat_elegida == "Todas las secciones" else [cat_elegida]
    for sec in secciones_ver:
        prods_sec = [
            p for p in productos
            if p["categoria"] == sec and (not busqueda_w or busqueda_w.lower() in p["nombre"].lower())
        ]
        if prods_sec:
            st.markdown(f"<h3 style='font-family:Cormorant Garamond,serif; color:#C5A059 !important; font-size:30px; margin-top:18px;'>✨ {sec}</h3>", unsafe_allow_html=True)
            cols_c = st.columns(3)
            for idx_p, pr in enumerate(prods_sec):
                foto_p = obtener_foto_web(pr["nombre"], pr.get("imagen", ""))
                with cols_c[idx_p % 3]:
                    st.markdown(f"""
                    <div class="card-galeria">
                        <img src="{foto_p}" alt="{pr['nombre']}">
                        <div class="card-galeria-body">
                            <h4>{pr['nombre']}</h4>
                            <span class="tag-oro">{sec}</span>
                            <span class="precio-oro">{pr['precio']:.2f} €</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

with tab3:
    st.markdown("<div class='sec-kicker'>RESERVAS</div><h2 class='sec-h2'>Reserva tu Mesa o Puesto Coworking</h2>", unsafe_allow_html=True)
    opciones_puestos_w = {f"{p['id']} — {p['zona']} ({p['estado']})": p["id"] for p in puestos}

    with st.form("form_reservas_lujo"):
        r1, r2 = st.columns(2)
        nom_cliente_w = r1.text_input("Nombre completo y teléfono", placeholder="Ej. Sofía Martín — 600 123 456")
        puesto_sel_lbl = r2.selectbox("Zona / Puesto preferido", list(opciones_puestos_w.keys()))
        r3, r4 = st.columns(2)
        fecha_res_w = r3.date_input("Fecha de la reserva", value=datetime.now().date())
        hora_res_w = r4.time_input("Hora prevista de llegada", value=datetime.now().time())
        experiencia_w = st.selectbox("Experiencia que deseas disfrutar", [
            "Brunch de Autor / Desayuno",
            "Sesión Coworking / Estudio (Fibra + Enchufe)",
            "Experiencia L'Instant (Tardeo & Maridaje)",
            "Café de Especialidad y Repostería",
            "Celebración / Grupo"
        ])

        if st.form_submit_button("📌 CONFIRMAR RESERVA AHORA") and nom_cliente_w:
            puesto_id_w = opciones_puestos_w[puesto_sel_lbl]
            dt_res_w = datetime.combine(fecha_res_w, hora_res_w)

            if TIENE_PYODBC and os.path.exists(ruta_bd):
                try:
                    c = conectar()
                    cur_r = c.cursor()
                    cur_r.execute("SELECT Nombre_Cliente, Regreso_Estimado_Hora FROM Sesiones_Coworking WHERE Id_Puesto = ? AND Estado_Sesión = 'Activa'", (puesto_id_w,))
                    act_p = cur_r.fetchone()
                    cur_r.execute("SELECT Nombre_Cliente, Hora_Entrada FROM Sesiones_Coworking WHERE Id_Puesto = ? AND Estado_Sesión = 'Reservada'", (puesto_id_w,))
                    res_p = cur_r.fetchall()

                    conflicto = None
                    if act_p and act_p[1] and dt_res_w <= act_p[1]:
                        conflicto = f"ese puesto está ocupado hasta las {act_p[1].strftime('%H:%M')}"
                    if not conflicto:
                        for rx in res_p:
                            if rx[1] and abs((rx[1] - dt_res_w).total_seconds()) < 7200:
                                conflicto = f"ya existe una reserva cerca de las {rx[1].strftime('%H:%M')}"
                                break

                    if conflicto:
                        st.error(f"⛔ Lo sentimos, {conflicto}. Elige otra hora o puesto.")
                    else:
                        cur_r.execute("INSERT INTO Sesiones_Coworking (Id_Puesto, Nombre_Cliente, Movilidad_Acceso, Hora_Entrada, Estado_Sesión) VALUES (?, ?, ?, ?, 'Reservada')", (puesto_id_w, f"[WEB] {nom_cliente_w}", f"{puesto_sel_lbl} — {experiencia_w}", dt_res_w))
                        c.commit()
                        st.success(f"🎉 ¡Reserva confirmada para **{nom_cliente_w}** el **{fecha_res_w.strftime('%d/%m/%Y')}** a las **{hora_res_w.strftime('%H:%M')}** en **{puesto_sel_lbl}**!")
                    c.close()
                except Exception as e:
                    st.error(f"Error al guardar reserva: {e}")
            else:
                st.success(f"🎉 ¡Solicitud recibida para **{nom_cliente_w}** ({fecha_res_w.strftime('%d/%m/%Y')} a las {hora_res_w.strftime('%H:%M')} en **{puesto_sel_lbl}**)! Te confirmamos por WhatsApp en unos minutos.")

with tab4:
    st.markdown("<div class='sec-kicker'>EXPERIENCIAS EXCLUSIVAS</div><h2 class='sec-h2'>L'Instant & Tarifas Coworking</h2>", unsafe_allow_html=True)
    e1, e2 = st.columns(2)
    with e1:
        st.markdown("""
        <div class="panel-lujo">
            <h3>📖 Experiencia L'Instant (Tardeo)</h3>
            <p>• <b>1. Pausa entre Páginas (1 persona — 11,50 €):</b><br>1 bebida a elegir + 1 bocadillo formato L'Instant + pica-pica + toque dulce individual.</p>
            <p>• <b>2. Entre Líneas (2 personas — 22,00 €):</b><br>2 bebidas + 2 bocadillos enteros partidos formato L'Instant + pica-pica al centro + postre para compartir o individual y trufas.</p>
            <p>• <b>3. Último Capítulo (4 personas — 38,00 €):</b><br>4 bebidas + 3 o 4 bocadillos enteros partidos + doble pica-pica al centro + 2 postres y trufas.</p>
        </div>
        """, unsafe_allow_html=True)
    with e2:
        st.markdown("""
        <div class="panel-lujo">
            <h3>💻 Espacio Coworking Granada</h3>
            <p>• <b>Por Consumición:</b> 45 min incluidos con tu café o desayuno (ampliable automáticamente a 90 min al superar 10 € de consumo).</p>
            <p>• <b>Pase 1 Hora (3,50 €):</b> Acceso WiFi dedicado de alta velocidad + enchufe individual.</p>
            <p>• <b>Pase Media Jornada — 4h (10,00 €):</b> Ideal para mañanas o tardes de estudio y teletrabajo.</p>
            <p>• <b>Pase Día Completo (16,00 €):</b> Jornada completa sin interrupciones.</p>
        </div>
        """, unsafe_allow_html=True)

with tab5:
    st.markdown("<div class='sec-kicker'>VISÍTANOS</div><h2 class='sec-h2'>Ubicación & Horarios en Granada</h2>", unsafe_allow_html=True)
    u1, u2 = st.columns(2)
    with u1:
        st.markdown("""
        <div class="panel-lujo">
            <h3>📍 Dirección & Contacto</h3>
            <p><b>Aromas y Sabores — Granada</b></p>
            <p>Centro de Granada, 18001 Granada, España</p>
            <p>📞 <b>Teléfono / WhatsApp:</b> +34 670 000 000</p>
            <p>✉️ <b>Email:</b> joseepachas@gmail.com</p>
        </div>
        """, unsafe_allow_html=True)
    with u2:
        st.markdown("""
        <div class="panel-lujo">
            <h3>🕒 Horario de Apertura</h3>
            <p>• <b>Lunes a Viernes:</b> 08:30 — 22:30 h</p>
            <p>• <b>Sábados:</b> 09:00 — 23:30 h</p>
            <p>• <b>Domingos:</b> 09:00 — 22:00 h</p>
            <p><i>Desayunos • Brunch • Coworking • Tardeo L'Instant</i></p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='text-align:center; color:#888888; font-size:13px; margin-top:26px;'>© 2026 AROMAS Y SABORES GRANADA • “Tu pausa favorita”</div>", unsafe_allow_html=True)


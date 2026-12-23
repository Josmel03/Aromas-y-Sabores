import streamlit as st
import os
import json
import base64
import smtplib
from email.message import EmailMessage
from urllib.parse import quote
from datetime import datetime

try:
    if os.name == "nt":
        import pyodbc
        TIENE_PYODBC = True
    else:
        TIENE_PYODBC = False
except Exception:
    TIENE_PYODBC = False

st.set_page_config(page_title="Aromas y Sabores — Coffee, Brunch, Coworking & Tardeo Granada", page_icon="🐼", layout="wide")
st.markdown(
    "<style>"
    "@import url('https://googleapis.com');"
    ".stApp { background-color: #0D0D0D !important; color: #F5F5F5 !important; font-family: 'Montserrat', sans-serif !important; }"
    "header[data-testid='stHeader'], div[data-testid='stToolbar'], div[data-testid='stDecoration'] { display: none !important; visibility: hidden !important; }"
    "footer, #MainMenu, div[data-testid='stStatusWidget'] { display: none !important; visibility: hidden !important; }"
    "a[href*='streamlit.io'], a[href*='github.com'], [class*='viewerBadge'], [class*='profileContainer'], [class*='hostMenu'] { display: none !important; visibility: hidden !important; opacity: 0 !important; pointer-events: none !important; }"
    "div[data-testid='stAppDeployButton'], div[data-testid='stSidebarCollapsedControl'], [data-testid='manage-app-button'] { display: none !important; visibility: hidden !important; opacity: 0 !important; pointer-events: none !important; }"
    ".top-bar-lujo { display: flex; justify-content: space-between; align-items: center; padding: 16px 30px; background-color: #141414; border-bottom: 2px solid #C5A059; border-radius: 14px; margin-bottom: 22px; }"
    ".brand-lujo { font-family: 'Cormorant Garamond', serif; font-size: 32px; font-weight: 700; color: #FFFFFF !important; letter-spacing: 2px; text-transform: uppercase; }"
    ".brand-sub { color: #C5A059 !important; font-size: 12px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; }"
    ".hero-lujo { background: linear-gradient(135deg, #161616 0%, #1F2620 55%, #121212 100%); padding: 60px 38px; border-radius: 22px; border: 1px solid #C5A059; border-bottom: 6px solid #2E7D32; text-align: center; margin-bottom: 28px; box-shadow: 0 18px 45px rgba(0,0,0,0.75); }"
    ".hero-kicker { color: #C5A059 !important; font-size: 13px; font-weight: 700; letter-spacing: 4px; text-transform: uppercase; margin-bottom: 12px; }"
    ".hero-lujo h1 { font-family: 'Cormorant Garamond', serif !important; color: #FFFFFF !important; font-size: 54px !important; font-weight: 700 !important; margin: 0 0 14px 0 !important; line-height: 1.1; }"
    ".hero-lujo p { color: #D8D8D8 !important; font-size: 17px !important; max-width: 780px; margin: 0 auto; line-height: 1.7; }"
    ".sec-kicker { color: #C5A059 !important; font-size: 12px; font-weight: 700; letter-spacing: 3px; text-transform: uppercase; margin-bottom: 2px; }"
    ".sec-h2 { font-family: 'Cormorant Garamond', serif !important; color: #FFFFFF !important; font-size: 38px !important; font-weight: 700 !important; margin: 0 0 16px 0 !important; }"
    ".panel-lujo { background-color: #161616; color: #F5F5F5; padding: 26px 28px; border-radius: 18px; border: 1px solid #2C2C2C; border-left: 5px solid #C5A059; box-shadow: 0 10px 28px rgba(0,0,0,0.5); margin-bottom: 16px; line-height: 1.7; }"
    ".panel-espacio { background-color: #161616; color: #F5F5F5; border-radius: 18px; overflow: hidden; border: 1px solid #2C2C2C; border-bottom: 5px solid #C5A059; box-shadow: 0 10px 28px rgba(0,0,0,0.55); margin-bottom: 16px; }"
    ".panel-espacio img { width: 100%; height: 220px; object-fit: cover; display: block; }"
    ".panel-espacio-body { padding: 22px 24px; line-height: 1.65; }"
    ".panel-espacio-body h3 { font-family: 'Cormorant Garamond', serif !important; color: #C5A059 !important; font-size: 26px !important; margin: 0 0 8px 0 !important; }",
    unsafe_allow_html=True
)
st.markdown(
    "<style>"
    ".panel-lujo h3, .panel-lujo h4 { font-family: 'Cormorant Garamond', serif !important; color: #C5A059 !important; font-size: 26px !important; margin: 0 0 8px 0 !important; }"
    ".panel-lujo p, .panel-lujo b, .panel-lujo span, .panel-espacio-body p { color: #EAEAEA !important; }"
    ".card-link-instant { text-decoration: none !important; display: block; margin-bottom: 18px; }"
    ".card-galeria { background-color: #161616; border-radius: 16px; overflow: hidden; border: 1px solid #2C2C2C; border-bottom: 4px solid #2E7D32; box-shadow: 0 8px 22px rgba(0,0,0,0.55); transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease; cursor: pointer; }"
    ".card-galeria:hover { transform: translateY(-5px) scale(1.015); border-color: #C5A059; box-shadow: 0 14px 30px rgba(197, 160, 89, 0.28); }"
    ".card-galeria img { width: 100%; height: 215px; object-fit: cover; display: block; }"
    ".card-galeria-body { padding: 16px 18px; }"
    ".card-galeria-body h4 { font-family: 'Cormorant Garamond', serif !important; color: #FFFFFF !important; font-size: 23px !important; margin: 0 0 6px 0 !important; }"
    ".tag-oro { display: inline-block; border: 1px solid #C5A059; color: #C5A059 !important; font-size: 11px; font-weight: 700; padding: 3px 10px; border-radius: 20px; text-transform: uppercase; letter-spacing: 1px; margin-right: 6px; }"
    ".precio-oro { float: right; color: #81C784 !important; font-weight: 800; font-size: 18px; }"
    ".modal-instant-overlay { position: fixed; top: 0; left: 0; right: 0; bottom: 0; z-index: 99999; display: none; align-items: center; justify-content: center; padding: 20px; }"
    ".modal-instant-overlay:target { display: flex !important; }"
    ".modal-backdrop-close { position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(0, 0, 0, 0.86); backdrop-filter: blur(5px); z-index: 1; cursor: pointer; }"
    ".modal-instant-box { background-color: #161616; color: #F5F5F5; border: 2px solid #C5A059; border-radius: 22px; max-width: 720px; width: 100%; max-height: 90vh; overflow-y: auto; padding: 42px 30px 26px 30px; box-shadow: 0 20px 60px rgba(0,0,0,0.95); position: relative; z-index: 2; }",
    unsafe_allow_html=True
)
st.markdown(
    "<style>"
    ".modal-x-top { position: absolute; top: 12px; right: 16px; width: 36px; height: 36px; line-height: 34px; text-align: center; border-radius: 50%; background-color: #222222; border: 1px solid #C5A059; color: #C5A059 !important; text-decoration: none !important; font-size: 18px; font-weight: 800; transition: all 0.15s ease; }"
    ".modal-x-top:hover { background-color: #C5A059; color: #0D0D0D !important; }"
    ".modal-instant-img-wrap { background-color: #0B0B0B; border-radius: 14px; border: 1px solid #2A2A2A; padding: 10px; text-align: center; margin-bottom: 16px; }"
    ".modal-instant-img-wrap img { max-width: 100%; max-height: 350px; object-fit: contain; border-radius: 10px; }"
    ".modal-sugerencia { font-style: italic; color: #E5C98B !important; font-size: 15px; margin: 8px 0 14px 0; line-height: 1.55; }"
    ".modal-vinetas-box { background-color: #1F1F1F; border-left: 4px solid #2E7D32; border-radius: 12px; padding: 14px 18px; margin-bottom: 18px; }"
    ".modal-vinetas-box ul { margin: 8px 0 0 0; padding-left: 20px; }"
    ".modal-vinetas-box li { color: #EAEAEA !important; font-size: 15px; margin-bottom: 6px; line-height: 1.5; }"
    ".btn-cerrar-modal { display: block; text-align: center; background-color: #2E7D32; color: #FFFFFF !important; text-decoration: none !important; font-weight: 800; padding: 12px; border-radius: 10px; border: 1px solid #C5A059; letter-spacing: 1px; }"
    ".btn-cerrar-modal:hover { background-color: #C5A059; color: #0D0D0D !important; }"
    "button[data-baseweb='tab'] p { color: #FFFFFF !important; font-weight: 700; font-size: 15px; letter-spacing: 1px; }"
    "button[data-baseweb='tab'][aria-selected='true'] { border-bottom-color: #C5A059 !important; }"
    "div[data-testid='stForm'] { background-color: #161616 !important; color: #FFFFFF !important; border-radius: 18px !important; padding: 28px !important; border: 1px solid #C5A059 !important; }"
    "div[data-testid='stForm'] label, div[data-testid='stForm'] p, div[data-testid='stSelectbox'] > label p, div[data-testid='stTextInput'] > label p, div[data-testid='stDateInput'] > label p, div[data-testid='stRadio'] label p { color: #F5F5F5 !important; font-weight: 600; }"
    "input, div[data-baseweb='select'] > div, div[data-baseweb='base-input'], div[data-baseweb='input'] { background-color: #222222 !important; color: #FFFFFF !important; -webkit-text-fill-color: #FFFFFF !important; border-color: #444444 !important; }"
    "div[data-testid='stFormSubmitButton'] > button, div.stButton > button { background-color: #2E7D32 !important; color: #FFFFFF !important; font-weight: 700 !important; letter-spacing: 1px; border-radius: 10px !important; padding: 12px 18px !important; border: 1px solid #C5A059 !important; }"
    "div[data-testid='stFormSubmitButton'] > button:hover, div.stButton > button:hover { background-color: #C5A059 !important; color: #0D0D0D !important; }"
    "div[data-testid='stFormSubmitButton'] > button *, div.stButton > button * { color: #FFFFFF !important; }"
    ".btn-whatsapp-float { position: fixed; bottom: 68px; right: 24px; background-color: #25D366; color: #FFFFFF !important; padding: 14px 22px; border-radius: 50px; font-weight: 800; font-size: 15px; text-decoration: none !important; box-shadow: 0 8px 25px rgba(0,0,0,0.6); z-index: 999999; border: 2px solid #FFFFFF; }"
    ".btn-whatsapp-float:hover { transform: scale(1.05); }"
    "</style>",
    unsafe_allow_html=True
)

CARPETA = os.path.dirname(os.path.abspath(__file__))
ruta_bd = os.path.join(CARPETA, "Proyecto.accdb")
ARCHIVO_WEB_CACHE = os.path.join(CARPETA, "datos_web.json")
CARPETA_FOTOS = os.path.join(CARPETA, "Fotos_Carta")
ARCHIVO_HISTORIAL_RES = os.path.join(CARPETA, "historial_reservas.json")
GMAIL_DESTINO = "joseepachas@gmail.com"
TELEFONO_WHATSAPP = "3467669838"
os.makedirs(CARPETA_FOTOS, exist_ok=True)
FICHAS_DETALLE = {
    "brunch clásico": {
        "sugerencia": "Pensado para quienes buscan el ritual matinal perfecto en Granada: reconfortante, equilibrado y con el aroma del café recién molido.",
        "vinetas": [
            "☕ Bebida caliente de especialidad: Café con Leche aterciopelado, Cortado o Espresso.",
            "🥪 Tostada Gratinada en pan artesanal de masa madre con mezcla fundente de quesos.",
            "🍰 Porción cremosa de Tarta de Queso horneada a baja temperatura con frutos rojos."
        ]
    },
    "brunch mediterráneo": {
        "sugerencia": "Un homenaje luminoso a los sabores del sur: notas cítricas, frescura herbal y extracción en frío para los días soleados.",
        "vinetas": [
            "🧊 Bebida refrescante de autor: Cold Brew macerado 16 horas o Espresso Tonic con piel de naranja.",
            "🍅 Tostada Mediterránea con tomate natural rallado al momento, AOVE virgen extra y orégano fresco.",
            "🍋 Tarta artesanal de Limón y Merengue italiano ligeramente caramelizado."
        ]
    },
    "brunch dulce": {
        "sugerencia": "Diseñado para paladares golosos que disfrutan del juego entre lo salado del queso curado y la dulzura floral de la miel de Granada.",
        "vinetas": [
            "🍯 Café Bombón intenso o Dirty Chai Latte con especias aromáticas y shot de espresso.",
            "🧀 Tostada de Queso de Cabra fundido, nueces tostadas y miel pura de la Alpujarra.",
            "🍨 Postre a elegir entre nuestra jugosa Tarta Tres Leches o Copa de Helado artesano."
        ]
    },
    "brunch eggs style": {
        "sugerencia": "Nuestro icono internacional para mañanas sin prisas: cremosidad, proteína y técnica barista en cada bocado.",
        "vinetas": [
            "🥛 Flat White con microespuma sedosa o Cappuccino tradicional espolvoreado con cacao.",
            "🥑 Tostada rústica de aguacate Hass laminado, semillas tostadas y huevo poché al punto.",
            "🍫 Brownie húmedo de chocolate negro 70% o Copa de Helado."
        ]
    },
    "brunch saludable": {
        "sugerencia": "Vitalidad en estado puro: ligero, vibrante y lleno de antioxidantes para cuidarte mientras disfrutas.",
        "vinetas": [
            "💧 Café filtrado Batch Brew de origen único (notas florales) o Café Americano.",
            "🥭 Tostada fresca con crema suave de aguacate, dados de mango maduro y toque cítrico.",
            "🍋 Porción ligera de Tarta de Limón y Merengue."
        ]
    },
    "brunch dublin velvet": {
        "sugerencia": "Nuestra propuesta más sofisticada y contundente, creada para celebrar una ocasión especial o regalarte un homenaje inolvidable.",
        "vinetas": [
            "🥃 Auténtico Café Irlandés con whiskey, azúcar moreno caramelizado y nata fría semimontada.",
            "🥩 Tostada Ibérica de jamón curado sobre tomate natural o Tostada Alpujarreña.",
            "🍫 Porción intensa de Tarta 3 Chocolates de textura fundente."
        ]
    }
}
FICHAS_DETALLE.update({
    "pausa entre páginas": {
        "sugerencia": "El ritual individual de tardeo L'Instant: desconecta del reloj con un buen libro, una copa y bocados llenos de sabor.",
        "vinetas": [
            "🍷 1 bebida a elegir (copa de vino seleccionado, cóctel suave, café de especialidad o refresco).",
            "🥖 1 bocadillo formato L'Instant recién horneado con relleno gourmet.",
            "🫒 Pica-pica salado individual al centro.",
            "🍫 Toque dulce final con trufa artesanal."
        ]
    },
    "entre líneas": {
        "sugerencia": "Pensado para compartir confidencias en pareja o con tu mejor compañía durante la hora dorada de la tarde.",
        "vinetas": [
            "🥂 2 bebidas a elegir de nuestra carta de tardeo, vinos o cafés especiales.",
            "🥖 2 bocadillos enteros partidos en formato L'Instant para degustar ambos sabores.",
            "🫒 Pica-pica gourmet al centro para compartir.",
            "🍰 Postre artesanal para compartir (o individual) + trufas de cacao."
        ]
    },
    "último capítulo": {
        "sugerencia": "La experiencia social definitiva de L'Instant para grupos de 4 personas: brindis, charla sin prisas y degustación completa.",
        "vinetas": [
            "🥂 4 bebidas a elegir de toda nuestra bodega, coctelería o cafés.",
            "🥖 3 o 4 bocadillos enteros partidos en formato L'Instant.",
            "🫒 Doble pica-pica gourmet al centro para compartir.",
            "🍰 2 postres artesanos + selección de trufas."
        ]
    },
    "flat white": {
        "sugerencia": "El favorito de los amantes del café de especialidad: doble extracción intensa abrazada por una crema sedosa.",
        "vinetas": [
            "☕ Doble shot de ristretto extraído con precisión.",
            "🥛 Microespuma fina que potencia el dulzor natural de la lactosa (o bebida vegetal).",
            "🎨 Servido con arte latte por nuestros baristas."
        ]
    },
    "café irlandés": {
        "sugerencia": "Elegancia clásica en copa caliente: el contraste térmico entre el café espirituoso y la nata fría es pura magia.",
        "vinetas": [
            "☕ Doble espresso caliente de especialidad.",
            "🥃 Whiskey irlandés seleccionado y azúcar moreno.",
            "☁️ Coronado con una capa densa y fría de nata ligeramente montada."
        ]
    }
})

def obtener_ficha_producto(nombre_prod, categoria_prod=""):
    nom_low = nombre_prod.lower().strip()
    if nom_low in FICHAS_DETALLE:
        return FICHAS_DETALLE[nom_low]
    for clave, info in FICHAS_DETALLE.items():
        if clave in nom_low:
            return info
    return {
        "sugerencia": f"Una creación artesanal de Aromas y Sabores ({categoria_prod}) pensada para convertir tu visita en tu pausa favorita.",
        "vinetas": [
            f"✨ Especialidad: {nombre_prod}.",
            "🌿 Elaborado al momento con materia prima fresca y de primera calidad.",
            "🏡 Disponible para disfrutar en nuestro salón, zona coworking o para llevar."
        ]
    }
def conectar():
    return pyodbc.connect(r"DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};" f"DBQ={ruta_bd};")

def limpiar_nombre_zona(id_puesto, zona_raw):
    pid = str(id_puesto).upper()
    z = str(zona_raw or "").strip()
    if pid.startswith("CW") or "silencio" in z.lower() or "coworking" in z.lower():
        return "Coworking"
    return z or "Salón"

@st.cache_data(ttl=10, show_spinner=False)
def cargar_datos_locales_o_nube():
    if TIENE_PYODBC and os.path.exists(ruta_bd):
        try:
            c = conectar()
            cur = c.cursor()
            cur.execute("SELECT * FROM Productos ORDER BY Id_Producto")
            cols = list(map(lambda d: d[0].lower(), cur.description))
            idx_img = next((i for i, col in enumerate(cols) if col in ("imagen", "foto", "url_imagen", "img")), None)
            prods_raw = cur.fetchall()
            prods_lista = list()
            for pr in prods_raw:
                fila = tuple(pr)
                prods_lista.append({
                    "id": fila[0],
                    "nombre": str(fila[1]),
                    "categoria": str(fila[2]) if len(fila) > 2 and fila[2] else "Especialidades",
                    "precio": float(fila[3] or 0),
                    "imagen": str(fila[idx_img] or "") if idx_img is not None else ""
                })

            cur.execute("SELECT Id_Puesto, Estado_Sesión, Hora_Entrada FROM Sesiones_Coworking WHERE Estado_Sesión IN ('Activa', 'Reservada')")
            ses_activas = cur.fetchall()
            hoy_fecha = datetime.now().date()
            puestos_ocupados_o_res = {}
            for s in ses_activas:
                pid_s, est_s, h_ent = s[0], str(s[1]), s[2]
                if est_s == "Activa":
                    puestos_ocupados_o_res[pid_s] = "Ocupado"
                elif est_s == "Reservada" and h_ent and h_ent.date() == hoy_fecha:
                    if pid_s not in puestos_ocupados_o_res:
                        puestos_ocupados_o_res[pid_s] = f"Reservado ({h_ent.strftime('%H:%M')})"

            cur.execute("SELECT Id_Puesto, Zona, Estado FROM Puestos_Coworking ORDER BY Id_Puesto")
            puestos_lista = list()
            for p in cur.fetchall():
                pid_p = p[0]
                est_bd = str(p[2])
                if est_bd != "Libre":
                    estado_real = "Ocupado"
                elif pid_p in puestos_ocupados_o_res:
                    estado_real = puestos_ocupados_o_res[pid_p]
                else:
                    estado_real = "Libre"
                puestos_lista.append({
                    "id": pid_p,
                    "zona": limpiar_nombre_zona(pid_p, p[1]),
                    "estado": estado_real
                })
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
                for pt in d.get("puestos", ()):
                    pt["zona"] = limpiar_nombre_zona(pt.get("id", ""), pt.get("zona", ""))
                return d
        except Exception:
            pass

    return {"modo_vivo": False, "puestos": list(), "productos": list()}
@st.cache_data(show_spinner=False)
def imagen_local_a_base64(ruta_archivo):
    try:
        import cv2
        img = cv2.imread(ruta_archivo)
        if img is not None:
            h, w = img.shape[:2]
            if w > 480:
                nuevo_h = int(h * (480 / w))
                img = cv2.resize(img, (480, nuevo_h), interpolation=cv2.INTER_AREA)
            ok, buf = cv2.imencode(".jpg", img, list((int(cv2.IMWRITE_JPEG_QUALITY), 75)))
            if ok:
                datos = base64.b64encode(buf.tobytes()).decode("utf-8")
                return f"data:image/jpeg;base64,{datos}"
    except Exception:
        pass

    ext = os.path.splitext(ruta_archivo)[1].lower().replace(".", "")
    if ext == "jpg":
        ext = "jpeg"
    if ext not in ("jpeg", "png", "webp", "gif"):
        ext = "jpeg"
    with open(ruta_archivo, "rb") as f:
        datos = base64.b64encode(f.read()).decode("utf-8")
    return f"data:image/{ext};base64,{datos}"

@st.cache_data(show_spinner=False)
def obtener_foto_web(nombre_prod, valor_bd_img=""):
    val_bd = str(valor_bd_img or "").strip()
    if val_bd:
        if val_bd.startswith("http://") or val_bd.startswith("https://"):
            return val_bd
        for candidata in (os.path.join(CARPETA_FOTOS, val_bd), val_bd):
            if os.path.exists(candidata) and os.path.isfile(candidata):
                return imagen_local_a_base64(candidata)
            for ext in (".jpg", ".jpeg", ".png", ".webp"):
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

def notificar_reserva_gmail(cliente, telefono, puesto_lbl, fecha_str, hora_str, experiencia):
    clave_smtp = os.environ.get("GMAIL_CLAVE_APP", "").strip()
    try:
        if not clave_smtp and "GMAIL_CLAVE_APP" in st.secrets:
            clave_smtp = str(st.secrets["GMAIL_CLAVE_APP"]).strip()
    except Exception:
        pass
    if not clave_smtp:
        return False, "Pulsa 'Save changes' en Settings -> Secrets de Streamlit Cloud."
    try:
        pid_limpio = puesto_lbl.split(" (")[0].strip()
        msg = EmailMessage()
        msg["Subject"] = f"📅 Nueva Reserva Web: {cliente} ({fecha_str} {hora_str})"
        msg["From"] = GMAIL_DESTINO
        msg["To"] = GMAIL_DESTINO
        msg.set_content(
            f"NUEVA RESERVA DESDE LA WEB — AROMAS Y SABORES\n\n"
            f"• Cliente: {cliente}\n"
            f"• Teléfono: {telefono}\n"
            f"• Zona / Puesto: {puesto_lbl}\n"
            f"• Fecha y Hora: {fecha_str} a las {hora_str}\n"
            f"• Experiencia: {experiencia}\n\n"
            f"[SYNC_WEB|{pid_limpio}|{puesto_lbl}|{cliente} — {telefono}|{fecha_str}|{hora_str}|{experiencia}]"
        )
        host_smtp = "smtp." + "gmail.com"
        with smtplib.SMTP_SSL(host_smtp, 465) as smtp:
            smtp.login(GMAIL_DESTINO, clave_smtp.replace(" ", ""))
            smtp.send_message(msg)
        return True, "Correo enviado."
    except Exception as e:
        return False, f"Error SMTP: {e}"

def generar_html_tarjeta_y_modal(modal_id, nombre, categoria, precio, foto_url):
    ficha = obtener_ficha_producto(nombre, categoria)
    items_li = "".join(list("<li>" + v + "</li>" for v in ficha["vinetas"]))
    bloque_card = (
        f'<a class="card-link-instant" href="#{modal_id}">'
        f'<div class="card-galeria"><img loading="lazy" src="{foto_url}" alt="{nombre}">'
        f'<div class="card-galeria-body"><h4>{nombre}</h4>'
        f'<span class="tag-oro">{categoria}</span>'
        f'<span class="precio-oro">{precio:.2f} €</span></div></div></a>'
    )
    bloque_modal = (
        f'<div id="{modal_id}" class="modal-instant-overlay">'
        f'<a class="modal-backdrop-close" href="#!"></a>'
        f'<div class="modal-instant-box">'
        f'<a class="modal-x-top" href="#!" title="Cerrar">✕</a>'
        f'<div class="modal-instant-img-wrap"><img loading="lazy" src="{foto_url}" alt="{nombre}"></div>'
        f'<span class="tag-oro">{categoria}</span>'
        f'<span class="precio-oro" style="font-size:24px;">{precio:.2f} €</span>'
        f'<h2 style="font-family:Cormorant Garamond,serif; font-size:36px; margin:10px 0 4px 0; color:#FFFFFF;">{nombre}</h2>'
        f'<div class="modal-sugerencia">✨ {ficha["sugerencia"]}</div>'
        f'<div class="modal-vinetas-box"><b>✨ Qué incluye y sugerencia:</b><ul>{items_li}</ul></div>'
        f'<a class="btn-cerrar-modal" href="#!">CERRAR</a>'
        f'</div></div>'
    )
    return bloque_card + bloque_modal
TEXTOS = {
    "ES": {
        "wa_btn": "💬 Reserva por WhatsApp",
        "kicker": "GRANADA • SPECIALTY COFFEE • BRUNCH • COWORKING & TARDEO",
        "hero_t": "Café, brunch y buena compañía, el trío perfecto.",
        "hero_p": "Tu pausa favorita en el corazón de Granada. Un espacio elegante donde el aroma del café de especialidad, el brunch artesanal, el coworking de alto rendimiento y nuestras tardes de L'Instant se encuentran.",
        "tabs": ("🏛️ NUESTRO ESPACIO", "📖 CARTA & L'INSTANT", "📅 RESERVAS", "✨ EXPERIENCIAS", "📍 UBICACIÓN")
    },
    "EN": {
        "wa_btn": "💬 Book via WhatsApp",
        "kicker": "GRANADA • SPECIALTY COFFEE • BRUNCH • COWORKING & TARDEO",
        "hero_t": "Coffee, brunch and good company, the perfect trio.",
        "hero_p": "Your favorite pause in the heart of Granada. An elegant space where specialty coffee, artisan brunch, high-speed coworking and our L'Instant afternoon pairings come together.",
        "tabs": ("🏛️ OUR SPACE", "📖 MENU & L'INSTANT", "📅 BOOKINGS", "✨ EXPERIENCES", "📍 LOCATION")
    }
}

col_top1, col_top2 = st.columns((4.5, 1))
with col_top2:
    idioma = st.radio("Idioma / Language", ("ES", "EN"), horizontal=True, label_visibility="collapsed")
t = TEXTOS[idioma]

datos = cargar_datos_locales_o_nube()
productos = datos.get("productos", list())
puestos = datos.get("puestos", list())

wa_msg = quote("Hola Aromas y Sabores, me gustaría reservar una mesa / puesto en Granada.")
url_wa_float = "https://api.whatsapp." + f"com/send?phone={TELEFONO_WHATSAPP}&text={wa_msg}"
st.markdown(f'<a class="btn-whatsapp-float" href="{url_wa_float}" target="_blank" rel="noopener noreferrer">{t["wa_btn"]}</a>', unsafe_allow_html=True)

st.markdown(
    f"<div class='top-bar-lujo'><div><div class='brand-lujo'>🐼 AROMAS Y SABORES</div><div class='brand-sub'>GRANADA • EST. 2026</div></div>"
    f"<div style='text-align:right; color:#C5A059; font-weight:700; font-size:13px;'>“TU PAUSA FAVORITA”</div></div>",
    unsafe_allow_html=True
)

st.markdown(
    f"<div class='hero-lujo'><div class='hero-kicker'>{t['kicker']}</div>"
    f"<h1>{t['hero_t']}</h1><p>{t['hero_p']}</p></div>",
    unsafe_allow_html=True
)

tab1, tab2, tab3, tab4, tab5 = st.tabs(t["tabs"])

with tab1:
    st.markdown("<div class='sec-kicker'>FILOSOFÍA & AMBIENTE</div><h2 class='sec-h2'>Tres Mundos en un Mismo Lugar</h2>", unsafe_allow_html=True)
    foto_esp_1 = obtener_foto_web("Brunch Clásico", "Brunch")
    foto_esp_2 = obtener_foto_web("Flat White", "cafes")
    foto_esp_3 = obtener_foto_web("Pausa entre Páginas", "instant")

    c_e1, c_e2, c_e3 = st.columns(3)
    with c_e1:
        st.markdown(
            f"<div class='panel-espacio'><img src='{foto_esp_1}' alt='Specialty Coffee & Brunch'>"
            f"<div class='panel-espacio-body'><h3>☕ Specialty Coffee & Brunch</h3>"
            f"<p>Granos seleccionados de tueste artesanal, extracciones precisas y desayunos elaborados al momento con producto fresco de Granada.</p></div></div>",
            unsafe_allow_html=True
        )
    with c_e2:
        st.markdown(
            f"<div class='panel-espacio'><img src='{foto_esp_2}' alt='Coworking & Estudio'>"
            f"<div class='panel-espacio-body'><h3>💻 Coworking & Estudio</h3>"
            f"<p>Puestos equipados con fibra simétrica, enchufes individuales e iluminación cálida para trabajar o estudiar sin interrupciones.</p></div></div>",
            unsafe_allow_html=True
        )
    with c_e3:
        st.markdown(
            f"<div class='panel-espacio'><img src='{foto_esp_3}' alt='Tardeo L Instant'>"
            f"<div class='panel-espacio-body'><h3>🍷 Tardeo L'Instant</h3>"
            f"<p>Cuando cae la tarde, el ritmo baja: maridajes de vinos, cócteles suaves y bocadillos gourmet diseñados para compartir.</p></div></div>",
            unsafe_allow_html=True
        )

with tab2:
    st.markdown("<div class='sec-kicker'>GASTRONOMÍA</div><h2 class='sec-h2'>Nuestra Carta Artesanal</h2>", unsafe_allow_html=True)
    lista_cats_unicas = list()
    for p in productos:
        cat_p = p.get("categoria", "Especialidades")
        if cat_p not in lista_cats_unicas:
            lista_cats_unicas.append(cat_p)
    categorias_w = list(("Todas las secciones",)) + lista_cats_unicas

    fc1, fc2 = st.columns(2)
    cat_elegida = fc1.selectbox("Filtrar por sección", categorias_w, index=0)
    busqueda_w = fc2.text_input("Buscar producto", placeholder="Ej. Espresso, Brunch, Tostada, Tarta, Cóctel...")

    secciones_ver = lista_cats_unicas if (cat_elegida == "Todas las secciones" or busqueda_w.strip()) else (cat_elegida,)
    for sec in secciones_ver:
        prods_sec = list(p for p in productos if p["categoria"] == sec and (not busqueda_w or busqueda_w.lower() in p["nombre"].lower()))
        if prods_sec:
            st.markdown(f"<h3 style='font-family:Cormorant Garamond,serif; color:#C5A059 !important; font-size:30px; margin-top:18px;'>✨ {sec}</h3>", unsafe_allow_html=True)
            cols_c = st.columns(3)
            for idx_p, pr in enumerate(prods_sec):
                foto_p = obtener_foto_web(pr["nombre"], pr.get("imagen", ""))
                modal_uid = f"prod_{pr['id']}_{idx_p}"
                with cols_c[idx_p % 3]:
                    st.markdown(generar_html_tarjeta_y_modal(modal_uid, pr["nombre"], sec, pr["precio"], foto_p), unsafe_allow_html=True)
with tab3:
    st.markdown("<div class='sec-kicker'>RESERVAS</div><h2 class='sec-h2'>Reserva tu Mesa o Puesto Coworking</h2>", unsafe_allow_html=True)
    if st.session_state.get("reserva_web_ok"):
        st.success(st.session_state.pop("reserva_web_ok"))

    opciones_puestos_w = {f"{p['id']} ({p['zona']})": p["id"] for p in puestos}

    r_top1, r_top2 = st.columns(2)
    puesto_sel_lbl = r_top1.selectbox("Zona / Puesto preferido", list(opciones_puestos_w.keys()), key="sel_puesto_web_res")
    fecha_res_w = r_top2.date_input("Fecha de la reserva", value=datetime.now().date(), min_value=datetime.now().date(), key="fec_puesto_web_res")
    puesto_id_w = opciones_puestos_w[puesto_sel_lbl]
    fecha_str_sel = fecha_res_w.strftime("%d/%m/%Y")

    horas_reservadas_dia = list()
    if os.path.exists(ARCHIVO_HISTORIAL_RES):
        try:
            with open(ARCHIVO_HISTORIAL_RES, "r", encoding="utf-8") as f_h:
                for item_h in json.load(f_h):
                    if item_h.get("fecha") == fecha_str_sel and str(item_h.get("mesa", "")).startswith(puesto_id_w):
                        hh_r, mm_r = map(int, str(item_h.get("hora", "00:00")).split(":"))
                        horas_reservadas_dia.append(hh_r * 60 + mm_r)
        except Exception:
            pass

    if TIENE_PYODBC and os.path.exists(ruta_bd):
        try:
            c_chk = conectar()
            cur_chk = c_chk.cursor()
            cur_chk.execute("SELECT Hora_Entrada FROM Sesiones_Coworking WHERE Id_Puesto = ? AND Estado_Sesión IN ('Activa', 'Reservada')", (puesto_id_w,))
            for rx_db in cur_chk.fetchall():
                if rx_db[0] and rx_db[0].date() == fecha_res_w:
                    mins_db = rx_db[0].hour * 60 + rx_db[0].minute
                    if mins_db not in horas_reservadas_dia:
                        horas_reservadas_dia.append(mins_db)
            c_chk.close()
        except Exception:
            pass

    ahora_m = datetime.now()
    mins_ahora = ahora_m.hour * 60 + ahora_m.minute
    tramos_horas = list()
    for h in range(8, 23):
        for m in range(0, 60, 15):
            if (h == 8 and m < 30) or (h == 22 and m > 30):
                continue
            mins_tramo = h * 60 + m
            if fecha_res_w == ahora_m.date() and mins_tramo < mins_ahora:
                continue
            if any(abs(mins_tramo - m_res) < 60 for m_res in horas_reservadas_dia):
                continue
            tramos_horas.append(f"{h:02d}:{m:02d}")

    if not tramos_horas:
        st.warning("⚠️ No quedan tramos horarios disponibles (mínimo 1 hora entre reservas) para ese puesto en esa fecha. Prueba otra mesa o día.")
    else:
        with st.form("form_reservas_lujo"):
            r1, r2 = st.columns(2)
            nom_solo_w = r1.text_input("Tu Nombre y Apellidos", placeholder="Ej. Sofía Martín")
            tel_solo_w = r2.text_input("Teléfono WhatsApp (para confirmarte)", placeholder="Ej. 600 123 456")
            r5, r6 = st.columns(2)
            hora_str_w = r5.selectbox("Hora prevista de llegada (tramos libres)", tramos_horas, index=0)
            experiencia_w = r6.selectbox("Experiencia que deseas disfrutar", (
                "Brunch de Autor / Desayuno",
                "Sesión Coworking / Estudio (Fibra + Enchufe)",
                "Experiencia L'Instant (Tardeo & Maridaje)",
                "Café de Especialidad y Repostería",
                "Celebración / Grupo"
            ))

            if st.form_submit_button("📌 CONFIRMAR RESERVA AHORA"):
                if not nom_solo_w.strip() or not tel_solo_w.strip():
                    st.error("⚠️ Por favor, indica tu nombre y tu teléfono WhatsApp para confirmarte la reserva.")
                else:
                    nom_cliente_w = f"{nom_solo_w.strip()} — {tel_solo_w.strip()}"
                    hh, mm = map(int, hora_str_w.split(":"))
                    dt_res_w = datetime.combine(fecha_res_w, datetime.min.time().replace(hour=hh, minute=mm))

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
                                    if rx[1] and abs((rx[1] - dt_res_w).total_seconds()) < 3600:
                                        conflicto = f"ya existe una reserva cerca de las {rx[1].strftime('%H:%M')} (mínimo 1 hora de margen)"
                                        break

                            if conflicto:
                                st.error(f"⛔ Lo sentimos, {conflicto}. Elige otra hora o puesto.")
                                c.close()
                            else:
                                cur_r.execute("INSERT INTO Sesiones_Coworking (Id_Puesto, Nombre_Cliente, Movilidad_Acceso, Hora_Entrada, Estado_Sesión) VALUES (?, ?, ?, ?, 'Reservada')", (puesto_id_w, f"[WEB] {nom_cliente_w}", f"{puesto_sel_lbl} — {experiencia_w}", dt_res_w))
                                if fecha_res_w == datetime.now().date() and abs((dt_res_w - datetime.now()).total_seconds()) <= 3600:
                                    cur_r.execute("UPDATE Puestos_Coworking SET Estado = 'Ocupado' WHERE Id_Puesto = ?", (puesto_id_w,))
                                c.commit()
                                c.close()

                                hist_res = json.load(open(ARCHIVO_HISTORIAL_RES, "r", encoding="utf-8")) if os.path.exists(ARCHIVO_HISTORIAL_RES) else list()
                                if isinstance(hist_res, list):
                                    hist_res.append({
                                        "fecha": fecha_res_w.strftime("%d/%m/%Y"),
                                        "hora": hora_str_w,
                                        "mesa": puesto_sel_lbl,
                                        "cliente": nom_solo_w.strip(),
                                        "origen": "Página web",
                                    })
                                    json.dump(hist_res, open(ARCHIVO_HISTORIAL_RES, "w", encoding="utf-8"), indent=2, ensure_ascii=False)

                                cargar_datos_locales_o_nube.clear()
                                st.session_state.reserva_web_ok = f"🎉 ¡Reserva confirmada para **{nom_cliente_w}** el **{fecha_res_w.strftime('%d/%m/%Y')}** a las **{hora_str_w}** en **{puesto_sel_lbl}**!"
                                st.rerun()
                        except Exception as e:
                            st.error(f"Error al guardar reserva: {e}")
                    else:
                        ok_mail, err_mail = notificar_reserva_gmail(nom_solo_w.strip(), tel_solo_w.strip(), puesto_sel_lbl, fecha_res_w.strftime("%d/%m/%Y"), hora_str_w, experiencia_w)
                        wa_res = quote(f"Hola Aromas y Sabores, acabo de reservar:\n• Cliente: {nom_solo_w.strip()}\n• Teléfono: {tel_solo_w.strip()}\n• Zona/Puesto: {puesto_sel_lbl}\n• Fecha y Hora: {fecha_res_w.strftime('%d/%m/%Y')} a las {hora_str_w}\n• Experiencia: {experiencia_w}")
                        url_wa_reserva = "https://api.whatsapp." + f"com/send?phone={TELEFONO_WHATSAPP}&text={wa_res}"
                        st.success(f"🎉 ¡Solicitud recibida para **{nom_solo_w.strip()}** ({fecha_res_w.strftime('%d/%m/%Y')} a las {hora_str_w} en **{puesto_sel_lbl}**)! Te confirmamos por WhatsApp al {tel_solo_w.strip()} en unos minutos.")
                        if not ok_mail:
                            st.warning(f"⚠️ Aviso correo: {err_mail}")
                        st.markdown(
                            f'<a href="{url_wa_reserva}" target="_blank" rel="noopener noreferrer" '
                            f'style="display:inline-block; background-color:#25D366; color:#FFFFFF; font-weight:800; padding:12px 20px; border-radius:10px; text-decoration:none; margin-top:6px;">'
                            f'📲 Enviar comprobante directo por WhatsApp al local</a>',
                            unsafe_allow_html=True
                        )
with tab4:
    st.markdown("<div class='sec-kicker'>EXPERIENCIAS EXCLUSIVAS</div><h2 class='sec-h2'>L'Instant & Tarifas Coworking</h2>", unsafe_allow_html=True)
    e1, e2 = st.columns(2)
    with e1:
        st.markdown(
            "<div class='panel-lujo'>"
            "<h3>📖 Experiencia L'Instant (Tardeo)</h3>"
            "<p>• <b>1. Pausa entre Páginas (1 persona — 11,50 €):</b><br>1 bebida a elegir + 1 bocadillo formato L'Instant + pica-pica + toque dulce individual.</p>"
            "<p>• <b>2. Entre Líneas (2 personas — 22,00 €):</b><br>2 bebidas + 2 bocadillos enteros partidos formato L'Instant + pica-pica al centro + postre para compartir o individual y trufas.</p>"
            "<p>• <b>3. Último Capítulo (4 personas — 38,00 €):</b><br>4 bebidas + 3 o 4 bocadillos enteros partidos + doble pica-pica al centro + 2 postres y trufas.</p>"
            "</div>",
            unsafe_allow_html=True
        )
    with e2:
        st.markdown(
            "<div class='panel-lujo'>"
            "<h3>💻 Espacio Coworking Granada</h3>"
            "<p>• <b>Por Consumición:</b> 45 min incluidos con tu café o desayuno (ampliable automáticamente a 90 min al superar 10 € de consumo).</p>"
            "<p>• <b>Pase 1 Hora (3,50 €):</b> Acceso WiFi dedicado de alta velocidad + enchufe individual.</p>"
            "<p>• <b>Pase Media Jornada — 4h (10,00 €):</b> Ideal para mañanas o tardes de estudio y teletrabajo.</p>"
            "<p>• <b>Pase Día Completo (16,00 €):</b> Jornada completa sin interrupciones.</p>"
            "</div>",
            unsafe_allow_html=True
        )

with tab5:
    st.markdown("<div class='sec-kicker'>VISÍTANOS</div><h2 class='sec-h2'>Ubicación & Horarios en Granada</h2>", unsafe_allow_html=True)
    u1, u2 = st.columns(2)
    with u1:
        st.markdown(
            "<div class='panel-lujo'>"
            "<h3>📍 Dirección & Contacto</h3>"
            "<p><b>Aromas y Sabores — Granada</b></p>"
            "<p>Centro de Granada, 18001 Granada, España</p>"
            "<p>📞 <b>Teléfono / WhatsApp:</b> +34 670 000 000</p>"
            "<p>✉️ <b>Email:</b> joseepachas@gmail.com</p>"
            "</div>",
            unsafe_allow_html=True
        )
    with u2:
        st.markdown(
            "<div class='panel-lujo'>"
            "<h3>🕒 Horario de Apertura</h3>"
            "<p>• <b>Lunes a Viernes:</b> 08:30 — 22:30 h</p>"
            "<p>• <b>Sábados:</b> 09:00 — 23:30 h</p>"
            "<p>• <b>Domingos:</b> 09:00 — 22:00 h</p>"
            "<p><i>Desayunos • Brunch • Coworking • Tardeo L'Instant</i></p>"
            "</div>",
            unsafe_allow_html=True
        )

    st.markdown("<div style='text-align:center; color:#888888; font-size:13px; margin-top:26px;'>© 2026 AROMAS Y SABORES GRANADA • “Tu pausa favorita”</div>", unsafe_allow_html=True)

@st.fragment(run_every=4)
def vigilante_web_bd():
    if TIENE_PYODBC and os.path.exists(ruta_bd):
        t_bd = os.path.getmtime(ruta_bd)
        if "firma_web_bd" not in st.session_state:
            st.session_state.firma_web_bd = t_bd
        elif t_bd != st.session_state.firma_web_bd:
            st.session_state.firma_web_bd = t_bd
            cargar_datos_locales_o_nube.clear()
            st.rerun(scope="app")

vigilante_web_bd()

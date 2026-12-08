from flask import Blueprint, render_template, request

from .config import NEGOCIO
from .contenido import CATALOGO, NOVEDADES
from .supabase import guardar_cotizacion

web = Blueprint("web", __name__)


PAGINAS = {"inicio": "Inicio", "catalogo": "Catálogo", "cotizacion": "Cotización",
           "novedades": "Novedades", "contacto": "Contacto"}


def mostrar(pagina):
    return render_template(f"paginas/{pagina}.html", pagina=pagina, titulo=PAGINAS[pagina],
                           n=NEGOCIO, catalogo=CATALOGO, novedades=NOVEDADES)


@web.get("/")
def inicio():
    return mostrar("inicio")


@web.get("/<any(catalogo, cotizacion, novedades, contacto):pagina>")
def seccion(pagina):
    return mostrar(pagina)


@web.post("/cotizar")
def cotizar():
    campos = {"nombre": 80, "contacto": 120, "servicio": 40, "mensaje": 1000}
    datos = {c: request.form.get(c, "").strip()[:m] for c, m in campos.items()}
    if not all(datos.values()):
        return {"ok": False, "error": "Completa todos los campos."}, 400
    # Si no se pudo guardar, el navegador envía el pedido por WhatsApp
    return {"ok": True, "guardado": guardar_cotizacion(datos)}

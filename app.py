import json
import os
import urllib.request

from flask import Flask, render_template, request

app = Flask(__name__, static_folder="public", static_url_path="")

# Cambia estos datos por los del negocio
NEGOCIO = {
    "nombre": "Manofactorio",
    "whatsapp": "50500000000",  # código de país + número, sin + ni espacios
    "correo": "hola@ejemplo.com",
    "ciudad": "Managua, Nicaragua",
}


def guardar_cotizacion(datos):
    """Guarda en Supabase. Devuelve False si no está configurado o falla."""
    url = os.environ.get("SUPABASE_URL")
    key = os.environ.get("SUPABASE_KEY")
    if not url or not key:
        return False
    peticion = urllib.request.Request(
        f"{url}/rest/v1/cotizaciones",
        data=json.dumps(datos).encode(),
        headers={"apikey": key, "Authorization": f"Bearer {key}",
                 "Content-Type": "application/json", "Prefer": "return=minimal"},
        method="POST",
    )
    try:
        urllib.request.urlopen(peticion, timeout=8)
        return True
    except OSError as error:
        app.logger.error("Error al guardar en Supabase: %s", error)
        return False


@app.get("/")
def inicio():
    return render_template("index.html", n=NEGOCIO)


@app.post("/cotizar")
def cotizar():
    campos = {"nombre": 80, "contacto": 120, "servicio": 40, "mensaje": 1000}
    datos = {c: request.form.get(c, "").strip()[:m] for c, m in campos.items()}
    if not all(datos.values()):
        return {"ok": False, "error": "Completa todos los campos."}, 400
    # Si no se pudo guardar, el navegador envía el pedido por WhatsApp
    return {"ok": True, "guardado": guardar_cotizacion(datos)}


if __name__ == "__main__":
    app.run()

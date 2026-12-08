import json
import logging
import os
import urllib.request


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
        logging.error("Error al guardar en Supabase: %s", error)
        return False

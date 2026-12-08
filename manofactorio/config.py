from urllib.parse import quote

# Datos del negocio
NEGOCIO = {
    "nombre": "Manofactorio",
    "whatsapp": "50584158966",
    "telefono": "+505 8415 8966",
    "correo": "hola@ejemplo.com",  # PENDIENTE: poner el correo real
    "ciudad": "Managua, Nicaragua",
}

NEGOCIO["enlace_wa"] = "https://wa.me/{}?text={}".format(
    NEGOCIO["whatsapp"],
    quote("Hola, estoy interesado en información sobre los servicios que ofrecen."),
)

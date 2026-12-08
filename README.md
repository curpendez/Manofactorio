# Página de impresión 3D y corte láser

## Probar en tu computadora
    pip install -r requirements.txt
    python app.py
Abre http://127.0.0.1:5000


## Personalizar
- Datos del negocio: manofactorio/config.py
- Catálogo y novedades: manofactorio/contenido.py
- Textos de cada sección: templates/secciones/
- Estilos: public/css/
- Respuestas del asistente: public/js/respuestas.js

## Publicar en Vercel
Sube la carpeta a GitHub e impórtala en vercel.com. Vercel detecta Flask.

## Conectar Supabase
1. Crea un proyecto y ejecuta supabase.sql en el SQL Editor.
2. En Vercel, agrega las variables SUPABASE_URL y SUPABASE_KEY (secret key) y vuelve a desplegar.
La secret key nunca debe ir en el código ni en el navegador.

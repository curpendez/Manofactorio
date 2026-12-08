const form = document.getElementById('form');
const estado = document.getElementById('estado');

form?.addEventListener('submit', async (e) => {
  e.preventDefault();
  const datos = new FormData(form);
  const texto = `Hola, soy ${datos.get('nombre')} (${datos.get('contacto')}). ` +
    `Quiero cotizar ${datos.get('servicio')}: ${datos.get('mensaje')}`;
  const enlace = `https://wa.me/${form.dataset.wa}?text=${encodeURIComponent(texto)}`;
  estado.textContent = 'Enviando…';
  try {
    const r = await (await fetch('/cotizar', { method: 'POST', body: datos })).json();
    if (!r.ok) { estado.textContent = r.error; return; }
    if (r.guardado) { estado.textContent = '¡Solicitud recibida! Te contactaremos pronto.'; form.reset(); return; }
  } catch (_) { /* sin conexión con el servidor: se ofrece WhatsApp */ }
  estado.innerHTML = '';
  const a = Object.assign(document.createElement('a'), { href: enlace, target: '_blank', rel: 'noopener', className: 'btn', textContent: 'Enviar por WhatsApp' });
  estado.append(a);
});

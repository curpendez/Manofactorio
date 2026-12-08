const raiz = document.documentElement;
const boton = document.getElementById('cambiar-tema');

function pintar() {
  boton.textContent = raiz.dataset.tema === 'oscuro' ? '☀ Claro' : '☾ Oscuro';
}

boton.addEventListener('click', () => {
  raiz.dataset.tema = raiz.dataset.tema === 'oscuro' ? 'claro' : 'oscuro';
  try { localStorage.setItem('tema', raiz.dataset.tema); } catch (_) { /* sin almacenamiento */ }
  pintar();
});
pintar();

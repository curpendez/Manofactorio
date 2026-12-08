const boton = document.getElementById('abrir-menu');

function alternar(abrir) {
  document.body.classList.toggle('menu-abierto', abrir);
  boton.setAttribute('aria-expanded', abrir);
}

boton.addEventListener('click', () => alternar(!document.body.classList.contains('menu-abierto')));
document.getElementById('velo').addEventListener('click', () => alternar(false));
document.querySelectorAll('#menu a').forEach((a) => a.addEventListener('click', () => alternar(false)));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') alternar(false); });

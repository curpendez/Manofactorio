import { RESPUESTAS, SUGERENCIAS } from './respuestas.js';

const chat = document.getElementById('chat');
const mensajes = document.getElementById('mensajes');
const abrir = document.getElementById('abrir-chat');
const entrada = document.getElementById('chat-texto');

function agregar(texto, mio = false) {
  const div = document.createElement('div');
  div.className = mio ? 'msg yo' : 'msg';
  div.textContent = texto;
  mensajes.append(div);
  mensajes.scrollTop = mensajes.scrollHeight;
  return div;
}

function responder(pregunta) {
  agregar(pregunta, true);
  const limpio = pregunta.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  const hallada = RESPUESTAS.find((r) => r.claves.some((c) => limpio.includes(c)));
  if (hallada) { agregar(hallada.texto); return; }
  const div = agregar('No tengo esa respuesta todavía. ');
  div.append(Object.assign(document.createElement('a'), { href: chat.dataset.wa, target: '_blank', rel: 'noopener', textContent: 'Pregúntanos por WhatsApp' }));
  mensajes.scrollTop = mensajes.scrollHeight;
}

function alternar(ver) {
  chat.classList.toggle('abierto', ver);
  abrir.setAttribute('aria-expanded', ver);
  if (ver && !mensajes.children.length) agregar('¡Hola! Soy el asistente virtual. Elige una opción o escribe tu pregunta.');
}

abrir.addEventListener('click', () => alternar(!chat.classList.contains('abierto')));
document.getElementById('cerrar-chat').addEventListener('click', () => alternar(false));
document.getElementById('chat-form').addEventListener('submit', (e) => {
  e.preventDefault();
  const texto = entrada.value.trim();
  if (texto) responder(texto);
  entrada.value = '';
});
SUGERENCIAS.forEach((s) => {
  const b = Object.assign(document.createElement('button'), { type: 'button', textContent: s });
  b.addEventListener('click', () => responder(s));
  document.getElementById('opciones').append(b);
});

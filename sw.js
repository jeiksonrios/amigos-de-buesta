// Cache offline do jogo. Mudou algum arquivo: aumentar o número da VERSAO antes de publicar.
const VERSAO = 'dedo-duro-v3';
const ARQUIVOS = ['./', 'index.html', 'manifest.webmanifest', 'icone-192.png', 'icone-512.png', 'apple-touch-icon.png'];
const FONTES = ['fonts.googleapis.com', 'fonts.gstatic.com'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSAO)
    .then(c => c.addAll(ARQUIVOS.map(a => new Request(a, { cache: 'reload' }))))
    .then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ns => Promise.all(ns.filter(n => n.startsWith('dedo-duro-') && n !== VERSAO).map(n => caches.delete(n))))
    .then(() => self.clients.claim()));
});

// Arquivos do jogo e letras saem do cache; o que faltar vem da internet (as letras ficam guardadas).
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url), fonte = FONTES.includes(u.hostname);
  if (e.request.method !== 'GET' || (u.origin !== location.origin && !fonte)) return;
  e.respondWith(caches.open(VERSAO).then(async c => {
    const r = await c.match(e.request, { ignoreSearch: !fonte });
    if (r) return r;
    const n = await fetch(e.request);
    if (fonte && (n.ok || n.type === 'opaque')) c.put(e.request, n.clone());
    return n;
  }));
});

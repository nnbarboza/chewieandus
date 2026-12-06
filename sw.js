/* Chewie&Us — Service Worker
 * HTML y content/*.json: network-first (los cambios llegan al abrir).
 * Resto (imágenes, audios): stale-while-revalidate. Solo guarda respuestas ok.
 * Nunca toca el backend de Apps Script.
 * Al subir versión: CACHE aquí y APP_VERSION en index.html a la vez.
 */
const CACHE = 'chewieandus-v0.5.0';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  const guardar = r => { if (r && r.ok && r.type !== 'opaque') { const c = r.clone(); caches.open(CACHE).then(ch => ch.put(req, c)); } return r; };
  const primeroRed = req.mode === 'navigate' || (req.headers.get('accept') || '').indexOf('text/html') >= 0 || /\/content\/.*\.json$/.test(url.pathname);
  if (primeroRed) {
    e.respondWith(fetch(req).then(guardar).catch(() => caches.match(req).then(r => r || caches.match('./index.html'))));
    return;
  }
  e.respondWith(caches.match(req).then(cached => {
    const net = fetch(req).then(guardar).catch(() => cached);
    return cached || net;
  }));
});
